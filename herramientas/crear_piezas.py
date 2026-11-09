from pathlib import Path
import sys, re, subprocess, concurrent.futures, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import *
from build_assets import ENV
OUT = Path(__file__).resolve().parents[1] / 'TECNOFIX_R05'
JOBS = []

def inner(s):
    return re.sub('^.*?<title>.*?</title>', '', s, flags=re.S).removesuffix('</svg>')

def logo(code, x, y, w, theme='color'):
    raw = horizontal(code, theme)
    ww = float(re.search('viewBox="0 0 ([\\d.]+)', raw)[1])
    return f'<g transform="translate({x} {y}) scale({w / ww})">{inner(raw)}</g>'

def name(x, y, w, theme='color'):
    raw = wordmark(theme)
    ww = float(re.search('viewBox="0 0 ([\\d.]+)', raw)[1])
    return f'<g transform="translate({x} {y}) scale({w / ww})">{inner(raw)}</g>'

def save(folder, filename, body, w, h, mm=None, pngw=1080):
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / (filename + '.svg')
    p.write_text(svg(body, w, h, 'TECNOFIX · Servicio técnico · ' + filename, mm), encoding='utf-8')
    JOBS.append((p, pngw))
for code in MODELS:
    f = OUT / '06_Instagram'
    b = rr(0, 0, 1080, 1350, 0, PAPER) + name(48, 48, 640)
    for s_, y in [('Tu compu,', 410), ('de nuevo', 516), ('en marcha.', 622)]:
        b += text(s_, 72, y, 104, 700, INK, -2)[0]
    b += rr(75, 677, 130, 9, 4, ORANGE) + f'<g transform="translate(297 702) scale(4.85)">{robot(code)}</g>'
    b += text('PC · NOTEBOOKS · IMPRESORAS', 72, 1272, 31, 700, INK, 0.7)[0]
    save(f, f'TECNOFIX_{code}_post_01_en_marcha_1080x1350', b, 1080, 1350)
    b = rr(0, 0, 1080, 1350, 0, INK) + logo(code, 62, 64, 880, 'oscuro')
    for s_, y in [('¿Se recalienta', 450), ('tu notebook?', 550)]:
        b += text(s_, 72, y, 88, 700, PAPER, -1.7)[0]
    b += rr(72, 608, 130, 9, 4, ORANGE)
    for s_, y in [('Limpieza interna', 740), ('Revisión de refrigeración', 820), ('Mantenimiento preventivo', 900)]:
        b += rr(74, y - 20, 12, 12, 3, ORANGE) + text(s_, 110, y, 35, 500, PAPER)[0]
    b += f"""<g transform="translate(700 974) scale(2.55)">{robot(code, 'oscuro', True)}</g>"""
    b += text('Consultanos por tu equipo.', 72, 1258, 33, 500, PAPER)[0]
    save(f, f'TECNOFIX_{code}_post_02_mantenimiento_1080x1350', b, 1080, 1350)
    b = rr(0, 0, 1080, 1350, 0, PAPER) + logo(code, 62, 64, 880)
    for s_, y in [('Reparación', 460), ('de impresoras.', 564)]:
        b += text(s_, 72, y, 90, 700, INK, -1.6)[0]
    for s_, y in [('Diagnóstico y mantenimiento', 671), ('de equipos de impresión.', 720)]:
        b += text(s_, 72, y, 38, 400, INK)[0]
    b += f'<g transform="translate(310 784) scale(4.6)">{robot(code)}</g>'
    b += rr(72, 1270, 936, 8, 4, ORANGE)
    save(f, f'TECNOFIX_{code}_post_03_impresoras_1080x1350', b, 1080, 1350)
    b = rr(0, 0, 1080, 1920, 0, INK) + logo(code, 72, 230, 890, 'oscuro')
    for s_, y in [('Servicio técnico', 742), ('para tu equipo.', 846)]:
        b += text(s_, 72, y, 88, 700, PAPER, -1.6)[0]
    b += f"""<g transform="translate(280 990) scale(5.2)">{robot(code, 'oscuro')}</g>"""
    b += rr(72, 1660, 936, 100, 18, ORANGE) + text('Escribinos por mensaje.', 118, 1725, 48, 700, INK)[0]
    save(f, f'TECNOFIX_{code}_historia_1080x1920', b, 1080, 1920)
    f = OUT / '07_Eventos_y_merch'
    b = rr(0, 0, 2000, 1000, 0, INK) + logo(code, 108, 205, 1784, 'oscuro')
    b += path('M0 925L2000 875V920L0 970Z', ORANGE)
    save(f, f'TECNOFIX_{code}_bandera_horizontal_200x100cm', b, 2000, 1000, (2000, 1000), 2000)
    b = rr(0, 0, 800, 2400, 0, INK) + f"""<g transform="translate(100 245) scale(6)">{robot(code, 'oscuro')}</g>"""
    b += centered('TECNOFIX', 400, 1100, 121, 700, PAPER, -1.5) + centered('Servicio técnico', 400, 1192, 54, 500, PAPER)
    b += path('M0 2200L800 2080V2140L0 2260Z', ORANGE)
    save(f, f'TECNOFIX_{code}_bandera_vertical_base_80x240cm', b, 800, 2400, (800, 2400), 1000)
    for kind, raw, width in [('estampa_pecho_130mm', horizontal(code, 'oscuro'), 130), ('estampa_espalda_260mm', vertical(code, 'oscuro'), 260), ('estampa_gorra_60mm', symbol(code, 'oscuro', True), 60)]:
        ww, hh = map(float, re.search('viewBox="0 0 ([\\d.]+) ([\\d.]+)"', raw).groups())
        save(f, f'TECNOFIX_{code}_{kind}', inner(raw), ww, hh, (width, width * hh / ww), 1600)

def render(job):
    p, w = job
    r = subprocess.run(['inkscape', str(p), '--export-type=png', f"--export-filename={p.with_suffix('.png')}", f'--export-width={w}'], env=ENV, capture_output=True, text=True, timeout=45)
    if r.returncode:
        raise RuntimeError(r.stderr[-300:])
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(render, JOBS))
print(len(JOBS), 'aplicaciones vectoriales y vistas PNG preparadas.')
