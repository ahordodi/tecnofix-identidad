"""Maqueta los PNG de Fixie como catálogo y galería, sin alterar los dibujos.

Los originales se conservan. Pillow se usa únicamente para leer metadatos y
comprobar el canal alfa. El PDF coloca imágenes con proporción constante.
"""
from pathlib import Path
from html import escape
import hashlib
import json
import shutil
import subprocess
import tempfile
from PIL import Image
from reportlab import rl_config
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[1]
FONTS=REPO/'TECNOFIX_R05/00_Guia_y_fuentes'
INK='#142C3A';PAPER='#F7F4ED';ORANGE='#F08A25';GRAY='#5B6B73'
rl_config.useA85=False


def manifest():
    source=json.loads((ROOT/'03_Datos/catalogo_fuente.json').read_text(encoding='utf-8'))
    records=[];missing=[]
    for pose in source['poses']:
        file=ROOT/'01_PNG'/pose['filename']
        if not file.exists():missing.append(pose['id']);continue
        with Image.open(file) as image:
            if image.mode!='RGBA':raise ValueError(f'{pose["id"]}: el archivo no es PNG RGBA')
            alpha=image.getchannel('A')
            low,high=alpha.getextrema()
            if low!=0 or high!=255:raise ValueError(f'{pose["id"]}: no contiene transparencia y opacidad completas')
            # Umbral de lectura: ignora píxeles casi transparentes de antialias.
            box=alpha.point(lambda value:255 if value>=32 else 0).getbbox()
            if box is None:raise ValueError(f'{pose["id"]}: imagen vacía')
            records.append({k:v for k,v in pose.items() if k!='action'}|dict(src='01_PNG/'+pose['filename'],width=image.width,height=image.height,content_bbox=list(box),bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),alpha=True))
    if missing:raise ValueError('Faltan ilustraciones: '+', '.join(missing))
    if len(records)!=40:raise ValueError('El catálogo debe contener exactamente 40 poses')
    return dict(version=source['version'],date=source['date'],character='Fixie',model='F13',namespace='catalogo40_ilustrado',format='PNG RGBA',paths_relative_to='FIXIE_F13/09_Catalogo_40_poses',poses=records)


def register_fonts():
    pdfmetrics.registerFont(TTFont('Fixie',str(FONTS/'SpaceGrotesk-400.ttf')))
    pdfmetrics.registerFont(TTFont('FixieBold',str(FONTS/'SpaceGrotesk-700.ttf')))


def label(c,text,x,y,size=10,bold=False,color=INK):
    c.setFont('FixieBold' if bold else 'Fixie',size);c.setFillColor(HexColor(color));c.drawString(x,y,text)


def wrapped(c,text,x,top,width,size=11,bold=False,color=INK):
    style=ParagraphStyle('line',fontName='FixieBold' if bold else 'Fixie',fontSize=size,leading=size*1.18,textColor=HexColor(color))
    p=Paragraph(escape(text),style);_,height=p.wrap(width,1000);p.drawOn(c,x,top-height);return height


