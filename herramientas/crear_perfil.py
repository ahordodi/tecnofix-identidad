from pathlib import Path
import sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import *
from build_assets import ENV
p = []
i = INK
s = PAPER
a = ORANGE
sw = 1.8
p.append(path('M52 16L57.7 7.9Q58.8 6 61 6H71.8Q74.8 6 75.7 8.9L79 20.7Z', a, i, sw))
left = path('M10.6 36C6.4 36 4.7 40 4.7 45.2C4.7 50.4 6.4 54.4 10.6 54.4Z', s, i, sw)
left += path('M12.2 33H17.3V57.5H12.2Q9.4 57.5 9.4 54.6V35.9Q9.4 33 12.2 33Z', s, i, sw) + line('M10.7 53.6H16.9', i, 0.75)
p += [left, '<g transform="translate(100 0) scale(-1 1)">' + left + '</g>', rr(35.5, 66, 29, 6.2, 3.1, s, i, sw), rr(35.5, 71.4, 29, 6.2, 3.1, s, i, sw)]
p.append(path('M41 15.1H60C74 15.1 84 22.2 84 34.4V54.3C84 63.1 77.1 67 65.5 67H34.5C22.9 67 16 63.1 16 54.3V34.4C16 22.2 26 15.1 41 15.1Z', s, i, sw))
p.append(line('M25 32.5V30.5C25 23.2 29 18.1 36.6 15.6 M75 32.5V30.5C75 23.2 71 18.1 63.4 15.6', i, 0.7))
p.append(line('M26.8 54C22.2 53.2 20.1 50.3 20.1 45V41.3C20.1 35.5 23.3 32.7 29.1 32.2C41.2 31.2 58.8 31.2 70.9 32.2C76.7 32.7 79.9 35.5 79.9 41.3V45C79.9 50.3 77.8 53.2 73.2 54', i, 0.7))
p.append(path('M29.4 36.2H70.6C75.7 36.2 77.8 39.1 77.8 43.1V46.4C77.8 51.2 75.7 53.2 70.6 53.2H29.4C24.3 53.2 22.2 51.2 22.2 46.4V43.1C22.2 39.1 24.3 36.2 29.4 36.2Z', i))
p.append('<g id="ojos-sensores">' + rr(36.5, 38.3, 5, 12.8, 2.5, s) + rr(58.5, 38.3, 5, 12.8, 2.5, s) + '</g>')
for x, y in [(31.7, 26.5), (68.3, 26.5), (31.7, 58.3), (68.3, 58.3)]:
    p.append(circle(x, y, 1.4, s, i, 1.0))
portrait = '<g id="R05-retrato-perfil">' + ''.join(p) + '</g>'
f = OUT / '02_Perfiles'
f.mkdir(exist_ok=True)
J = []
for theme, bg in [('azul', INK), ('claro', PAPER), ('transparente', None)]:
    body = (rr(0, 0, 1080, 1080, 0, bg) if bg else '') + f'<g transform="translate(75 150) scale(9.3)">{portrait}</g>'
    name = 'TECNOFIX_R05_avatar_instagram_' + theme
    p = f / (name + '.svg')
    p.write_text(svg(body, 1080, 1080, 'TECNOFIX R05 · Retrato para perfil de Instagram'), encoding='utf-8')
    J.append((p, f / (name + '.png'), 1080))
    if theme != 'transparente':
        for size in [320, 180]:
            J.append((p, f / (name + f'_{size}px.png'), size))
(f / 'LEEME_PERFIL.txt').write_text('PERFIL DE INSTAGRAM\nUsá TECNOFIX_R05_avatar_instagram_azul.png (1080 x 1080).\nEs un encuadre de cabeza y cuello del robot R05, con mayor presencia del visor y la aleta.\nNo lleva texto pequeño: el nombre de la marca aparece en el perfil.\nLa versión clara es una alternativa para otras interfaces.\nLos archivos avatar_claro y avatar_oscuro conservan el busto completo como variante secundaria.\n', encoding='utf-8')
for src, dst, w in J:
    r = subprocess.run(['inkscape', str(src), '--export-type=png', f'--export-filename={dst}', f'--export-width={w}'], env=ENV, capture_output=True, text=True, timeout=40)
    assert r.returncode == 0, r.stderr[-300:]
body = rr(0, 0, 1600, 950, 0, PAPER) + text('TECNOFIX / Perfil de Instagram', 60, 98, 52, 700, INK, -0.8)[0]
body += text('R05 definitivo · Retrato adaptado para reconocerlo en pequeño', 62, 150, 24, 500, GRAY)[0]
for x, bg, label in [(62, INK, 'Perfil principal / azul'), (842, PAPER, 'Alternativa / clara')]:
    body += rr(x, 210, 696, 666, 20, '#FFFFFF') + circle(x + 348, 500, 225, bg)
    body += f'<g transform="translate({x + 123} 275) scale({450 / 1080})"><g transform="translate(75 150) scale(9.3)">{portrait}</g></g>'
    body += text(label, x + 38, 818, 25, 700, INK)[0]
p = OUT / 'Vista_perfil_Instagram.svg'
p.write_text(svg(body, 1600, 950, 'TECNOFIX · R05 definitivo · Perfil Instagram'), encoding='utf-8')
r = subprocess.run(['inkscape', str(p), '--export-type=png', f"--export-filename={p.with_suffix('.png')}", '--export-width=1600'], env=ENV, capture_output=True, text=True)
assert r.returncode == 0
print('R05 final preparado. Avatar de Instagram redibujado para primer plano.')
