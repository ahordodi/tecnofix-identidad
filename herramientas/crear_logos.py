from pathlib import Path
import sys, subprocess, concurrent.futures, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import *
from build_assets import ENV, templates
RAW = Path(__file__).resolve().parents[1] / 'build' / 'svg-fuentes'
RAW.mkdir(parents=True, exist_ok=True)
J = []

def add(folder, kind, theme, raw, width):
    dst = OUT / folder
    dst.mkdir(exist_ok=True)
    name = f'TECNOFIX_R05_{kind}_{theme}'
    src = RAW / (name + '.svg')
    src.write_text(raw, encoding='utf-8')
    J.append((src, dst / (name + '.svg'), dst / (name + '.png'), width))
for th in THEMES:
    for kind, fn in [('horizontal', horizontal), ('vertical', vertical), ('simbolo', symbol)]:
        add('01_Logos', kind, th, fn('R05', th), 2400 if kind == 'horizontal' else 1600)
    add('01_Logos', 'nombre', th, wordmark(th), 2000)
    add('01_Logos', 'simbolo_reducido', th, symbol('R05', th, True), 1000)
    add('03_Firmas_para_fotos', 'firma', th, horizontal('R05', th), 2400)
for dark in [False, True]:
    th = 'oscuro' if dark else 'claro'
    add('02_Perfiles', 'avatar', th, avatar('R05', dark), 1080)
    add('03_Firmas_para_fotos', 'placa', th, photo_plate('R05', dark), 2400)
add('04_Recursos', 'patron', 'color', pattern(), 1200)
templates('R05')

def export(item):
    src, svgfile, png, w = item
    r = subprocess.run(['inkscape', str(src), '--export-plain-svg', f'--export-filename={svgfile}', '--actions=select-all:all;object-stroke-to-path;export-do'], env=ENV, capture_output=True, text=True, timeout=50)
    assert r.returncode == 0, r.stderr[-300:]
    r = subprocess.run(['inkscape', str(svgfile), '--export-type=png', f'--export-filename={png}', f'--export-width={w}'], env=ENV, capture_output=True, text=True, timeout=50)
    assert r.returncode == 0, r.stderr[-300:]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(export, J))

def png_template(p):
    r = subprocess.run(['inkscape', str(p), '--export-type=png', f"--export-filename={p.with_suffix('.png')}", '--export-width=1600'], env=ENV, capture_output=True, text=True, timeout=50)
    assert r.returncode == 0
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(png_template, (OUT / '05_Plantillas').glob('*.svg')))
p = OUT / '01_Logos' / 'TECNOFIX_R05_horizontal_color.svg'
r = subprocess.run(['inkscape', str(p), '--export-type=pdf', f"--export-filename={p.with_suffix('.pdf')}"], env=ENV, capture_output=True, text=True)
assert r.returncode == 0
print(len(J), 'logos, firmas y recursos actualizados con ojos; papelería y PDF vectorial listos.')
