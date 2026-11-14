"""Anima a Fixie F13 por código a partir de su rig 2D y exporta una secuencia PNG con transparencia.

Usa el rig del paquete FIXIE_F13 (rama main): `FIXIE_F13/herramientas/fixie_f13.py`.
El personaje no se redibuja ni se deforma: sólo se mueven sus articulaciones, ojos y manos,
según el manual (sección 11: preparación, gesto y asentamiento; parpadeo en los cambios de expresión).

Uso como módulo:
    from fixie_anim import render, accion
    render(linea, duracion, fps, carpeta, escala=0.5, lienzo=(640, 780), origen=(0, 13), recorte_y=None)
    linea = [(t_inicio, 'nombre_de_accion'), ...]   # ver ACCIONES

Requiere cairosvg y Pillow. Variable FIXIE_RIG: carpeta `FIXIE_F13/herramientas` (por defecto la del repo).
"""
import io, math, os, sys
from pathlib import Path
RIG = Path(os.environ.get('FIXIE_RIG', Path(__file__).resolve().parents[1] / 'FIXIE_F13' / 'herramientas'))
sys.path.insert(0, str(RIG))
from fixie_f13 import build, DEFAULT, POSES  # noqa: E402
import cairosvg  # noqa: E402
from PIL import Image  # noqa: E402


def _p(code):
    s = POSES[code]; return dict(params=s['params'], expression=s['expression'], hands=s['hands'])


# Gestos. Las versiones «_izq» usan el brazo R (que se ve a la izquierda) para señalar o presentar hacia la izquierda
# sin espejar el personaje (manual, sección 05).
ACCIONES = {
    'neutral': dict(params={}, expression='E01', hands=dict(R='relaxed', L='relaxed')),
    'atento': dict(params={'head': 3, 'gaze_x': 1.0}, expression='E02', hands=dict(R='relaxed', L='relaxed')),
    'atento_izq': dict(params={'head': -4, 'gaze_x': -1.4, 'body': -.5}, expression='E02', hands=dict(R='relaxed', L='relaxed')),
    'explica': _p('P03'),
    'explica_izq': dict(params={'shoulder_R': 13, 'elbow_R': 95, 'wrist_R': -5, 'head': -3, 'gaze_x': -1}, expression='E02', hands=dict(R='open', L='relaxed')),
    'senala': _p('P04'),
    'senala_izq': dict(params={'shoulder_R': 30, 'elbow_R': 105, 'wrist_R': -3, 'head': -5, 'gaze_x': -1.6}, expression='E02', hands=dict(R='point', L='relaxed')),
    'piensa': _p('P05'),
    'celebra': _p('P06'),
    'preocupado': _p('P07'),
    'reposo': _p('P08'),
    'sorprendido': dict(params={'head': -4, 'body': -1.5, 'shoulder_R': 34, 'elbow_R': -22, 'shoulder_L': -34, 'elbow_L': -22}, expression='E04', hands=dict(R='open', L='open')),
    'concentrado': dict(params={'head': 6, 'gaze_y': .7, 'shoulder_R': 10, 'elbow_R': -40, 'shoulder_L': -10, 'elbow_L': -40}, expression='E06', hands=dict(R='relaxed', L='relaxed')),
    'orgulloso': dict(params={'head': -3, 'body': .8}, expression='E09', hands=dict(R='relaxed', L='relaxed')),
    'cansado': dict(params={'head': 7, 'shoulder_R': 22, 'shoulder_L': -22, 'elbow_R': -10, 'elbow_L': -10}, expression='E10', hands=dict(R='relaxed', L='relaxed')),
    'saludo': _p('P02'),
    'guino': dict(params={'head': -4}, expression='E11', hands=dict(R='relaxed', L='relaxed')),
}
# movimientos que se repiten mientras dura el gesto: (control, amplitud, frecuencia en Hz)
OSCILA = {'saludo': [('wrist_L', 15, 2.4)], 'celebra': [('head', 2, 1.6)], 'niega': [('head', 7, 2.2)],
          'asiente': [('head', 3, 2.0)]}
ACCIONES['niega'] = dict(params={'head': 0}, expression='E07', hands=dict(R='relaxed', L='relaxed'))
ACCIONES['asiente'] = dict(params={'head': 4}, expression='E02', hands=dict(R='relaxed', L='relaxed'))
TRANS = .32          # segundos de transición entre gestos (preparación + gesto)


