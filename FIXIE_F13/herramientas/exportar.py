"""Rasteriza SVG nativo y exporta ciclos desde el mismo motor del visor.

Requiere Playwright + Chromium; para video, FFmpeg con libx264/libvpx-vp9.
No modifica imágenes de referencia: sólo renderiza los vectores del rig.
"""
import argparse
import base64
import json
import shutil
import subprocess
import tempfile
import zipfile
import re
import threading
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
from fixie_f13 import BASE, ANIMATIONS, animation_data
from movimiento import normalize_clip


@contextmanager
def local_server():
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    handler=partial(QuietHandler,directory=str(BASE.parent))
    server=ThreadingHTTPServer(('127.0.0.1',0),handler)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    try:yield f'http://127.0.0.1:{server.server_port}'
    finally:server.shutdown();server.server_close();thread.join()


def save_data_url(data,path):
    path.write_bytes(base64.b64decode(data.split(',',1)[1]))


def rasterize(page,path):
    doc=base64.b64encode(path.read_bytes()).decode('ascii')
    data=page.evaluate('''async doc=>{const image=new Image();image.src='data:image/svg+xml;base64,'+doc;await image.decode();const c=document.createElement('canvas');c.width=image.naturalWidth;c.height=image.naturalHeight;c.getContext('2d').drawImage(image,0,0);return c.toDataURL('image/png');}''',doc)
    save_data_url(data,path.with_suffix('.png'))


