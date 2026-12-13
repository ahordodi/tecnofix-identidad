"""Crea un visor autónomo: funciona por doble clic y sin conexión."""
from pathlib import Path
import json
from fixie_f13 import BASE, build

TEMPLATE = r'''<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fixie F13 · Estudio del personaje</title>
<style>
@font-face{font-family:Space;src:url('../TECNOFIX_R05/00_Guia_y_fuentes/SpaceGrotesk-400.ttf')}@font-face{font-family:Space;src:url('../TECNOFIX_R05/00_Guia_y_fuentes/SpaceGrotesk-700.ttf');font-weight:700}
:root{color-scheme:dark;--navy:#142c3a;--paper:#f7f4ed;--orange:#f08a25;--line:#ffffff24}*{box-sizing:border-box}body{margin:0;background:#0c1f2b;color:var(--paper);font-family:Space,system-ui,sans-serif}header{padding:24px 30px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:18px}h1{font-size:28px;margin:0;letter-spacing:-1px}header p{margin:6px 0 0;color:#b6c6ce;font-size:14px}nav{display:flex;gap:8px;flex-wrap:wrap}a{color:#ffc181;text-decoration:none}nav a,.button,button{background:#203b4b;border:1px solid #ffffff29;color:var(--paper);border-radius:9px;padding:10px 13px;font:inherit;font-size:13px;cursor:pointer}a:hover,button:hover{filter:brightness(1.2)}button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--orange);outline-offset:3px}main{max-width:1500px;margin:auto;display:grid;grid-template-columns:minmax(360px,1fr) 370px;gap:22px;padding:24px}.stage{position:relative;min-height:650px;height:calc(100vh - 155px);max-height:1000px;border-radius:20px;background:var(--paper);overflow:hidden;display:flex;align-items:center;justify-content:center}.stage.transparent{background-color:#e9e9e9;background-image:linear-gradient(45deg,#d8d8d8 25%,transparent 25%),linear-gradient(-45deg,#d8d8d8 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#d8d8d8 75%),linear-gradient(-45deg,transparent 75%,#d8d8d8 75%);background-size:24px 24px;background-position:0 0,0 12px,12px -12px,-12px 0}.stage>svg{display:block;width:100%;height:100%;max-height:100%}.tag{position:absolute;top:20px;left:20px;color:#142c3a;background:#f7f4edd9;border:1px solid #142c3a22;padding:8px 11px;border-radius:20px;font-size:12px}.controls{display:flex;flex-direction:column;gap:16px}.card{padding:19px;background:#142c3a;border:1px solid var(--line);border-radius:16px}h2{font-size:16px;margin:0 0 12px}label{font-size:13px;color:#cbd8de;display:block;margin:12px 0 6px}select{width:100%;background:#0c202e;color:var(--paper);padding:10px;border:1px solid #ffffff30;border-radius:8px;font:inherit;font-size:14px}.row{display:flex;gap:8px;align-items:center;margin-top:12px}.row>*{flex:1}.primary{background:var(--orange);color:#142c3a;font-weight:700}input[type=range]{width:100%;accent-color:var(--orange)}.hint{font-size:12px;line-height:1.6;color:#b6c6ce;margin:9px 0 0}output{color:#ffc181;float:right}.links{display:grid;gap:9px;font-size:13px}.status{font-size:12px;color:#b6c6ce;min-height:20px}summary{cursor:pointer;font-size:14px}details label{margin-top:15px}footer{padding:0 28px 24px;color:#91a6b1;font-size:12px}@media(max-width:850px){header{align-items:flex-start;flex-direction:column}main{grid-template-columns:1fr;padding:14px}.stage{min-height:480px;height:65vh}.controls{display:grid;grid-template-columns:1fr 1fr}.controls .wide{grid-column:1/-1}}@media(max-width:520px){.controls{display:flex}.stage{min-height:420px}header{padding:19px}}
</style></head><body>
<header><div><h1>FIXIE <span style="color:var(--orange)">F13</span></h1><p>Personaje de TECNOFIX · Estudio de animación 2D · v1.1</p></div><nav><a href="08_Animacion_por_codigo/GUIA_ANIMACION_POR_CODIGO.pdf">Guía por código</a><a href="MANUAL_FIXIE_F13.pdf">Manual PDF</a><a href="MANUAL_FIXIE_F13.md">Manual editable</a><a href="02_Vector/FIXIE_F13_master.svg" download>Maestro SVG</a></nav></header>
<main><section class="stage" id="stage" aria-label="Vista de Fixie"><div class="tag">F13 · Robusto · Pies plantados</div>__SVG__</section>
<aside class="controls"><section class="card"><h2>Expresión y pose</h2><label for="expression">Ojos</label><select id="expression"></select><label for="pose">Cuerpo</label><select id="pose"></select><p class="hint" id="expressionNote"></p><div class="row"><button id="blink">Parpadear</button><button id="reset">Volver a neutral</button></div></section>
<section class="card"><h2>Movimiento</h2><label for="clip">Acción de ejemplo</label><select id="clip"></select><div class="row"><button class="primary" id="play">Reproducir</button><button id="pause">Pausar</button></div><label for="time">Tiempo <output id="timeText">0.00 s</output></label><input id="time" type="range" min="0" max="4" step="0.01" value="0"><p class="hint">Los ocho ciclos vuelven a neutral. Podés detener cualquier cuadro y descargarlo.</p></section>
<section class="card"><h2>Exportar cuadro</h2><label for="background">Fondo del PNG</label><select id="background"><option value="transparent">Transparente</option><option value="paper" selected>Marfil</option></select><button id="download" class="primary" style="width:100%;margin-top:12px">Descargar PNG · 1280 × 1600</button><p class="hint">Para superponerlo en fotos o videos, elegí transparente. El tablero cuadriculado no se exporta.</p><p id="status" class="status" aria-live="polite"></p></section>
<section class="card wide"><details><summary>Ajustes de cabeza, ojos y brazos</summary><div id="sliders"></div><p class="hint">Los lados L / R son de Fixie. Su brazo izquierdo se ve a tu derecha. Girar estas piezas no produce un giro 3D del personaje.</p></details></section>
<section class="card links wide"><h2>Archivos de producción</h2><a href="01_Referencia/FIXIE_F13_vistas.png">Frente, tres cuartos, perfil y espalda</a><a href="03_Expresiones/FIXIE_F13_expresiones.png">Lámina de 12 expresiones</a><a href="04_Poses/FIXIE_F13_poses.png">Primeras 8 poses</a><a href="04_Poses/FIXIE_F13_poses_adicionales.png">12 poses nuevas</a><a href="08_Animacion_por_codigo/ejemplos/01_basico.html">Ejemplos de código</a><a href="05_Rig_2D/pivotes_y_capas.json">Pivotes, jerarquía y piezas</a><a href="07_Produccion/PROMPTS_Y_GUIA_IA.md">Prompts para Higgsfield y otras herramientas</a><a href="06_Animacion/A02_saludo.mp4">Ver saludo MP4</a></section></aside></main>
<footer>El maestro SVG es una reconstrucción vectorial para animación frontal. Las vistas ilustradas acompañan la construcción. No incluye un rig 3D, archivo de After Effects ni Live2D. Todo el visor funciona sin conexión.</footer>
<script id="fixie-data" type="application/json">__DATA__</script>
<script>__ENGINE__</script>
<script>
'use strict';
const DATA=JSON.parse(document.getElementById('fixie-data').textContent),$=id=>document.getElementById(id),art=$('stage').querySelector('svg');
const rig=FixieEngine.createController(art,DATA);let activeClip='A01';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function sync(){const state=rig.getState();$('expression').value=state.expression;$('expressionNote').textContent=DATA.expressions[state.expression].note;$('time').value=rig.time;$('timeText').textContent=rig.time.toFixed(2)+' s';$('play').textContent=rig.playing?'Reproduciendo…':'Reproducir';for(const input of document.querySelectorAll('[data-param]')){input.value=state.params[input.dataset.param];$('out_'+input.dataset.param).textContent=Number(input.value).toFixed(1);}}
function renderAt(id,t){activeClip=id;$('time').max=rig.clips.get(id).seconds;rig.renderAt(id,t);return rig.getSVG();}
function setPose(id){rig.setPose(id);$('pose').value=id;sync();}
function setExpression(id){rig.setExpression(id);sync();}
for(const [code,e] of Object.entries(DATA.expressions))$('expression').insertAdjacentHTML('beforeend',`<option value="${code}">${code} · ${esc(e.name)}</option>`);
for(const [code,p] of Object.entries(DATA.poses))$('pose').insertAdjacentHTML('beforeend',`<option value="${code}">${code} · ${esc(p.name)}</option>`);
for(const [code,a] of Object.entries(DATA.animations))$('clip').insertAdjacentHTML('beforeend',`<option value="${code}">${code} · ${esc(a.name)} · ${a.seconds} s</option>`);
for(const key of ['head','body','gaze_x','gaze_y','shoulder_R','elbow_R','shoulder_L','elbow_L']){const rule=DATA.controls[key];$('sliders').insertAdjacentHTML('beforeend',`<label for="ctrl_${key}">${esc(rule.label)}<output id="out_${key}">0</output></label><input id="ctrl_${key}" data-param="${key}" type="range" min="${rule.min}" max="${rule.max}" step="0.1" value="${DATA.default[key]}">`);$('ctrl_'+key).oninput=e=>{rig.setControls({[key]:Number(e.target.value)});sync();};}
rig.onFrame=sync;
$('expression').onchange=e=>setExpression(e.target.value);$('pose').onchange=e=>setPose(e.target.value);$('clip').onchange=e=>{renderAt(e.target.value,0);sync();};$('play').onclick=()=>{rig.play(activeClip,{loop:true});sync();};$('pause').onclick=()=>{rig.pause();sync();};$('time').oninput=e=>{renderAt(activeClip,Number(e.target.value));sync();};$('reset').onclick=()=>setPose('P01');$('background').onchange=e=>$('stage').classList.toggle('transparent',e.target.value==='transparent');$('blink').onclick=()=>rig.blink();
$('download').onclick=async()=>{try{rig.pause();sync();$('status').textContent='Preparando PNG…';const data=await rig.exportPNG({background:$('background').value}),a=document.createElement('a');a.href=data;a.download='Fixie_F13_'+rig.getState().expression+'.png';a.click();$('status').textContent='PNG exportado.';}catch(e){$('status').textContent='No se pudo exportar: '+e.message;}};
window.FIXIE={engine:rig,data:DATA,setPose,setExpression,renderAt,getSvg:()=>rig.getSVG(),getState:()=>rig.getState(),sample:(id,t)=>FixieEngine.sampleClip(rig.clips.get(id),t,DATA),addClip:(id,clip)=>rig.addClip(id,clip),exportPNG:(width=1280,height=1600,background='transparent')=>rig.exportPNG({width,height,background})};sync();
</script></body></html>'''


def main():
    current=BASE/'11_Fixie_en_video/construir.py'
    if current.exists():
        import runpy
        runpy.run_path(str(current),run_name='__main__')
        return
    dynamic=BASE/'10_Rig_Dinamico/herramientas/construir_rig.py'
    if dynamic.exists():
        import importlib.util
        import sys
        sys.path.insert(0,str(dynamic.parent))
        spec=importlib.util.spec_from_file_location('fixie_dynamic_builder',dynamic)
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.build_viewer()
        return
    data=json.loads((BASE/'07_Produccion/controles.json').read_text(encoding='utf-8'))
    doc=TEMPLATE.replace('__SVG__',build()).replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/')).replace('__ENGINE__',(BASE/'08_Animacion_por_codigo/fixie-engine.js').read_text(encoding='utf-8'))
    (BASE/'ABRIR_FIXIE.html').write_text(doc,encoding='utf-8')
    print('Visor autónomo creado.')


if __name__=='__main__': main()
