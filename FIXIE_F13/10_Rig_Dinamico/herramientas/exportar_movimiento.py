"""Renderiza las acciones del rig real a MP4/WebM y una comparación en video/GIF."""
from pathlib import Path
import argparse
import base64
import json
import shutil
import subprocess
import sys
import tempfile
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'herramientas'))
from exportar import local_server,save_data_url,encode_frames

SLUGS={'D01':'espera','D02':'saludo','D03':'explica','D04':'celebra','D05':'piensa','D06':'presenta','D07':'asiente','D08':'despedida','D09':'pasos','D10':'salto'}

COMPARISON=r'''async ({id,time})=>{
 const rig=FIXIE.engine,old=FIXIE.oldEngine,action=FIXIE.actions[id];
 rig.renderAt(id,time);old.renderAt(action.legacy,time);
 const images=await Promise.all([old,rig].map(async controller=>{const image=new Image();image.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(controller.getSVG());await image.decode();return image;}));
 const canvas=document.createElement('canvas');canvas.width=1440;canvas.height=1080;const ctx=canvas.getContext('2d');
 ctx.fillStyle='#F7F4ED';ctx.fillRect(0,0,1440,1080);ctx.fillStyle='#142C3A';ctx.font='700 32px Space, sans-serif';ctx.fillText('TECNOFIX · FIXIE F13 · MOVIMIENTO',40,48);
 ctx.font='19px Space, sans-serif';ctx.fillText(id+' · '+action.name,40,80);
 ctx.fillStyle='#F08A25';ctx.fillRect(40,105,1360,3);
 ctx.fillStyle='#142C3A';ctx.font='700 21px Space, sans-serif';ctx.fillText('VERSIÓN ANTERIOR',60,142);ctx.fillText('RIG DINÁMICO',780,142);
 images.forEach((image,i)=>{const width=680,height=850;ctx.drawImage(image,20+i*720,165,width,height);});
 ctx.font='16px Space, sans-serif';ctx.fillStyle='#5B6B73';ctx.fillText('Mismas piezas del F13 · Cambios de peso, tiempos por articulación y apoyos estables',40,1050);
 return canvas.toDataURL('image/png');
}'''


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only',action='append',choices=list(SLUGS))
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--fps',type=int,default=30)
    parser.add_argument('--width',type=int,default=1080)
    parser.add_argument('--height',type=int,default=1350)
    parser.add_argument('--no-comparison',action='store_true')
    args=parser.parse_args()
    if not 1<=args.fps<=60:parser.error('fps debe estar entre 1 y 60')
    if any(v<2 or v>4096 or v%2 for v in [args.width,args.height]):parser.error('Dimensiones pares de 2 a 4096')
    actions=json.loads((ROOT/'acciones.json').read_text(encoding='utf-8'))
    selection=args.only or (list(actions) if args.all else ['D02','D09','D10'])
    output=ROOT/'01_Videos';stills=ROOT/'02_Cuadros'
    output.mkdir(parents=True,exist_ok=True);stills.mkdir(parents=True,exist_ok=True)
    manifest=[]
    with sync_playwright() as pw,local_server() as address:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        page=browser.new_page(viewport={'width':1500,'height':1080})
        page.goto(address+'/FIXIE_F13/10_Rig_Dinamico/VER_RIG_DINAMICO.html');page.wait_for_function('!!window.FIXIE')
        page.evaluate('FIXIE.engine.pause()');page.evaluate('document.fonts.ready')
        for code in selection:
            spec=actions[code];count=round(spec['seconds']*args.fps);stem=code+'_'+SLUGS[code]
            with tempfile.TemporaryDirectory(prefix='fixie-dynamic-') as temp:
                folder=Path(temp)
                for index in range(count):
                    data=page.evaluate('''async ({id,t,width,height})=>{FIXIE.renderAt(id,t);return await FIXIE.exportPNG(width,height,'transparent');}''',{'id':code,'t':index/args.fps,'width':args.width,'height':args.height})
                    save_data_url(data,folder/f'{index:04d}.png')
                    if index%30==0:print(f'{code}: {index}/{count}',flush=True)
                encode_frames(folder,output/stem,count,args.width,args.height,args.fps)
                time={'D09':.94,'D10':1.24}.get(code,1.25)
                page.evaluate('o=>FIXIE.renderAt(o.id,o.t)',{'id':code,'t':time})
                (stills/(stem+'.svg')).write_text(page.evaluate('FIXIE.getSvg()'),encoding='utf-8')
                save_data_url(page.evaluate("async()=>await FIXIE.exportPNG(1280,1600,'transparent')"),stills/(stem+'.png'))
            manifest.append(dict(id=code,name=spec['name'],seconds=count/args.fps,fps=args.fps,frames=count,width=args.width,height=args.height,mp4=stem+'.mp4',webm=stem+'.webm',mp4_background='marfil',webm_alpha=True,audio=False))
            print(code+': MP4, WebM transparente y cuadro SVG/PNG listos.',flush=True)
        index=output/'indice.json'
        previous=json.loads(index.read_text(encoding='utf-8')) if index.exists() else []
        manifest=sorted([v for v in previous if v['id'] not in selection]+manifest,key=lambda v:v['id'])
        index.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        if not args.no_comparison:
            codes=['D02','D09','D10'];fps=15;frames=0
            with tempfile.TemporaryDirectory(prefix='fixie-comparison-') as temp:
                folder=Path(temp)
                for code in codes:
                    for frame in range(4*fps):
                        save_data_url(page.evaluate(COMPARISON,{'id':code,'time':frame/fps}),folder/f'{frames:04d}.png');frames+=1
                    print('Comparación: '+code,flush=True)
                video=output/'COMPARACION_RIG_F13.mp4'
                subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(fps),'-i',str(folder/'%04d.png'),'-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',str(video)],check=True)
                gif=ROOT/'COMPARACION_RIG_F13.gif'
                subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(video),'-filter_complex','fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer','-loop','0',str(gif)],check=True)
            print('Comparación MP4 y GIF de 12 segundos listos.',flush=True)
        browser.close()


if __name__=='__main__':
    main()
