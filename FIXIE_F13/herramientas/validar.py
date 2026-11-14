"""Comprobaciones de entrega: geometría, transparencia, video y visor real."""
import base64
import io
import json
import math
import re
import shutil
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import unquote,urlparse
from PIL import Image
from playwright.sync_api import sync_playwright
from fixie_f13 import BASE, POSES, EXPRESSIONS, ANIMATIONS, sample, DEFAULT
from exportar import local_server


def require(condition,message):
    if not condition:raise AssertionError(message)


def rigid_signature(doc,ident):
    root=ET.fromstring(doc)
    node=next(e for e in root.iter() if e.get('id')==ident)
    return [(e.tag,dict(e.attrib)) for e in node if e.tag.rsplit('}',1)[-1] in ['path','rect','circle','ellipse']]


def main():
    checks=[]
    needed=['ABRIR_FIXIE.html','README.md','MANUAL_FIXIE_F13.md','MANUAL_FIXIE_F13.pdf',
            '01_Referencia/FIXIE_F13_referencia_frontal.png','01_Referencia/FIXIE_F13_vistas.png',
            '02_Vector/FIXIE_F13_master.svg','02_Vector/FIXIE_F13_master.png',
            '03_Expresiones/FIXIE_F13_expresiones.png','04_Poses/FIXIE_F13_poses.png',
            '04_Poses/FIXIE_F13_poses_ilustradas.png','05_Rig_2D/pivotes_y_capas.json',
            '07_Produccion/PROMPTS_Y_GUIA_IA.md']
    for item in needed:require((BASE/item).is_file(),f'Falta {item}')
    svgs=sorted(BASE.rglob('*.svg'))
    for file in svgs:
        doc=file.read_text(encoding='utf-8');root=ET.fromstring(doc)
        require(not any(e.tag.rsplit('}',1)[-1]=='image' for e in root.iter()),f'Raster incrustado: {file.name}')
        ids=[e.get('id') for e in root.iter() if e.get('id')]
        require(len(ids)==len(set(ids)),f'IDs duplicados: {file.name}')
        for ref in re.findall(r'url\(#([^)]+)\)',doc):require(ref in ids,f'Referencia SVG rota: {file.name}: {ref}')
    checks.append(f'{len(svgs)} SVG válidos, sin imágenes incrustadas, con IDs y recortes resueltos.')
    master=(BASE/'02_Vector/FIXIE_F13_master.svg').read_text(encoding='utf-8')
    rigid=['head_fin','head_shell','visor','neck','torso_shell','pelvis','shoulder_shell_R','shoulder_shell_L',
           'arm_R','arm_L','forearm_R','forearm_L','leg_R','leg_L','shin_R','shin_L','foot_R','foot_L']
    for code in POSES:
        doc=(BASE/'04_Poses'/f'{code}.svg').read_text(encoding='utf-8')
        for ident in rigid:require(rigid_signature(doc,ident)==rigid_signature(master,ident),f'Cambia geometría rígida: {code}, {ident}')
        im=Image.open(BASE/'04_Poses'/f'{code}.png')
        require(im.size==(1280,1600) and im.mode=='RGBA',f'Lienzo de pose incorrecto: {code}')
        box=im.getchannel('A').getbbox();require(box is not None,f'Pose vacía: {code}')
        require(min(box[0],box[1],1280-box[2],1600-box[3])>=12,f'Pose recortada: {code}, {box}')
    checks.append(f'Las {len(POSES)} poses conservan la geometría de las 18 carcasas y segmentos rígidos revisados; no se recortan.')
    rig=json.loads((BASE/'05_Rig_2D/pivotes_y_capas.json').read_text(encoding='utf-8'))
    require(len(rig['nodes'])==15 and len(rig['pieces'])==23,'Cantidad de nodos o piezas incorrecta')
    for piece in rig['pieces']:
        for key in ['svg','png']:require((BASE/'05_Rig_2D'/piece[key]).exists(),f'Falta pieza {piece[key]}')
        im=Image.open(BASE/'05_Rig_2D'/piece['png']);require(im.size==(1280,1600) and im.mode=='RGBA','Pieza sin lienzo/alfa correcto')
        require(im.getchannel('A').getextrema()==(0,255),f'Alfa incompleto en {piece["id"]}')
    checks.append('23 piezas transparentes y alineadas en 1280 × 1600; 15 nodos y pivotes documentados.')
    videos=json.loads((BASE/'06_Animacion/indice.json').read_text(encoding='utf-8'))
    require(len(videos)==len(ANIMATIONS),'Faltan ciclos')
    sequences=0
    for video in videos:
        mp4=BASE/'06_Animacion'/video['mp4'];webm=BASE/'06_Animacion'/video['webm']
        probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(mp4)]))
        stream=next(s for s in probe['streams'] if s['codec_type']=='video')
        require(stream['codec_name']=='h264' and int(stream['nb_frames'])==96,'MP4 incorrecto')
        require(stream['width']==1080 and stream['height']==1350,'Dimensiones MP4 incorrectas')
        require(abs(float(probe['format']['duration'])-4)<.02,'Duración incorrecta')
        alpha=subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-c:v','libvpx-vp9','-i',str(webm),'-vf','alphaextract','-frames:v','1','-pix_fmt','gray','-f','rawvideo','pipe:1'],capture_output=True,check=True).stdout
        require(len(alpha)==1080*1350 and min(alpha)==0 and max(alpha)==255,f'WebM sin alfa real: {webm.name}')
        if video.get('png_sequence'):
            sequences+=1
            with zipfile.ZipFile(BASE/'06_Animacion'/video['png_sequence']) as z:
                require(z.testzip() is None,'ZIP de cuadros dañado')
                names=[n for n in z.namelist() if n.endswith('.png')]
                require(names==[f'{i:04d}.png' for i in range(96)],'Orden o cantidad de cuadros incorrecto')
                im=Image.open(io.BytesIO(z.read(names[0])));require(im.mode=='RGBA' and im.size==(1080,1350),'Cuadro sin RGBA o dimensiones correctas')
        begin,end=sample(video['code'],0),sample(video['code'],4)
        require(begin==end,f'Ciclo sin cierre de parámetros: {video["code"]}')
    checks.append(f'{len(videos)} MP4 H.264: 1080 × 1350, 96 cuadros y 4 s; {len(videos)} WebM con alfa decodificado y {sequences} ZIP de 96 PNG íntegros.')
    errors=[];downloads=[]
    with sync_playwright() as play, local_server() as address:
        launch=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        chromium=shutil.which('chromium') or shutil.which('google-chrome')
        if chromium:launch['executable_path']=chromium
        browser=play.chromium.launch(**launch)
        page=browser.new_page(viewport=dict(width=1440,height=1050),device_scale_factor=1)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(address+'/FIXIE_F13/ABRIR_FIXIE.html');page.wait_for_function('!!window.FIXIE')
        for code in POSES:
            page.evaluate('(c)=>FIXIE.setPose(c)',code)
            require(page.evaluate('FIXIE.getState().expression')==POSES[code]['expression'],'Pose UI incorrecta')
        for code in EXPRESSIONS:
            page.evaluate('(c)=>FIXIE.setExpression(c)',code)
            require(page.evaluate('document.querySelectorAll(\'[data-fixie-id="eye_R"],[data-fixie-id="eye_L"]\').length')==2,'Cantidad de sensores incorrecta')
        for code in ANIMATIONS:
            for t in [0,.7,1.4,2.6,3.99,4]:
                got=page.evaluate('o=>FIXIE.sample(o.code,o.t)',dict(code=code,t=t));want=sample(code,t)
                require(got['expression']==want['expression'] and got['hands']==want['hands'],'Estados JS/Python diferentes')
                require(all(abs(got['params'][k]-want['params'][k])<1e-8 for k in DEFAULT),'Interpolación JS/Python diferente')
        hrefs=page.locator('a[href]').evaluate_all('(links)=>links.map(a=>a.getAttribute("href"))')
        for href in hrefs:
            if not href.startswith(('http:','https:','#')):require((BASE/unquote(href)).exists(),f'Vínculo roto: {href}')
        page.select_option('#pose','P02');page.select_option('#background','transparent')
        with page.expect_download() as event:page.click('#download')
        result=event.value;require(result.failure() is None,'Falló descarga PNG')
        image=Image.open(result.path());require(image.size==(1280,1600) and image.mode=='RGBA' and image.getchannel('A').getextrema()==(0,255),'Descarga PNG sin transparencia real')
        downloads.append('PNG transparente desde el botón del visor')
        page.context.set_offline(True)
        page.evaluate("FIXIE.setPose('P01');FIXIE.setExpression('E03')")
        data=page.evaluate("async()=>await FIXIE.exportPNG(1280,1600,'transparent')")
        require(len(data)>1000,'Exportación sin conexión vacía')
        page.context.set_offline(False)
        page.select_option('#background','paper');page.select_option('#pose','P01')
        page.screenshot(path=str(BASE/'07_Produccion/Vista_del_visor.png'))
        page.set_viewport_size(dict(width=390,height=844))
        require(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),'Desborde horizontal en móvil')
        with tempfile.TemporaryDirectory(prefix='fixie-check-') as tmp:
            page.screenshot(path=str(Path(tmp)/'visor_mobile.png'))
        require(not errors,'Errores JavaScript: '+str(errors));browser.close()
    checks.append(f'Visor probado en Chromium a 1440 y 390 px; 12 expresiones, {len(POSES)} poses, {len(ANIMATIONS)} ciclos, descarga y exportación sin conexión; sin errores JS.')
    checks.append(f'{6*len(ANIMATIONS)} muestras JS/Python coinciden en tiempos, parámetros, manos y ojos; vínculos locales comprobados.')
    pdf=(BASE/'MANUAL_FIXIE_F13.pdf').read_bytes();require(pdf.startswith(b'%PDF-'),'PDF no válido')
    result=dict(status='PASS',date_utc=datetime.now(timezone.utc).isoformat(),model='F13',checks=checks,errors=[],scope='Rig 2D frontal y archivos entregados. Las vistas ilustradas no son malla ni rig 3D.')
    (BASE/'07_Produccion/VALIDACION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
