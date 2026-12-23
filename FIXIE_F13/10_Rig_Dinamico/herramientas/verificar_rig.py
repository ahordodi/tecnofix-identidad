"""Prueba el rig en Chromium: geometría, apoyos, tiempos, interfaz y exportación."""
from pathlib import Path
import argparse
import base64
import io
import json
import shutil
import sys
import tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'herramientas'))
from exportar import local_server


def require(value,message):
    if not value:
        raise AssertionError(message)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capturas',type=Path,default=Path(tempfile.gettempdir())/'fixie-rig-revision')
    args=parser.parse_args();args.capturas.mkdir(parents=True,exist_ok=True)
    errors=[];checks=[]
    with sync_playwright() as pw,local_server() as address:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        page=browser.new_page(viewport={'width':1500,'height':1080})
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.clock.install()
        page.goto(address+'/FIXIE_F13/10_Rig_Dinamico/VER_RIG_DINAMICO.html')
        page.wait_for_function('!!window.FIXIE');page.evaluate('FIXIE.engine.pause()')
        result=page.evaluate('''()=>{
          const rig=FIXIE.engine,ids=['head_fin','head_shell','visor','neck','torso_shell','pelvis','shoulder_shell_R','shoulder_shell_L','arm_R','arm_L','forearm_R','forearm_L','leg_R','leg_L','shin_R','shin_L','foot_R','foot_L'];
          const signature=()=>JSON.stringify(ids.map(id=>[id,[...rig.node(id).children].filter(e=>['path','rect','circle'].includes(e.localName)).map(e=>[e.localName,[...e.attributes].map(a=>[a.name,a.value])])]));
          const original=signature(),bounds=[],problems=[];let maxError=0;
          for(const code of Object.keys(FIXIE.actions))for(let i=0;i<=32;i++){
            const t=i/8;FIXIE.renderAt(code,t);
            if(signature()!==original)problems.push(code+' cambió una carcasa');
            const svg=rig.svg,root=rig.node('fixie_root'),inverse=svg.getScreenCTM().inverse(),points=[];
            // Medir cada trazo en el escenario: la caja de un grupo anidado puede
            // inflarse al combinar rotaciones que se compensan entre sí.
            for(const leaf of root.querySelectorAll('path,rect,circle')){
              const box=leaf.getBBox(),matrix=inverse.multiply(leaf.getScreenCTM());
              for(const xy of [[box.x,box.y],[box.x+box.width,box.y],[box.x,box.y+box.height],[box.x+box.width,box.y+box.height]])points.push(new DOMPoint(...xy).matrixTransform(matrix));
            }
            const rect=[Math.min(...points.map(p=>p.x)),Math.min(...points.map(p=>p.y)),Math.max(...points.map(p=>p.x)),Math.max(...points.map(p=>p.y))];bounds.push({code,t,rect});
            const frame=svg.viewBox.baseVal;
            if(rect[0]<frame.x+5||rect[1]<frame.y+5||rect[2]>frame.x+frame.width-5||rect[3]>frame.y+frame.height-5)problems.push({code,t,clipping:rect});
            for(const side of ['R','L']){
              const world=svg.getScreenCTM().inverse().multiply(rig.node('foot_'+side).getScreenCTM()),target=rig.getState().motion.feet[side].target;
              maxError=Math.max(maxError,Math.hypot(world.e-target.x,world.f-target.y));
            }
          }
          for(const code of Object.keys(FIXIE.data.poses)){rig.setPose(code);if(signature()!==original)problems.push(code+' cambió una carcasa');}
          for(const code of Object.keys(FIXIE.data.animations))for(const t of [0,.4,1.2,2.6,4]){
            const dynamic=rig.sample(code,t),classic=FixieEngine.sampleClip(FIXIE.data.animations[code],t,FIXIE.data);
            if(JSON.stringify(dynamic)!==JSON.stringify(classic))problems.push(code+' cambió la acción clásica');
          }
          return {states:bounds.length,maxRenderedFootError:maxError,problems,bounds};
        }''')
        page.evaluate("FIXIE.renderAt('D01',.95)")
        preview=page.evaluate('async()=>await FIXIE.exportPNG(1080,1350,"paper")')
        (args.capturas/'equilibrio.png').write_bytes(base64.b64decode(preview.split(',',1)[1]))
        (args.capturas/'encuadres.json').write_text(json.dumps(result,ensure_ascii=False),encoding='utf-8')
        require(not result['problems'],json.dumps(result['problems'][:12]))
        require(result['maxRenderedFootError']<1e-3,'El apoyo real del SVG no coincide con la IK')
        checks.append('330 cuadros SVG sin recortes; 18 piezas rígidas idénticas; apoyos comprobados en las matrices reales del navegador.')
        checks.append('Las veinte poses conservan su geometría y las ocho acciones anteriores dan los mismos estados.')
        page.evaluate("FIXIE.addClip('CUSTOM',{name:'Prueba clásica',seconds:2,frames:[{t:0},{t:1,pose:'P12'},{t:2}]});FIXIE.renderAt('CUSTOM',1)")
        require(page.evaluate('FIXIE.getState().expression')=='E02','La API global no admite el JSON clásico propio')
        page.evaluate("FIXIE.addAction({kind:'fixie-dynamic',id:'D11',name:'Prueba propia',seconds:2,tracks:{root_x:[[0,0],[1,10],[2,0]]}});FIXIE.renderAt('D11',1)")
        require(page.evaluate('FIXIE.getState().motion.id')=='D11','La API global no admite acciones dinámicas propias')
        page.select_option('#clip','D09');page.click('#play');page.clock.run_for(1000)
        require(.97<=page.evaluate('FIXIE.engine.time')<=1.03,'Reproducción fuera de tiempo')
        page.click('#play');frozen=page.evaluate('FIXIE.getState()');page.clock.run_for(500)
        require(page.evaluate('FIXIE.getState()')==frozen,'Pausa inestable')
        page.select_option('#speed','1.25');page.dispatch_event('#play','click')
        before=page.evaluate('FIXIE.engine.time');page.clock.run_for(400)
        elapsed=page.evaluate('FIXIE.engine.time')-before;page.evaluate('FIXIE.engine.pause()')
        require(.47<=elapsed<=.53,'Velocidad incorrecta: '+str(elapsed))
        page.evaluate("FIXIE.renderAt('D02',1.2);window.transitionResult=null;FIXIE.engine.playAction('D06').then(v=>window.transitionResult=v)")
        page.clock.run_for(500)
        require(page.evaluate('window.transitionResult.finished') is True,'La transición no terminó')
        require(page.evaluate('FIXIE.getState().motion.id')=='D06','La transición reprodujo otra acción')
        page.evaluate("window.cancelled=null;FIXIE.engine.playAction('D03').then(v=>window.cancelled=v);FIXIE.engine.pause()")
        page.clock.run_for(500)
        require(page.evaluate('window.cancelled.finished') is False,'Una transición cancelada se reactivó')
        require(page.evaluate('FIXIE.engine.playing') is False,'La cancelación dejó un bucle activo')
        checks.append('Reproducción, pausa, velocidad, transición suave y cancelación correctas con reloj virtual.')
        page.evaluate("FIXIE.renderAt('D02',1.25)");first=page.evaluate('FIXIE.getSvg()')
        page.evaluate("FIXIE.renderAt('D02',1.25)")
        require(page.evaluate('FIXIE.getSvg()')==first,'El mismo cuadro cambió al recalcularse')
        require('<image' not in first and '<path' in first,'El SVG exportado no es geometría nativa')
        page.context.set_offline(True)
        png=page.evaluate('async()=>await FIXIE.exportPNG(1080,1350,"transparent")')
        payload=base64.b64decode(png.split(',',1)[1])
        with Image.open(io.BytesIO(payload)) as image:
            require(image.size==(1080,1350) and image.mode=='RGBA' and image.getchannel('A').getextrema()==(0,255),'Exportación PNG incorrecta')
        (args.capturas/'D02_saludo.png').write_bytes(payload)
        page.context.set_offline(False)
        page.click('#compare');page.screenshot(path=str(args.capturas/'comparacion_escritorio.png'))
        page.evaluate("FIXIE.renderAt('D10',1.24)")
        page.screenshot(path=str(args.capturas/'salto_escritorio.png'))
        ids=page.locator('[id]').evaluate_all('(elements)=>elements.map(e=>e.id)')
        require(len(ids)==len(set(ids)),'Identificadores repetidos entre instancias')
        page.set_viewport_size({'width':390,'height':844})
        require(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),'Desborde horizontal en celular')
        page.screenshot(path=str(args.capturas/'celular.png'))
        checks.append('Dos instancias aisladas, exportación SVG nativa y PNG transparente sin conexión, pantalla de celular sin desborde.')
        page.goto(address+'/FIXIE_F13/10_Rig_Dinamico/VER_RIG_DINAMICO.html');page.wait_for_function('!!window.FIXIE')
        page.evaluate('FIXIE.engine.pause()')
        require(page.locator('#clip option').count()==18,'Faltan acciones en el estudio autónomo')
        require(not errors,'Errores JavaScript: '+str(errors))
        browser.close()
    report={'status':'PASS','version':'1.3.0','rendered_states':result['states'],'max_rendered_foot_error_svg_units':result['maxRenderedFootError'],'desktop':[1500,1080],'mobile':[390,844],'checks':checks,'javascript_errors':errors,'file_protocol_tested':False,'transport':'HTTP local; exportación probada también sin conexión'}
    (ROOT/'VALIDACION_NAVEGADOR.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    main()