def _suave(v):
    v = max(0., min(1., v)); return v * v * (3 - 2 * v)


def _alcance(v):
    """Llega con un leve sobrepaso y se asienta (algo de peso)."""
    v = max(0., min(1., v)); return 1 + 2.4 * (v - 1) ** 3 + 1.4 * (v - 1) ** 2 if v < 1 else 1.


def estado(linea, t, parpadeos=None, extra=None):
    """Estado del rig en el instante t. linea: [(t0, accion, {opcional: params extra}), ...] ordenada."""
    prev = ACCIONES['neutral']; cur = prev; t0 = -99; nombre = 'neutral'; ex = {}
    for item in linea:
        ti, acc = item[0], item[1]
        if ti <= t:
            prev = cur; cur = ACCIONES[acc]; t0 = ti; nombre = acc; ex = item[2] if len(item) > 2 else {}
    k = _alcance((t - t0) / TRANS) if t0 > -99 else 1
    a = {**DEFAULT, **prev['params']}; b = {**DEFAULT, **cur['params'], **ex}
    p = {c: a[c] + (b[c] - a[c]) * (k if c not in ('gaze_x', 'gaze_y') else _suave((t - t0) / TRANS)) for c in DEFAULT}
    for c, amp, hz in OSCILA.get(nombre, []):
        ent = _suave((t - t0 - TRANS) / .25)
        p[c] += amp * math.sin(2 * math.pi * hz * (t - t0 - TRANS)) * ent
    # respiración mecánica muy leve (manual: sin escalar el pecho)
    p['body'] += .5 * math.sin(t * 2 * math.pi / 3.6); p['head'] += .6 * math.sin(t * 2 * math.pi / 4.4 + 1)
    exp = cur['expression'] if (t - t0) >= TRANS * .5 else prev['expression']
    hands = cur['hands'] if (t - t0) >= TRANS * .45 else prev['hands']
    # parpadeo: en cada cambio de expresión y cada ~3,4 s
    b_ = 0.
    marcas = [it[0] + TRANS * .5 for it in linea if ACCIONES[it[1]]['expression'] != 'E03'] + list(parpadeos or [])
    marcas += [x * 3.4 + 1.3 for x in range(int(t / 3.4) + 2)]
    for m in marcas:
        d = (t - (m - .09)) / .18
        if 0 <= d <= 1: b_ = max(b_, math.sin(math.pi * d) ** 2)
    if exp in ('E03', 'E10', 'E11', 'E12'): b_ = 0.
    p['blink'] = b_
    if extra: p.update(extra(t))
    return dict(params=p, expression=exp, hands=hands)


def _clave(s):
    return (s['expression'], tuple(sorted(s['hands'].items())), tuple(round(s['params'][c], 1) for c in sorted(DEFAULT)))


def render(linea, duracion, fps, carpeta, escala=.5, lienzo=(640, 780), origen=(0, 13), recorte_y=None, extra=None, desde=0.):
    """Escribe 0000.png… en carpeta. recorte_y: altura del lienzo por debajo de la cual se borra (para «esconder» las piernas)."""
    carpeta = Path(carpeta); carpeta.mkdir(parents=True, exist_ok=True)
    W, H = 1280, 1600; w, h = round(W * escala), round(H * escala)
    cache = {}; n = round(duracion * fps)
    for i in range(n):
        s = estado(linea, desde + i / fps, extra=extra)
        k = _clave(s)
        if k not in cache:
            png = cairosvg.svg2png(bytestring=build(s['expression'], s['params'], s['hands']).encode(), output_width=w, output_height=h)
            cache[k] = Image.open(io.BytesIO(png)).convert('RGBA')
            if len(cache) > 400: cache.pop(next(iter(cache)))
        im = Image.new('RGBA', lienzo, (0, 0, 0, 0)); im.alpha_composite(cache[k], (int(origen[0]), int(origen[1])))
        if recorte_y is not None:
            im.paste((0, 0, 0, 0), (0, int(recorte_y), lienzo[0], lienzo[1]))
        im.save(carpeta / f'{i:04d}.png', optimize=False, compress_level=1)
    return n
