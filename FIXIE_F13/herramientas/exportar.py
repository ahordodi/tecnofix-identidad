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
import threading
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
from fixie_f13 import BASE, ANIMATIONS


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
    p=argparse.ArgumentParser();p.add_argument('--assets',action='store_true');p.add_argument('--videos',action='store_true');p.add_argument('--only',choices=list(ANIMATIONS));p.add_argument('--width',type=int,default=1080);p.add_argument('--height',type=int,default=1350);p.add_argument('--chromium');args=p.parse_args()
    if not args.assets and not args.videos: p.print_help();return
    with sync_playwright() as play, local_server() as address:
        launch=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        chromium=args.chromium or shutil.which('chromium') or shutil.which('google-chrome')
        if chromium: launch['executable_path']=chromium
        browser=play.chromium.launch(**launch)
        page=browser.new_page(viewport=dict(width=1440,height=1050),device_scale_factor=1)
        if args.assets:
            paths=[]
            for name in ['02_Vector','03_Expresiones','04_Poses','05_Rig_2D']:
                paths.extend((BASE/name).rglob('*.svg'))
            page.goto('about:blank')
            for path in sorted(paths): rasterize(page,path)
            print(f'PNG transparentes y láminas: {len(paths)}',flush=True)
        if args.videos:
            page.goto(address+'/FIXIE_F13/ABRIR_FIXIE.html')
            page.wait_for_function('!!window.FIXIE')
            manifest=[]
            for code,a in ANIMATIONS.items():
                if args.only and code!=args.only: continue
                stem=code+'_'+{'A01':'espera','A02':'saludo','A03':'explica','A04':'celebra'}[code]
                target=BASE/'06_Animacion'/stem
                count=round(a['seconds']*a['fps'])
                with tempfile.TemporaryDirectory(prefix='fixie-frames-') as tmp:
                    folder=Path(tmp)
                    for i in range(count):
                        data=page.evaluate('''async o=>{FIXIE.renderAt(o.code,o.time);return await FIXIE.exportPNG(o.width,o.height,'transparent');}''',dict(code=code,time=i/a['fps'],width=args.width,height=args.height))
                        save_data_url(data,folder/f'{i:04d}.png')
                        if i%24==0: print(f'{code}: {i}/{count}',flush=True)
                    copy_index=24 if code!='A01' else 0
                    shutil.copy2(folder/f'{copy_index:04d}.png',target.with_suffix('.png'))
                    encode_frames(folder,target,count,args.width,args.height,a['fps'])
                    with zipfile.ZipFile(target.with_name(stem+'_PNG.zip'),'w',zipfile.ZIP_DEFLATED) as z:
                        info=f'Fixie F13 · {a["name"]}\n{count} PNG RGBA, {args.width} × {args.height}, {a["fps"]} fps.\nOrden: 0000.png hasta {count-1:04d}.png. Importar como secuencia a {a["fps"]} fps.\nEl último cuadro neutral equivalente es el primero del siguiente ciclo.\n'
                        z.writestr('LEEME.txt',info)
                        for file in sorted(folder.glob('*.png')):z.write(file,file.name)
                manifest.append(dict(code=code,name=a['name'],seconds=a['seconds'],fps=a['fps'],frames=count,width=args.width,height=args.height,mp4=stem+'.mp4',webm=stem+'.webm',png_sequence=stem+'_PNG.zip',audio=False,alpha='WebM VP9 y secuencia PNG; MP4 con fondo marfil'))
                print(f'{code}: MP4, WebM y secuencia PNG exportados.',flush=True)
            output=BASE/'06_Animacion/indice.json'
            if args.only and output.exists():
                previous=json.loads(output.read_text(encoding='utf-8'))
                manifest=[x for x in previous if x['code']!=args.only]+manifest
                manifest.sort(key=lambda x:x['code'])
            output.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
        browser.close()


if __name__=='__main__': main()
