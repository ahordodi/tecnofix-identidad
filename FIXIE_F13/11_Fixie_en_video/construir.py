"""Genera el estudio 1.4 con los maestros originales, sin tocar los visores históricos."""
from pathlib import Path
import sys
import json
here=Path(__file__).resolve().parent
root=here.parent
sys.path.insert(0,str(root/'10_Rig_Dinamico/herramientas'))
from construir_rig import TEMPLATE,build,animation_data
from acciones import library

def generate():
    body=TEMPLATE
    def edit(old,new):
        nonlocal body
        if old not in body: raise ValueError(old)
        body=body.replace(old,new)
    edit("old.svg.setAttribute('viewBox',FixieDynamics.frame.join(' '))","old.svg.setAttribute('viewBox',rig.svg.getAttribute('viewBox'))")
    edit('__SVG__',build())
    edit('__OLD_SVG__',build())
    edit('__DATA__',json.dumps(animation_data(),ensure_ascii=False))
    edit('__ACTIONS__',json.dumps(library(),ensure_ascii=False))
    edit('__ENGINE__',(root/'08_Animacion_por_codigo/fixie-engine.js').read_text())
    edit('__DYNAMICS__',(root/'10_Rig_Dinamico/fixie-dynamics.js').read_text()+'\n'+(here/'fixie-stickers.js').read_text())
    edit('const DATA=JSON.parse','const SOURCE=JSON.parse')
    edit(',ACTIONS=JSON.parse',',RAW=JSON.parse')
    edit('const rig=FixieDynamics.createController',"""const DATA=FixieStickers.prepare(SOURCE),ACTIONS=FixieStickers.actions(DATA,RAW);
const rig=new FixieStickers.StickerController""")
    edit("querySelector('svg'),DATA);let activeClip","querySelector('svg'),SOURCE);let activeClip")
    edit("function updateComparison(){if(!comparing)return;", """function updateComparison(){if(!comparing)return;
if($('pose').value){const id=$('pose').value,ref=SOURCE.poses[id]?id:'P01';old.setPose(ref);$('oldLabel').textContent=SOURCE.poses[ref].name;return;}""")
    edit("rig.setPose(id);old.setPose(id);","rig.setPose(id);")
    edit("'Fixie_F13_'+activeClip+","'Fixie_F13_'+($('pose').value||activeClip)+")
    edit("else rig.play(activeClip","else {announce(activeClip);rig.play(activeClip")
    edit("value)});sync();};\n$('restart')","value)});}sync();};\n$('restart')")
    edit('<nav>', '<nav><a class="button primary" href="11_Fixie_en_video/FIXIE_EN_VIDEO.html">Usar en mi video</a>')
    edit('Movimiento · v1.3','Stickers · v1.4')
    edit('Diez acciones nuevas con cambios de peso, tiempos por articulación, pasos y un salto corto.', '24 animaciones en bucle y 28 poses. Para videos usá los WebM con transparencia. Para mensajes, probá los GIF.')
    edit('las veinte poses originales siguen disponibles','el visor 1.3 se conservan por separado')
    edit('__DYNAMIC__README.md','11_Fixie_en_video/README.md')
    edit('Movimiento nuevo · Cuerpo completo','Stickers · Reels y mensajes')
    edit('__CHAR__','')
    edit('__DYNAMIC__','10_Rig_Dinamico/')
    edit('<p class="hint">Cada acción', '''<div id="media" class="row"><a id="gifLink" class="button" download>GIF</a><a id="webmLink" class="button" download>WebM con alfa</a></div>
<p class="hint" id="mediaHint">Archivos del paquete a velocidad y amplitud originales.</p><p class="hint">Cada acción''')
    edit('function announce(id){',"""function announce(id){
const available=!!ACTIONS[id];
$('media').hidden=$('mediaHint').hidden=!available;
if(available)for(const ext of ['gif','webm'])$(ext+'Link').href='11_Fixie_en_video/'+ext.toUpperCase()+'/Fixie_'+id+'.'+ext;""")
    edit('function setPose(id){',"""function setPose(id){$('media').hidden=$('mediaHint').hidden=true;""")
    (root/'ABRIR_FIXIE.html').write_text(body)
    scripts=[root/'08_Animacion_por_codigo/fixie-engine.js',root/'08_Animacion_por_codigo/fixie-data.js',root/'10_Rig_Dinamico/fixie-dynamics.js',root/'10_Rig_Dinamico/fixie-actions.js',here/'fixie-stickers.js']
    editor=(here/'editor.html.in').read_text().replace('__SVG__',build()).replace('__LIB__',chr(10).join(path.read_text() for path in scripts))
    (here/'FIXIE_EN_VIDEO.html').write_text(editor)
if __name__=='__main__':generate()
