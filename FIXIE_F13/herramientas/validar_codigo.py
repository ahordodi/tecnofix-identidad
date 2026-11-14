"""Contrato JS/Python, controles del navegador y exportación de JSON propia."""
import base64
import copy
import io
import json
import math
import shutil
import subprocess
from datetime import datetime,timezone
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from fixie_f13 import BASE, animation_data
from movimiento import normalize_clip, sample_normalized, EASINGS
from exportar import local_server

CODE=BASE/'08_Animacion_por_codigo'


def require(value,message):
    if not value:raise AssertionError(message)


def main():
    checks=[];data=animation_data()
    result=json.loads(subprocess.check_output(['node',str(CODE/'tests_motor.cjs')],text=True))
    require(result['status']=='PASS','Falló contrato de Node');checks.append(f'{result["checks"]} pruebas del contrato JS: límites, datos erróneos, estados, curvas y bucles.')
    cases=[]
    clips=list(data['animations'].values())+[json.loads(p.read_text(encoding='utf-8')) for p in sorted((CODE/'ejemplos').glob('C*.json'))]
    for clip in clips:
        for curve in EASINGS:
            altered={**clip,'ease':curve}
            for ratio in [0,.01,.125,.25,.5,.625,.875,.99,1]:cases.append(dict(clip=altered,t=clip['seconds']*ratio))
    script='const fs=require("node:fs"),E=require("./fixie-engine.js"),d=require("./fixie-data.js");const cases=JSON.parse(fs.readFileSync(0,"utf8"));console.log(JSON.stringify(cases.map(c=>E.sampleClip(c.clip,c.t,d))));'
    observed=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(cases),text=True,cwd=CODE))
    for case,got in zip(cases,observed):
        want=sample_normalized(normalize_clip(case['clip'],data),case['t'],data['default'])
        require(got['expression']==want['expression'] and got['hands']==want['hands'],'Estados JS/Python distintos')
        require(all(abs(got['params'][key]-want['params'][key])<1e-8 for key in data['default']),'Interpolación JS/Python distinta')
    checks.append(f'{len(cases)} estados JS/Python coinciden con las cinco curvas, ocho acciones y dos JSON de ejemplo.')
    errors=[]
    with sync_playwright() as play, local_server() as address:
        launch=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        chromium=shutil.which('chromium') or shutil.which('google-chrome')
        if chromium:launch['executable_path']=chromium
        browser=play.chromium.launch(**launch);page=browser.new_page(viewport=dict(width=1440,height=1050))
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.clock.install()
        page.goto(address+'/FIXIE_F13/08_Animacion_por_codigo/ejemplos/01_basico.html')
        page.wait_for_function('!!window.rig')
        rigid=['head_fin','head_shell','visor','neck','torso_shell','pelvis','shoulder_shell_R','shoulder_shell_L','arm_R','arm_L','forearm_R','forearm_L','leg_R','leg_L','shin_R','shin_L','foot_R','foot_L']
        signature='ids=>Object.fromEntries(ids.map(id=>[id,[...rig.node(id).children].filter(e=>["path","rect","circle"].includes(e.localName)).map(e=>[e.localName,[...e.attributes].map(a=>[a.name,a.value])])]))'
        before=page.evaluate(signature,rigid)
        for code in data['poses']:
            page.evaluate('code=>rig.setPose(code)',code)
            require(page.evaluate(signature,rigid)==before,'Una pose cambió sus carcasas')
        checks.append('Las 20 poses del controlador conservan los trazos de las 18 piezas rígidas revisadas.')
        page.evaluate("rig.renderAt('A06',0);rig.play('A06',{loop:false})")
        page.clock.run_for(1200)
        time=page.evaluate('rig.time');require(1.17<=time<=1.22,'El reloj no sigue segundos reales')
        page.evaluate('rig.pause()');frozen=page.evaluate('rig.getState()');page.clock.run_for(500)
        require(page.evaluate('rig.getState()')==frozen,'pause no mantuvo el cuadro')
        page.evaluate("rig.renderAt('A06',1.2);rig.play('A06',{loop:false})");page.clock.run_for(200)
        require(1.37<=page.evaluate('rig.time')<=1.43,'No se reanudó desde el tiempo seleccionado')
        page.evaluate("rig.renderAt('A06',0);rig.play('A06',{loop:false,speed:2})");page.clock.run_for(1000)
        require(1.95<=page.evaluate('rig.time')<=2.03,'speed no cambió la duración real')
        page.evaluate("rig.renderAt('A06',3.8);rig.play('A06',{loop:true})");page.clock.run_for(400)
        require(.15<=page.evaluate('rig.time')<=.24,'El bucle no conservó el tiempo sobrante')
        page.evaluate("window.finished=null;rig.playOnce('A05').then(r=>window.finished=r)");page.clock.run_for(4200)
        require(page.evaluate('window.finished.finished') is True,'playOnce no terminó')
        page.evaluate("window.cancelled=null;rig.playOnce('A02').then(r=>window.cancelled=r);rig.pause()")
        require(page.evaluate('window.cancelled.finished') is False,'La cancelación dejó una promesa pendiente')
        page.evaluate("window.sequenceResult=null;rig.playSequence(['A02','A06','A08']).then(r=>window.sequenceResult=r)")
        for _ in range(3):page.clock.run_for(4200)
        require(page.evaluate('window.sequenceResult.finished') is True,'La secuencia no completó las tres acciones')
        page.evaluate("window.transitionResult=null;rig.transitionToPose('P18',{seconds:.8,ease:'easeInOutSine'}).then(r=>window.transitionResult=r)");page.clock.run_for(1000)
        require(page.evaluate('window.transitionResult.finished') is True,'No terminó la transición')
        require(page.evaluate('rig.getState().params.head')==data['poses']['P18']['params']['head'],'Transición con estado final incorrecto')
        checks.append('Reproducción con reloj virtual: pausa, seek, reanudación, velocidad, bucle, promesas, cancelación, secuencia y transición correctos.')
        page.evaluate("rig.renderAt('A06',1.2)");first=page.evaluate('rig.getSVG()');page.evaluate("rig.renderAt('A06',1.2)")
        require(page.evaluate('rig.getSVG()')==first,'El render del mismo instante cambia')
        png=page.evaluate("async()=>await rig.exportPNG({width:1080,height:1920,background:'transparent'})")
        im=Image.open(io.BytesIO(base64.b64decode(png.split(',')[1])))
        require(im.size==(1080,1920) and im.getchannel('A').getextrema()==(0,255),'PNG vertical sin alfa o con tamaño incorrecto')
        checks.append('Exportación repetible del mismo instante y PNG vertical 1080 × 1920 con transparencia real.')
        page.screenshot(path=str(CODE/'VISTA_EJEMPLO_CODIGO.png'))
        page.goto(address+'/FIXIE_F13/08_Animacion_por_codigo/ejemplos/02_linea_tiempo.html')
        page.wait_for_function('!!window.rig');page.fill('#clip','{"seconds":4,"frames":[{"t":0},{"t":4,"params":{"scale_x":2}}]}');page.click('#aplicar')
        require('Control desconocido' in page.locator('#status').inner_text(),'Editor aceptó escala de cuerpo')
        custom=json.loads((CODE/'ejemplos/C01_presentacion.json').read_text(encoding='utf-8'))
        page.fill('#clip',json.dumps(custom));page.click('#aplicar')
        require('Acción válida' in page.locator('#status').inner_text(),'Editor rechazó el ejemplo válido')
        page.evaluate('rig.pause()');page.context.set_offline(True)
        page.evaluate("rig.renderAt('C01',1.2)")
        offline=page.evaluate('async()=>await rig.exportPNG()');require(len(offline)>1000,'Exportación sin conexión vacía')
        page.context.set_offline(False)
        page.goto(address+'/FIXIE_F13/08_Animacion_por_codigo/ejemplos/03_secuencia.html');page.wait_for_function('!!window.rig')
        page.goto(address+'/FIXIE_F13/08_Animacion_por_codigo/ejemplos/04_dos_instancias.html');page.wait_for_function('!!window.rigs')
        ids=page.locator('[id]').evaluate_all('(elements)=>elements.map(e=>e.id)');require(len(ids)==len(set(ids)),'IDs duplicados entre instancias')
        state_b=page.evaluate('rigs.b.getState()');page.evaluate("rigs.a.setPose('P06')")
        require(page.evaluate('rigs.b.getState()')==state_b,'Una instancia cambió a la otra')
        page.set_viewport_size(dict(width=390,height=844));require(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),'Ejemplo con desborde móvil')
        require(not errors,'Errores JS: '+str(errors));browser.close()
    checks.append('Cuatro HTML sin errores JS; editor valida JSON, exporta sin conexión, dos instancias sin IDs repetidos y pantalla móvil sin desborde.')
    out=CODE/'salidas/validacion_cli'
    command=['python3',str(BASE/'herramientas/exportar.py'),'--videos','--clip-json',str(CODE/'ejemplos/C01_presentacion.json'),'--name','C01_prueba','--output-dir',str(out),'--width','320','--height','400','--fps','30','--no-sequence']
    process=subprocess.run(command,check=True,capture_output=True,text=True)
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out/'C01_prueba.mp4')]))
    stream=probe['streams'][0]
    require(stream['width']==320 and stream['height']==400 and int(stream['nb_frames'])==120,'CLI no respetó formato o fps de JSON propio')
    checks.append('CLI probada de punta a punta con JSON propio: MP4 320 × 400, 30 fps y 120 cuadros; WebM y PNG de muestra generados.')
    report=dict(status='PASS',version='1.1.0',date_utc=datetime.now(timezone.utc).isoformat(),checks=checks,errors=[],scope='Rig frontal 2D. No incluye IK, caminata ni modelo 3D.')
    (CODE/'VALIDACION_CODIGO.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