def encode_frames(folder,target,frames,width,height,fps):
    ffmpeg=shutil.which('ffmpeg')
    if not ffmpeg: raise RuntimeError('No se encontró ffmpeg en el PATH.')
    src=str(folder/'%04d.png')
    common=[ffmpeg,'-hide_banner','-loglevel','error','-y','-framerate',str(fps),'-i',src]
    bg=f'color=c=0xf7f4ed:s={width}x{height}:r={fps}[bg];[bg][0:v]overlay=shortest=1:format=auto,format=yuv420p[out]'
    subprocess.run(common+['-filter_complex',bg,'-map','[out]','-frames:v',str(frames),'-an','-c:v','libx264','-preset','medium','-crf','18','-movflags','+faststart',str(target.with_suffix('.mp4'))],check=True)
    subprocess.run(common+['-frames:v',str(frames),'-an','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','26','-auto-alt-ref','0',str(target.with_suffix('.webm'))],check=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--assets',action='store_true');p.add_argument('--asset-pattern',action='append',default=[])
    p.add_argument('--videos',action='store_true');p.add_argument('--only',action='append',choices=list(ANIMATIONS))
    p.add_argument('--clip-json',type=Path);p.add_argument('--name',default='C01_mi_animacion');p.add_argument('--output-dir',type=Path)
    p.add_argument('--no-sequence',action='store_true');p.add_argument('--fps',type=int)
    p.add_argument('--width',type=int,default=1080);p.add_argument('--height',type=int,default=1350);p.add_argument('--chromium');args=p.parse_args()
    if not args.assets and not args.videos: p.print_help();return
    if args.clip_json and args.only:p.error('--clip-json y --only son alternativas')
    if not re.fullmatch('[A-Za-z0-9_-]+',args.name):p.error('--name sólo admite letras, números, guion y guion bajo')
    if any(n<2 or n>4096 or n%2 for n in [args.width,args.height]):p.error('El video necesita dimensiones pares de 2..4096')
    if args.fps is not None and not 1<=args.fps<=60:p.error('--fps debe estar entre 1 y 60')
    selections={k:v for k,v in ANIMATIONS.items() if not args.only or k in args.only}
    if args.clip_json:
        selections={'CUSTOM':normalize_clip(json.loads(args.clip_json.read_text(encoding='utf-8')),animation_data())}
    output_dir=args.output_dir or (BASE/'08_Animacion_por_codigo/salidas' if args.clip_json else BASE/'06_Animacion')
    output_dir.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as play, local_server() as address:
        launch=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        chromium=args.chromium or shutil.which('chromium') or shutil.which('google-chrome')
        if chromium: launch['executable_path']=chromium
        browser=play.chromium.launch(**launch)
        page=browser.new_page(viewport=dict(width=1440,height=1050),device_scale_factor=1)
        if args.assets:
            paths=[]
            if args.asset_pattern:
                for pattern in args.asset_pattern:paths.extend(BASE.glob(pattern))
                paths=sorted({path for path in paths if path.suffix=='.svg' and path.is_file()})
                if not paths:raise ValueError('Ningún SVG coincide con --asset-pattern')
            else:
                for name in ['02_Vector','03_Expresiones','04_Poses','05_Rig_2D']:paths.extend((BASE/name).rglob('*.svg'))
            page.goto('about:blank')
            for path in sorted(paths): rasterize(page,path)
            print(f'PNG transparentes y láminas: {len(paths)}',flush=True)
        if args.videos:
            page.goto(address+'/FIXIE_F13/ABRIR_FIXIE.html')
            page.wait_for_function('!!window.FIXIE')
            manifest=[]
            for code,a in selections.items():
                if code=='CUSTOM':page.evaluate('clip=>FIXIE.addClip("CUSTOM",clip)',a)
                stem=args.name if code=='CUSTOM' else code+'_'+{'A01':'espera','A02':'saludo','A03':'explica','A04':'celebra','A05':'piensa','A06':'presenta','A07':'asiente','A08':'despedida'}[code]
                target=output_dir/stem;fps=args.fps or a['fps'];count=round(a['seconds']*fps)
                if count<1:raise ValueError('La duración debe alcanzar al menos un cuadro a los fps elegidos')
                with tempfile.TemporaryDirectory(prefix='fixie-frames-') as tmp:
                    folder=Path(tmp)
                    for i in range(count):
                        data=page.evaluate('''async o=>{FIXIE.renderAt(o.code,o.time);return await FIXIE.exportPNG(o.width,o.height,'transparent');}''',dict(code=code,time=i/fps,width=args.width,height=args.height))
                        save_data_url(data,folder/f'{i:04d}.png')
                        if i%24==0: print(f'{code}: {i}/{count}',flush=True)
                    copy_index=min(fps,count-1) if code!='A01' else 0
                    shutil.copy2(folder/f'{copy_index:04d}.png',target.with_suffix('.png'))
                    encode_frames(folder,target,count,args.width,args.height,fps)
                    if not args.no_sequence:
                        with zipfile.ZipFile(target.with_name(stem+'_PNG.zip'),'w',zipfile.ZIP_DEFLATED) as z:
                            info=f'Fixie F13 · {a["name"]}\n{count} PNG RGBA, {args.width} × {args.height}, {fps} fps.\nOrden: 0000.png hasta {count-1:04d}.png. Importar como secuencia a {fps} fps.\n'
                            z.writestr('LEEME.txt',info)
                            for file in sorted(folder.glob('*.png')):z.write(file,file.name)
                manifest.append(dict(code=code,name=a['name'],seconds=count/fps,fps=fps,frames=count,width=args.width,height=args.height,mp4=stem+'.mp4',webm=stem+'.webm',png_sequence=None if args.no_sequence else stem+'_PNG.zip',audio=False,alpha='WebM VP9 y PNG conservan alfa; MP4 con fondo marfil'))
                print(f'{code}: MP4 y WebM exportados'+('.' if args.no_sequence else ', con secuencia PNG.'),flush=True)
            output=output_dir/'indice.json'
            if output.exists():
                previous=json.loads(output.read_text(encoding='utf-8'))
                manifest=[x for x in previous if x['code'] not in selections]+manifest
                manifest.sort(key=lambda x:x['code'])
            output.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
        browser.close()


if __name__=='__main__': main()
