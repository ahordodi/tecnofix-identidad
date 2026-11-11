"""Genera la campaña de Instagram de inicio (4 semanas) de TECNOFIX.

Uso:  python herramientas/crear_publicaciones.py
Salida: TECNOFIX_R05/09_Publicaciones/2026-11_Campana_inicio/ (SVG + PNG)

Los textos se convierten en trazos con Space Grotesk, igual que en 06_Instagram.
Para el PNG usa Inkscape si está instalado; si no, CairoSVG (pip install cairosvg).
"""
from pathlib import Path
import re, shutil, subprocess, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import *

DEST = OUT / '09_Publicaciones' / '2026-11_Campana_inicio'
W, M = 1080, 72            # ancho y margen lateral
TEXT_W = W - 2 * M


def inner(s):
    return re.sub('^.*?<title>.*?</title>', '', s, flags=re.S).removesuffix('</svg>')


def place(raw, x, y, w):
    ww = float(re.search('viewBox="0 0 ([\\d.]+)', raw)[1])
    return f'<g transform="translate({x} {y}) scale({w / ww})">{inner(raw)}</g>'


def T(s, x, y, size, weight, fill, tracking=0, maxw=TEXT_W):
    body, width = text(s, x, y, size, weight, fill, tracking)
    assert x + width <= x + maxw + 0.5, f'Texto demasiado ancho ({width:.0f}px): {s}'
    return body


def colors(dark):
    return (INK, PAPER) if dark else (PAPER, INK)


def kicker(label, x, y):
    _, w = text(label, 0, 0, 26, 700, INK, 2)
    return rr(x, y, w + 40, 50, 25, ORANGE) + T(label, x + 20, y + 35, 26, 700, INK, 2)


def bot(dark, x, y, scale, small=False):
    if y is None:  # apoyado sobre la línea del cierre
        y = H - 180 - 95 * scale
    return f'<g transform="translate({x} {y}) scale({scale})">{robot("R05", "oscuro" if dark else "color", small)}</g>'


def header(dark, label=None, page=None):
    bg, fg = colors(dark)
    b = rr(0, 0, W, H, 0, bg) + place(wordmark('oscuro' if dark else 'color'), 46, 52, 400)
    if page:
        b += T(page, W - M - text(page, 0, 0, 28, 500, fg)[1], 120, 28, 500, GRAY if not dark else PAPER)
    y = 250
    if label:
        b += kicker(label, M, y)
        y += 50
    return b, y


def title(lines, y, fg, size=88):
    b = ''
    for s in lines:
        y += round(size * 1.12)
        b += T(s, M, y, size, 700, fg, -1.6)
    y += 44
    return b + rr(M, y, 130, 9, 4, ORANGE), y + 9


def paragraph(lines, y, fg, size=40, gap=1.42, weight=400):
    b = ''
    for s in lines:
        y += round(size * gap)
        b += T(s, M, y, size, weight, fg)
    return b, y


def bullets(items, y, fg, size=42):
    b = ''
    for item in items:
        y += 34
        for k, s in enumerate(item if isinstance(item, list) else [item]):
            y += round(size * 1.35)
            if k == 0:
                b += rr(M + 2, y - 23, 14, 14, 4, ORANGE)
            b += T(s, M + 40, y, size, 500, fg, maxw=TEXT_W - 40)
    return b, y


def steps(items, y, fg, dark):
    b = ''
    for n, item in enumerate(items, 1):
        y += 50
        b += circle(M + 34, y + 30, 34, ORANGE) + T(str(n), M + 23, y + 44, 40, 700, INK)
        b += T(item, M + 96, y + 44, 40, 500, fg, maxw=TEXT_W - 96)
        y += 68
    return b, y


def cta(s, dark, y=None):
    bg, fg = colors(dark)
    y = y or H - 112
    return rr(M, y - 62, TEXT_W, 1.5, 0, GRAY) + T(s, M, y, 36, 700, fg)


def arrow(x, y, col):
    return line(f'M{x} {y}H{x + 70}M{x + 48} {y - 22}L{x + 70} {y}L{x + 48} {y + 22}', col, 7)


PIECES = []


def piece(name, h=1350):
    def deco(fn):
        PIECES.append((name, h, fn))
        return fn
    return deco


H = 1350

# ---------- Semana 1 ----------
@piece('S1-1_POST_presentacion')
def _():
    b, y = header(True, 'HOLA')
    t, y = title(['Somos', 'TECNOFIX.'], y, PAPER, 112)
    p, y = paragraph(['Servicio técnico para PC, notebooks,', 'impresoras y otros equipos', 'electrónicos.'], y + 20, PAPER)
    return b + t + p + bot(True, 610, None, 3.6) + cta('Contanos qué le pasa a tu equipo.', True)