def make_pdf(data):
    register_fonts();width,height=720,960
    output=ROOT/'02_Catalogo/FIXIE_F13_Catalogo_40_poses.pdf'
    c=canvas.Canvas(str(output),pagesize=(width,height),pageCompression=1)
    c.setTitle('TECNOFIX · Fixie F13 · Catálogo de 40 poses')
    c.setAuthor('TECNOFIX');c.setSubject('Recreación ilustrada de 40 poses, con PNG transparentes individuales')
    margin=28;gap=14;card_w=(width-2*margin-gap)/2;card_h=154;row_gap=9;top=857
    for page in range(1,5):
        c.setFillColor(HexColor(PAPER));c.rect(0,0,width,height,fill=1,stroke=0)
        c.setFillColor(HexColor(INK));c.setFont('FixieBold',16)
        c.drawCentredString(width/2,925,'TECNOFIX · FIXIE F13 · CATÁLOGO DE POSES')
        page_items=[p for p in data['poses'] if p['page']==page]
        c.setFont('FixieBold',11)
        c.drawCentredString(width/2,905,f'PÁGINA {page} DE 4 · {page_items[0]["id"]} A {page_items[-1]["id"]}')
        c.setFont('Fixie',10);c.drawCentredString(width/2,886,page_items[0]['category'])
        for index,pose in enumerate(page_items):
            x=margin+(index%2)*(card_w+gap);y=top-(index//2)*(card_h+row_gap)-card_h
            c.setFillColor(HexColor('#FFFFFF'));c.setStrokeColor(HexColor(INK));c.setLineWidth(1.1)
            c.roundRect(x,y,card_w,card_h,11,fill=1,stroke=1)
            # La imagen se coloca entera; no se recorta ni se deforma.
            area_w=130;area_h=card_h-12
            factor=min(area_w/pose['width'],area_h/pose['height'])
            image_w=pose['width']*factor;image_h=pose['height']*factor
            c.drawImage(ImageReader(str(ROOT/pose['src'])),x+5+(area_w-image_w)/2,y+6+(area_h-image_h)/2,width=image_w,height=image_h,mask='auto')
            tx=x+141;available=card_w-151
            c.setFillColor(HexColor(ORANGE));c.roundRect(tx,y+card_h-33,34,16,8,fill=1,stroke=0)
            label(c,pose['id'],tx+5,y+card_h-29,10,True)
            name_height=wrapped(c,pose['name'],tx,y+card_h-41,available,12.2,True)
            wrapped(c,pose['description'],tx,y+card_h-48-name_height,available,9.8)
            alias=pose['slug'];size=min(8.6,(available-10)/max(1,pdfmetrics.stringWidth(alias,'Fixie',1)))
            c.setFillColor(HexColor('#E5E9EB'));c.roundRect(tx,y+11,min(available,pdfmetrics.stringWidth(alias,'Fixie',size)+10),15,3,fill=1,stroke=0)
            label(c,alias,tx+5,y+15,size,color=INK)
        c.setStrokeColor(HexColor('#C6D0D3'));c.line(margin,31,width-margin,31)
        c.setFillColor(HexColor(GRAY));c.setFont('Fixie',8)
        c.drawCentredString(width/2,18,f'FIXIE F13 · Catálogo ilustrado v{data["version"]} · 11.12.2026 · {page}/4')
        c.showPage()
    c.save();return output


def optimize_pdf(path):
    """Exportación del documento a 300 ppp; los PNG originales no se modifican."""
    program=shutil.which('gs') or shutil.which('gswin64c')
    if not program:
        print('Ghostscript no está instalado: se conserva el PDF a resolución completa.')
        return
    with tempfile.TemporaryDirectory(prefix='fixie-pdf-') as temp:
        target=Path(temp)/'catalogo.pdf'
        command=[program,'-q','-dSAFER','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite',
            '-dCompatibilityLevel=1.6','-dDetectDuplicateImages=true','-dCompressFonts=true',
            '-dDownsampleColorImages=true','-dColorImageDownsampleType=/Bicubic',
            '-dColorImageResolution=300','-dDownsampleGrayImages=true',
            '-dGrayImageDownsampleType=/Bicubic','-dGrayImageResolution=300',
            '-dAutoFilterColorImages=false','-dColorImageFilter=/FlateEncode',
            '-dAutoFilterGrayImages=false','-dGrayImageFilter=/FlateEncode',
            '-sOutputFile='+str(target),str(path)]
        result=subprocess.run(command,capture_output=True,text=True)
        if result.returncode:
            raise RuntimeError('No se pudo exportar el PDF: '+result.stderr[-2000:])
        shutil.copyfile(target,path)


HTML=r'''<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fixie F13 · 40 poses</title><style>
@font-face{font-family:Space;src:url('../../TECNOFIX_R05/00_Guia_y_fuentes/SpaceGrotesk-400.ttf')}@font-face{font-family:Space;src:url('../../TECNOFIX_R05/00_Guia_y_fuentes/SpaceGrotesk-700.ttf');font-weight:700}
*{box-sizing:border-box}:root{--ink:#142c3a;--paper:#f7f4ed;--orange:#f08a25}body{margin:0;background:var(--paper);color:var(--ink);font-family:Space,system-ui,sans-serif}header{padding:25px 32px;border-bottom:1px solid #142c3a25;display:flex;align-items:center;justify-content:space-between;gap:20px}h1{font-size:30px;letter-spacing:-1px;margin:0}header p{margin:6px 0 0;font-size:14px;color:#5b6b73}nav{display:flex;gap:10px;flex-wrap:wrap}a{color:var(--ink)}button,.button,select,input{font:inherit;border:1px solid #142c3a33;border-radius:8px;padding:10px 13px;color:var(--ink);background:#fff}.button{text-decoration:none;display:inline-block}.primary{background:var(--orange);font-weight:700}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #f08a25;outline-offset:3px}main{max-width:1600px;margin:auto;padding:24px;display:grid;grid-template-columns:minmax(320px,1fr) minmax(350px,1.1fr);gap:25px}.preview{position:sticky;top:20px;align-self:start}.stage{height:min(65vh,750px);min-height:420px;border:1px solid #142c3a25;border-radius:18px;display:flex;align-items:center;justify-content:center;background:#fff;overflow:hidden}.stage.transparent{background-color:#f4f4f4;background-image:linear-gradient(45deg,#ddd 25%,transparent 25%),linear-gradient(-45deg,#ddd 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#ddd 75%),linear-gradient(-45deg,transparent 75%,#ddd 75%);background-size:20px 20px;background-position:0 0,0 10px,10px -10px,-10px 0}.stage img{width:100%;height:100%;object-fit:contain;padding:8px}.info{padding:17px 3px}.info h2{margin:0 0 8px;font-size:24px}.info p{margin:7px 0;line-height:1.55}.toolbar{display:flex;gap:9px;flex-wrap:wrap;margin:14px 0}.search{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-bottom:14px}.search input,.search select{min-width:0;width:100%}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:11px}.pose{padding:10px;background:#fff;text-align:left;border:1px solid #142c3a25;border-radius:12px;min-width:0}.pose img{display:block;width:100%;height:170px;object-fit:contain}.pose strong{display:block;margin-top:6px;font-size:13px;overflow-wrap:anywhere}.pose small{display:inline-block;background:#f7b26d;border-radius:14px;padding:2px 7px;margin-top:7px}.pose[aria-pressed=true]{border:2px solid var(--orange);padding:9px}.count{font-size:13px;color:#5b6b73;margin:8px 0 12px}.note{font-size:12px;color:#5b6b73;line-height:1.6}footer{padding:0 32px 25px;color:#5b6b73;font-size:12px}@media(max-width:1050px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:760px){header{flex-direction:column;align-items:flex-start;padding:20px}main{display:flex;flex-direction:column;padding:14px}.preview{position:static;width:100%}.stage{height:58vh;min-height:380px}.search{grid-template-columns:1fr}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.pose img{height:180px}}
</style></head><body><header><div><h1>FIXIE F13 · 40 poses</h1><p>Catálogo ilustrado de TECNOFIX · Cuerpo completo · PNG transparentes</p></div><nav><a class="button primary" href="02_Catalogo/FIXIE_F13_Catalogo_40_poses.pdf">Catálogo PDF</a><a class="button" href="README.md">Cómo usarlo</a></nav></header><main><section class="preview"><div class="stage transparent" id="stage"><img id="preview" alt=""></div><div class="info"><h2 id="title"></h2><p id="description"></p><p class="note" id="details"></p><div class="toolbar"><a id="download" class="button primary" download>Descargar PNG</a><select id="background" aria-label="Fondo de vista previa"><option value="transparent">Transparencia</option><option value="paper">Marfil</option><option value="white">Blanco</option><option value="navy">Azul</option></select></div><p class="note">El fondo de la vista previa no se agrega al PNG descargado. Cada archivo contiene una pose completa; las imágenes no incluyen un esqueleto articulado.</p></div></section><section><div class="search"><input id="search" type="search" placeholder="Buscar: saludo, cable, P28…" aria-label="Buscar una pose"><select id="category" aria-label="Categoría"><option value="all">Todas las categorías</option></select></div><p class="count" id="count"></p><div class="grid" id="grid"></div></section></main><footer>F13 · Paleta azul tinta, marfil y naranja · Catálogo ilustrado v1.2 · El rig SVG y la guía de animación por articulaciones se conservan en las carpetas 05 y 08 del proyecto.</footer>
<script id="catalog-data" type="application/json">__DATA__</script><script>
'use strict';const data=JSON.parse(document.getElementById('catalog-data').textContent),$=id=>document.getElementById(id);let selected='P01';const clean=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
for(const category of [...new Set(data.poses.map(p=>p.category))]){const option=document.createElement('option');option.value=category;option.textContent=category;$('category').append(option);}
function choose(id){const pose=data.poses.find(p=>p.id===id);if(!pose)throw Error('Pose desconocida: '+id);selected=id;$('preview').src=pose.src;$('preview').alt=pose.name+' · Fixie F13';$('title').textContent=pose.id+' · '+pose.name;$('description').textContent=pose.description;$('details').textContent=pose.width+' × '+pose.height+' px · PNG RGBA · '+pose.category;$('download').href=pose.src;$('download').download=pose.filename;for(const button of $('grid').querySelectorAll('button'))button.setAttribute('aria-pressed',String(button.dataset.pose===id));}
function list(){const query=clean($('search').value),category=$('category').value;const visible=data.poses.filter(p=>(category==='all'||p.category===category)&&clean(p.id+' '+p.name+' '+p.slug+' '+p.description).includes(query));$('grid').replaceChildren();for(const pose of visible){const button=document.createElement('button');button.className='pose';button.dataset.pose=pose.id;button.setAttribute('aria-pressed',String(selected===pose.id));const img=document.createElement('img');img.src=pose.src;img.alt='';img.loading='lazy';const badge=document.createElement('small');badge.textContent=pose.id;const name=document.createElement('strong');name.textContent=pose.name;button.append(img,badge,name);button.onclick=()=>choose(pose.id);$('grid').append(button);}$('count').textContent=visible.length+' de 40 poses';}
$('search').oninput=list;$('category').onchange=list;$('background').onchange=e=>{const stage=$('stage');stage.classList.toggle('transparent',e.target.value==='transparent');stage.style.backgroundColor={paper:'#F7F4ED',white:'#FFFFFF',navy:'#142C3A',transparent:'#f4f4f4'}[e.target.value];};window.FIXIE_CATALOG={data,setPose:choose,getPose:()=>data.poses.find(p=>p.id===selected)};list();choose('P01');
</script></body></html>'''


def main():
    data=manifest();(ROOT/'02_Catalogo').mkdir(parents=True,exist_ok=True)
    (ROOT/'03_Datos/catalogo.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    (ROOT/'VER_CATALOGO.html').write_text(HTML.replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/')),encoding='utf-8')
    path=make_pdf(data)
    optimize_pdf(path)
    print('Catálogo completo:',len(data['poses']),'poses;',path)


if __name__=='__main__':main()
