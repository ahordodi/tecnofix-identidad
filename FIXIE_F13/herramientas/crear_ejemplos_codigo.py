"""Ejemplos reales, esquema JSON y datos del SDK, sin servidor obligatorio."""
import json
from fixie_f13 import BASE, build, animation_data
from movimiento import CONTROLS, EASINGS

CODE=BASE/'08_Animacion_por_codigo'

SHELL='''<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fixie · __TITLE__</title><style>
*{box-sizing:border-box}body{margin:0;background:#102632;color:#f7f4ed;font:15px system-ui,sans-serif}header{padding:22px 28px;border-bottom:1px solid #ffffff22}h1{font-size:26px;margin:0 0 9px}nav{display:flex;gap:16px;flex-wrap:wrap}a{color:#ffbb78}main{display:grid;grid-template-columns:minmax(300px,1fr) minmax(320px,470px);gap:24px;max-width:1400px;margin:auto;padding:24px}.stage{background:#f7f4ed;border-radius:18px;min-height:600px;height:76vh;display:flex;align-items:center;justify-content:center;overflow:hidden}.stage svg{width:100%;height:100%}.panel{background:#193745;padding:22px;border-radius:18px;align-self:start}button,select{font:inherit;background:#f08a25;color:#142c3a;border:0;border-radius:8px;padding:11px 14px;margin:6px 5px 6px 0;cursor:pointer}button:focus-visible,a:focus-visible,textarea:focus-visible,input:focus-visible{outline:3px solid #ffc181;outline-offset:3px}pre,textarea{font:12px/1.6 ui-monospace,monospace;background:#081b27;color:#f7f4ed;border:1px solid #ffffff33;border-radius:8px;padding:14px;white-space:pre-wrap;overflow-wrap:anywhere;width:100%}textarea{height:390px;resize:vertical}input[type=range]{width:100%;accent-color:#f08a25}p{line-height:1.6}.status{color:#ffc181;min-height:25px}.error{color:#ffb4a6}label{display:block;margin:13px 0}footer{padding:0 28px 25px;color:#c6d2d8;font-size:13px}@media(max-width:800px){main{grid-template-columns:1fr;padding:14px}.stage{height:60vh;min-height:430px}}
</style></head><body><header><h1>__TITLE__</h1><nav><a href="01_basico.html">1 · Controles</a><a href="02_linea_tiempo.html">2 · JSON</a><a href="03_secuencia.html">3 · Secuencia</a><a href="04_dos_instancias.html">4 · Dos instancias</a><a href="../GUIA_ANIMACION_POR_CODIGO.pdf">Guía PDF</a></nav></header><main><section class="stage" id="stage">__SVG__</section><section class="panel">__PANEL__</section></main><footer>F13 corregido · Mismas piezas y proporciones · JavaScript y SVG · Funciona sin conexión.</footer><script src="../fixie-engine.js"></script><script src="../fixie-data.js"></script><script>__SCRIPT__</script></body></html>'''


def page(filename,title,panel,script,art=None):
    art=art or build().replace('<svg ','<svg id="fixie" ',1)
    html=SHELL.replace('__TITLE__',title).replace('__PANEL__',panel).replace('__SCRIPT__',script).replace('__SVG__',art)
    (CODE/'ejemplos'/filename).write_text(html,encoding='utf-8')