@piece('S1-2_POST_servicios')
def _():
    b, y = header(False, 'SERVICIOS')
    t, y = title(['¿Qué podés', 'consultar?'], y, INK)
    l, y = bullets(['Reparación de PC', 'Reparación de notebooks', 'Reparación de impresoras',
                    ['Otros equipos electrónicos,', 'según marca, modelo y falla']], y + 10, INK)
    return b + t + l + bot(False, 760, None, 2.5, True) + cta('Escribinos por mensaje.', False)


# ---------- Semana 2: carrusel ----------
@piece('S2-1_CARRUSEL_recalienta_1')
def _():
    b, y = header(True, 'CONSEJO', '1/5')
    t, y = title(['¿Tu notebook', 'se recalienta?'], y, PAPER, 96)
    p, y = paragraph(['Tres cosas para observar', 'y cuándo pedir una revisión.'], y + 20, PAPER)
    return (b + t + p + bot(True, 590, 880, 3.8)
            + T('Deslizá', M, H - 112, 36, 700, PAPER) + arrow(M + 160, H - 124, ORANGE))


@piece('S2-1_CARRUSEL_recalienta_2')
def _():
    b, y = header(False, '01 · SEÑALES', '2/5')
    t, y = title(['Prestá atención', 'a estas señales.'], y, INK)
    l, y = bullets(['Temperatura elevada al tocarla', 'Ventilador muy ruidoso',
                    ['Rendimiento que cambia', 'mientras la usás']], y + 10, INK)
    return b + t + l + cta('Si notás alguna, seguí leyendo.', False)


@piece('S2-1_CARRUSEL_recalienta_3')
def _():
    b, y = header(False, '02 · CUIDADO EXTERNO', '3/5')
    t, y = title(['Dejala', 'respirar.'], y, INK)
    l, y = bullets(['Usala sobre una superficie firme', 'Dejá libres las ventilaciones',
                    ['Evitá apoyarla sobre la cama', 'o almohadones']], y + 10, INK)
    return b + t + l + cta('Guardá este consejo.', False)


@piece('S2-1_CARRUSEL_recalienta_4')
def _():
    b, y = header(False, '03 · REVISIÓN', '4/5')
    t, y = title(['Si sigue', 'pasando,', 'revisala.'], y, INK)
    p, y = paragraph(['La temperatura puede tener distintas', 'causas. Un diagnóstico ayuda a saber',
                      'qué está pasando antes de cambiar', 'piezas.'], y + 20, INK)
    return b + t + p + cta('Seguí deslizando.', False)


@piece('S2-1_CARRUSEL_recalienta_5')
def _():
    b, y = header(True, None, '5/5')
    t, y = title(['Contanos qué', 'equipo tenés.'], 270, PAPER, 96)
    p, y = paragraph(['Mandanos la marca, el modelo y lo que', 'notás al usarla.'], y + 20, PAPER)
    b += t + p + place(horizontal('R05', 'oscuro'), M - 14, 860, 620)
    return b + cta('Escribinos por mensaje.', True)


@piece('S2-2_POST_mantenimiento')
def _():
    b, y = header(False, 'MANTENIMIENTO')
    t, y = title(['El mantenimiento', 'también cuenta.'], y, INK)
    p, y = paragraph(['La temperatura, el ruido y los cambios', 'de funcionamiento pueden indicar que',
                      'tu equipo necesita atención.'], y + 20, INK)
    return b + t + p + bot(False, 640, None, 3.4) + cta('Preguntanos por tu PC o notebook.', False)


@piece('S2-3_POST_pc_lenta')
def _():
    b, y = header(True, 'DIAGNÓSTICO')
    t, y = title(['¿Tu PC está', 'más lenta?'], y, PAPER, 104)
    p, y = paragraph(['La lentitud puede tener distintas causas.', 'Antes de cambiar componentes o comprar',
                      'otro equipo, conviene identificar el', 'problema.'], y + 20, PAPER)
    return b + t + p + bot(True, 700, None, 2.7, True) + cta('Consultanos por una revisión.', True)


# ---------- Semana 3 ----------
@piece('S3-2_POST_no_enciende')
def _():
    b, y = header(True, 'FALLAS')
    t, y = title(['¿Tu equipo', 'no enciende?'], y, PAPER, 104)
    p, y = paragraph(['No todas las fallas de encendido tienen', 'la misma causa. Un diagnóstico ayuda a',
                      'saber qué pasa y qué opciones hay.'], y + 20, PAPER)
    return b + t + p + bot(True, 700, None, 2.7, True) + cta('Contanos qué ocurre al encenderlo.', True)


