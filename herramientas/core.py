from pathlib import Path
from html import escape
import math, re, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
BASE = Path(__file__).resolve().parents[1]
OUT = BASE / 'TECNOFIX_R05'
FONT = OUT / '00_Guia_y_fuentes' / 'SpaceGrotesk-Variable.ttf'
INK = '#142C3A'
ORANGE = '#F08A25'
PAPER = '#F7F4ED'
GRAY = '#5B6B73'
MODELS = {'R05': 'Retro industrial'}
THEMES = {'color': dict(ink=INK, shell=PAPER, accent=ORANGE, mono=False), 'oscuro': dict(ink=PAPER, shell=INK, accent=ORANGE, mono=False), 'negro': dict(ink='#000000', shell=None, accent='#000000', mono=True), 'blanco': dict(ink='#FFFFFF', shell=None, accent='#FFFFFF', mono=True)}
FCACHE = {}

def clean(s):
    return re.sub('-?\\d*\\.\\d+', lambda m: f'{float(m[0]):.3f}'.rstrip('0').rstrip('.'), s)

def font(weight):
    if weight not in FCACHE:
        FCACHE[weight] = instantiateVariableFont(TTFont(FONT), {'wght': weight}, inplace=False, updateFontNames=True, static=True)
    return FCACHE[weight]

def text(s, x, y, size, weight=500, fill=INK, tracking=0):
    f = font(weight)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    k = size / f['head'].unitsPerEm
    parts = []
    cursor = x
    for ch in s:
        g = gs[cmap[ord(ch)]]
        p = SVGPathPen(gs)
        g.draw(TransformPen(p, (k, 0, 0, -k, cursor, y)))
        if p.getCommands():
            parts.append(f'<path fill="{fill}" d="{clean(p.getCommands())}"/>')
        cursor += g.width * k + tracking
    return (''.join(parts), cursor - x - tracking)

def centered(s, cx, y, size, weight=500, fill=INK, tracking=0):
    _, w = text(s, 0, 0, size, weight, fill, tracking)
    return text(s, cx - w / 2, y, size, weight, fill, tracking)[0]

def svg(body, w=100, h=100, title='TECNOFIX · Servicio técnico', physical=None):
    dims = f'width="{w}" height="{h}"' if physical is None else f'width="{physical[0]}mm" height="{physical[1]}mm"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {dims} viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{body}</svg>'

def path(d, fill=INK, stroke=None, sw=0, **kwargs):
    attrs = f'''fill="{fill or 'none'}"'''
    if stroke:
        attrs += f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    attrs += ''.join((f''' {k.replace('_', '-')}="{v}"''' for k, v in kwargs.items()))
    return f'<path d="{d}" {attrs}/>'

def rr_d(x, y, w, h, r):
    return f'M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z'

def rr(x, y, w, h, r, fill=INK, stroke=None, sw=0):
    return path(rr_d(x, y, w, h, r), fill, stroke, sw)

def circle(cx, cy, r, fill=INK, stroke=None, sw=0):
    return path(f'M{cx - r} {cy}A{r} {r} 0 1 0 {cx + r} {cy}A{r} {r} 0 1 0 {cx - r} {cy}Z', fill, stroke, sw)

def ellipse(cx, cy, rx, ry, fill=INK, stroke=None, sw=0):
    return path(f'M{cx - rx} {cy}A{rx} {ry} 0 1 0 {cx + rx} {cy}A{rx} {ry} 0 1 0 {cx - rx} {cy}Z', fill, stroke, sw)

def line(d, col=INK, sw=2):
    return path(d, None, col, sw)
from robots_refinados import retro_refinado

def robot(model, theme='color', small=False):
    if model != 'R05':
        raise ValueError('La identidad definitiva es R05.')
    return retro_refinado(globals(), theme, small)

def symbol(model, theme='color', small=False):
    return svg(robot(model, theme, small), title=f'TECNOFIX {model} · Símbolo' + (' reducido' if small else ''))

def horizontal(model, theme='color', sponsor=False):
    i = THEMES[theme]['ink']
    body = f'<g transform="translate(15 18) scale(2.64)">{robot(model, theme)}</g>'
    name, nw = text('TECNOFIX', 315, 163, 158, 700, i, -1.8)
    body += '<g id="nombre">' + name + '</g>'
    body += '<g id="descriptor">' + text('Servicio técnico', 319, 229, 47, 500, i, 0.2)[0] + '</g>'
    width = round(315 + nw + 40, 2)
    return svg(body, width, 300, f'TECNOFIX {model} · Logo horizontal')

def vertical(model, theme='color'):
    i = THEMES[theme]['ink']
    w = 800
    body = f'<g transform="translate(190 35) scale(4.2)">{robot(model, theme)}</g>'
    body += centered('TECNOFIX', 400, 570, 122, 700, i, -1.1)
    body += centered('Servicio técnico', 400, 634, 43, 500, i, 0.4)
    return svg(body, w, 700, f'TECNOFIX {model} · Logo vertical')

def wordmark(theme='color'):
    i = THEMES[theme]['ink']
    name, nw = text('TECNOFIX', 30, 154, 170, 700, i, -2)
    body = name + text('Servicio técnico', 34, 226, 50, 500, i, 0.3)[0]
    return svg(body, round(nw + 60, 2), 270, 'TECNOFIX · Nombre y descriptor')

def avatar(model, dark=False):
    theme = 'oscuro' if dark else 'color'
    bg = INK if dark else PAPER
    body = rr(0, 0, 1000, 1000, 0, bg)
    body += f'<g transform="translate(140 125) scale(7.2)">{robot(model, theme, True)}</g>'
    return svg(body, 1000, 1000, f'TECNOFIX {model} · Perfil ' + ('oscuro' if dark else 'claro'))

def photo_plate(model, dark=False):
    theme = 'oscuro' if dark else 'color'
    bg = INK if dark else PAPER
    h = horizontal(model, theme)
    m = re.search('viewBox="0 0 ([\\d.]+) ([\\d.]+)"', h)
    w, hh = map(float, m.groups())
    raw = re.sub('^.*?<title>.*?</title>', '', h, flags=re.S).removesuffix('</svg>')
    body = rr(6, 6, w + 48, hh + 36, 24, bg) + f'<g transform="translate(24 18)">{raw}</g>'
    return svg(body, w + 60, hh + 48, f'TECNOFIX {model} · Placa para fotos ' + ('oscura' if dark else 'clara'))

def pattern():
    p = []
    for y in [25, 125, 225, 325]:
        for x in [30, 180, 330]:
            p.append(rr(x, y, 86, 33, 13, INK))
            p.append(rr(x + 24, y + 8, 7, 17, 3.5, PAPER))
            p.append(rr(x + 55, y + 8, 7, 17, 3.5, PAPER))
            p.append(path(f'M{x + 57} {y - 19}H{x + 73}Q{x + 78} {y - 19} {x + 78} {y - 14}V{y - 6}H{x + 50}Z', ORANGE))
    return svg(''.join(p), 480, 400, 'TECNOFIX · Patrón de visores')