def main():
    (CODE/'ejemplos').mkdir(parents=True,exist_ok=True);data=animation_data()
    custom=dict(name='Presentación personalizada',seconds=4,fps=24,stateMode='hold',ease='smoothstep',frames=[
        dict(t=0,pose='P01'),dict(t=.8,pose='P12',ease='easeOutCubic'),dict(t=2.4,pose='P12',params=dict(head=-3,gaze_x=-.6),ease='linear'),dict(t=3.5,pose='P01'),dict(t=4,pose='P01')],blinks=[[.7,.9],[2.7,2.9]])
    reel=dict(name='Consejo técnico · 12 segundos',seconds=12,fps=30,stateMode='hold',ease='smoothstep',frames=[
        dict(t=0,pose='P01'),dict(t=1,pose='P09'),dict(t=2.3,pose='P05'),dict(t=4.5,pose='P05',params=dict(head=3)),dict(t=5.3,pose='P13'),dict(t=7.5,pose='P13'),dict(t=8.2,pose='P16'),dict(t=10.5,pose='P20'),dict(t=12,pose='P01')],blinks=[[.8,1],[5.1,5.4],[10.3,10.6]])
    for filename,clip in [('C01_presentacion.json',custom),('C02_consejo_reel.json',reel)]:
        (CODE/'ejemplos'/filename).write_text(json.dumps({'$schema':'../clip.schema.json',**clip},ensure_ascii=False,indent=2),encoding='utf-8')
    rules={key:dict(type='number',minimum=rule['min'],maximum=rule['max'],description=rule['label']+' · '+rule['unit']) for key,rule in CONTROLS.items()}
    schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Acción Fixie F13 v1.1','type':'object','required':['seconds','frames'],'additionalProperties':False,'properties':{
        '$schema':{'type':'string'},'name':{'type':'string'},'seconds':{'type':'number','exclusiveMinimum':0,'maximum':120},'fps':{'type':'integer','minimum':1,'maximum':60,'default':24},'stateMode':{'enum':['midpoint','hold'],'default':'midpoint'},'ease':{'enum':EASINGS,'default':'smoothstep'},
        'blinks':{'type':'array','items':{'type':'array','prefixItems':[{'type':'number','minimum':0},{'type':'number','minimum':0}],'minItems':2,'maxItems':2}},
        'frames':{'type':'array','minItems':2,'items':{'type':'object','required':['t'],'additionalProperties':False,'properties':{
            't':{'type':'number','minimum':0},'pose':{'enum':list(data['poses'])},'expression':{'enum':list(data['expressions'])},'ease':{'enum':EASINGS},'params':{'type':'object','additionalProperties':False,'properties':rules},'hands':{'type':'object','additionalProperties':False,'properties':{side:{'enum':list(data['hands'])} for side in ['R','L']}}}}}}}
    (CODE/'clip.schema.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2),encoding='utf-8')
    panel='''<h2>Controlar el personaje</h2><p>Probá las poses y después mirá las llamadas de código. La geometría del cuerpo se conserva.</p><button id="presenta">Presentar</button><button id="escucha">Escuchar</button><button id="anima">Animar</button><button id="pausa">Pausar</button><button id="blink">Parpadear</button><button id="neutral">Neutral</button><pre>const rig = FixieEngine.createController(
  document.querySelector('#fixie'), FIXIE_DATA
);
rig.setPose('P12');
rig.setExpression('E03');
rig.lookAt(1, 0);
rig.play('A06', {loop: true});</pre><button id="png">Descargar PNG transparente</button><p class="status" id="status" aria-live="polite"></p>'''
    script="""const rig=FixieEngine.createController(document.querySelector('#fixie'),FIXIE_DATA);window.rig=rig;const $=id=>document.getElementById(id);$('presenta').onclick=()=>rig.setPose('P12');$('escucha').onclick=()=>rig.setPose('P09');$('anima').onclick=()=>rig.play('A06',{loop:true});$('pausa').onclick=()=>rig.pause();$('blink').onclick=()=>rig.blink();$('neutral').onclick=()=>rig.setPose('P01');$('png').onclick=async()=>{rig.pause();const a=document.createElement('a');a.href=await rig.exportPNG();a.download='Fixie_F13_codigo.png';a.click();$('status').textContent='PNG transparente exportado.';};"""
    page('01_basico.html','Fixie · 1. Controles por código',panel,script)
    panel='''<h2>Una acción escrita en JSON</h2><p>Cambiá una pose, un ángulo o un tiempo. El motor revisa los datos antes de reproducirlos.</p><label for="clip">Keyframes</label><textarea id="clip" spellcheck="false"></textarea><button id="aplicar">Validar y reproducir</button><button id="pausa">Pausar</button><label for="time">Tiempo <output id="clock">0.00 s</output></label><input id="time" type="range" min="0" max="4" step="0.01" value="0"><button id="json">Descargar JSON</button><button id="svg">Descargar SVG del cuadro</button><p class="status" id="status" aria-live="polite"></p>'''
    script="const DEFAULT_CLIP="+json.dumps(custom,ensure_ascii=False)+";"+r'''
const rig=FixieEngine.createController(document.querySelector('#fixie'),FIXIE_DATA);window.rig=rig;const $=id=>document.getElementById(id);$('clip').value=JSON.stringify(DEFAULT_CLIP,null,2);rig.addClip('C01',DEFAULT_CLIP);rig.onFrame=({time})=>{$('time').value=time;$('clock').textContent=time.toFixed(2)+' s';};
$('aplicar').onclick=()=>{try{const clip=JSON.parse($('clip').value);rig.addClip('C01',clip);$('time').max=clip.seconds;rig.renderAt('C01',0);rig.play('C01',{loop:true});$('status').textContent='Acción válida. Reproduciendo.';$('status').classList.remove('error');}catch(error){$('status').textContent=error.message;$('status').classList.add('error');}};$('pausa').onclick=()=>rig.pause();$('time').oninput=e=>rig.renderAt('C01',Number(e.target.value));
function download(text,type,name){const url=URL.createObjectURL(new Blob([text],{type})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
$('json').onclick=()=>{try{const clip=JSON.parse($('clip').value);FixieEngine.normalizeClip(clip,FIXIE_DATA);download(JSON.stringify(clip,null,2),'application/json','C01_mi_animacion.json');}catch(error){$('status').textContent=error.message;}};$('svg').onclick=()=>{rig.pause();download(rig.getSVG(),'image/svg+xml','Fixie_F13_cuadro.svg');};
'''.replace('\n+','\n')
    page('02_linea_tiempo.html','Fixie · 2. Editor de tiempos y curvas',panel,script)
    panel='''<h2>Encadenar acciones</h2><p>Saludo → presentación → despedida. Cada acción vuelve a neutral; la secuencia dura 12 segundos.</p><button id="secuencia">Reproducir secuencia</button><button id="cancelar">Cancelar</button><button id="transicion">Transición a pregunta</button><pre>await rig.playSequence(
  ['A02', 'A06', 'A08'], {speed: 1}
);

await rig.transitionToPose('P18', {
  seconds: 0.8, ease: 'easeInOutSine'
});</pre><p class="status" id="status" aria-live="polite">Listo.</p>'''
    script="""const rig=FixieEngine.createController(document.querySelector('#fixie'),FIXIE_DATA);window.rig=rig;const $=id=>document.getElementById(id);$('secuencia').onclick=async()=>{$('status').textContent='Secuencia en curso…';const result=await rig.playSequence(['A02','A06','A08']);$('status').textContent=result.finished?'Secuencia terminada.':'Secuencia cancelada.';};$('cancelar').onclick=()=>{rig.pause();$('status').textContent='Pausado.';};$('transicion').onclick=async()=>{await rig.transitionToPose('P18',{seconds:.8,ease:'easeInOutSine'});$('status').textContent='Pose de pregunta.';};"""
    page('03_secuencia.html','Fixie · 3. Secuencias y transiciones',panel,script)
    art='<div style="display:flex;width:100%;height:100%">'+build().replace('<svg ','<svg id="fixieA" ',1)+build().replace('<svg ','<svg id="fixieB" ',1)+'</div>'
    panel='''<h2>Instancias independientes</h2><p>Cada controlador aísla los identificadores del SVG. Cambiar uno no altera al otro ni su recorte del visor.</p><button id="a">Animar A</button><button id="b">Animar B</button><button id="stop">Pausar ambos</button><pre>const a = FixieEngine.createController(
  document.querySelector('#fixieA'), FIXIE_DATA
);
const b = FixieEngine.createController(
  document.querySelector('#fixieB'), FIXIE_DATA
);
a.play('A02');
b.play('A05');</pre>'''
    script="""const a=FixieEngine.createController(document.querySelector('#fixieA'),FIXIE_DATA),b=FixieEngine.createController(document.querySelector('#fixieB'),FIXIE_DATA);window.rigs={a,b};b.setPose('P18');document.getElementById('a').onclick=()=>a.play('A02');document.getElementById('b').onclick=()=>b.play('A05');document.getElementById('stop').onclick=()=>{a.pause();b.pause();};"""
    page('04_dos_instancias.html','Fixie · 4. Dos instancias',panel,script,art)
    print('Cuatro ejemplos HTML, dos acciones JSON y esquema creados.')


if __name__=='__main__':main()