@piece('S3-3_POST_como_consultar')
def _():
    b, y = header(False, 'CÓMO CONSULTAR')
    t, y = title(['Contanos', 'qué le pasa.'], y, INK, 104)
    p, y = paragraph(['Para orientarte mejor, mandanos:'], y + 10, INK)
    s, y = steps(['Qué equipo tenés', 'Marca y modelo', 'Qué falla y desde cuándo'], y, INK, False)
    p2, _ = paragraph(['Si tenés una foto del problema, sumala.'], y + 10, GRAY, 32)
    return b + t + p + s + p2 + cta('Escribinos y vemos cómo seguir.', False)


# ---------- Semana 4 ----------
@piece('S4-1_POST_otros_equipos')
def _():
    b, y = header(False, 'ELECTRÓNICA')
    t, y = title(['¿Tenés otro', 'equipo para', 'revisar?'], y, INK, 100)
    p, y = paragraph(['Además de PC, notebooks e impresoras,', 'recibimos consultas por otros equipos',
                      'electrónicos.'], y + 20, INK)
    return b + t + p + bot(False, 700, None, 2.7, True) + cta('Mandanos marca, modelo y falla.', False)


@piece('S4-2_POST_cuidado_externo')
def _():
    b, y = header(True, 'CONSEJO')
    t, y = title(['Cuidá tu', 'equipo por fuera.'], y, PAPER)
    l, y = bullets(['Mantené limpias las rejillas', ['Dejá espacio libre alrededor', 'de la PC'],
                    ['Tapá la impresora cuando', 'no la usás']], y + 10, PAPER)
    return b + t + l + bot(True, 760, None, 2.5, True) + cta('Compartilo con quien le sirva.', True)


@piece('S4-3_POST_antes_de_consultar')
def _():
    b, y = header(False, 'CONSEJO')
    t, y = title(['Antes de llevar', 'tu equipo.'], y, INK)
    s, y = steps(['Guardá una copia de tus archivos', 'Anotá qué falla y desde cuándo',
                  'Tené a mano marca y modelo'], y + 10, INK, False)
    return b + t + s + bot(False, 760, None, 2.5, True) + cta('Guardá esta lista.', False)


# ---------- Historias (1080 x 1920) ----------
def story_base(dark, label):
    bg, fg = colors(dark)
    b = rr(0, 0, W, 1920, 0, bg) + place(wordmark('oscuro' if dark else 'color'), 46, 190, 400)
    return b + kicker(label, M, 420), 470


@piece('HISTORIA_encuesta_equipo', 1920)
def _():
    b, y = story_base(True, 'ENCUESTA')
    t, y = title(['¿Qué usás', 'más: PC o', 'notebook?'], y, PAPER, 110)
    p, y = paragraph(['Votá en la encuesta.'], y + 20, PAPER, 42)
    return b + t + p + bot(True, 700, 1400, 2.6, True)  # dejar 1100–1350 libre para la encuesta


@piece('HISTORIA_preguntas_fallas', 1920)
def _():
    b, y = story_base(False, 'PREGUNTAS')
    t, y = title(['¿Qué falla', 'te está dando', 'tu equipo?'], y, INK, 110)
    p, y = paragraph(['Dejá tu consulta en la caja', 'de preguntas.'], y + 20, INK, 42)
    return b + t + p + bot(False, 700, 1400, 2.6, True)


@piece('HISTORIA_consejo_notebook', 1920)
def _():
    b, y = story_base(True, 'CONSEJO')
    t, y = title(['Elegí una', 'superficie firme', 'para tu notebook.'], y, PAPER, 96)
    p, y = paragraph(['Y dejá libres las ventilaciones.'], y + 20, PAPER, 42)
    return b + t + p + bot(True, 600, 1140, 3.6) + rr(M, 1500, TEXT_W, 100, 18, ORANGE) + T(
        'Guardá este consejo.', M + 46, 1565, 46, 700, INK)


def render(svg_path, png_path):
    if shutil.which('inkscape'):
        subprocess.run(['inkscape', str(svg_path), '--export-type=png',
                        f'--export-filename={png_path}', '--export-width=1080'], check=True, capture_output=True)
    else:
        import cairosvg
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_path), output_width=1080)


if __name__ == '__main__':
    DEST.mkdir(parents=True, exist_ok=True)
    for name, h, fn in PIECES:
        H = h
        globals()['H'] = h
        body = fn()
        stem = f'TECNOFIX_2026-11_{name}_{W}x{h}'
        p = DEST / f'{stem}.svg'
        p.write_text(svg(body, W, h, f'TECNOFIX · Servicio técnico · {name}'), encoding='utf-8')
        render(p, p.with_suffix('.png'))
    print(len(PIECES), 'publicaciones creadas en', DEST.relative_to(OUT.parent))
