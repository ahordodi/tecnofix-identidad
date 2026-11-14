"""Fixie F13: fuente vectorial y controles de animación 2D, sin dependencias.

Coordenadas locales en un escenario de 1280 × 1600. L/R son del personaje.
Los dibujos son geometría SVG nativa, nunca imágenes incrustadas.
"""
from pathlib import Path
from html import escape
import argparse
import copy
import json
import math
import xml.etree.ElementTree as ET
from movimiento import CONTROLS, normalize_clip, sample_normalized

BASE = Path(__file__).resolve().parents[1]
INK, PAPER, ORANGE, GRAY = '#142C3A', '#F7F4ED', '#F08A25', '#5B6B73'
NS = 'http://www.w3.org/2000/svg'
INKSCAPE = 'http://www.inkscape.org/namespaces/inkscape'


def f(n):
    return f'{n:.4f}'.rstrip('0').rstrip('.') if isinstance(n, float) else str(n)


def path(d, fill=PAPER, stroke=INK, sw=9, **attrs):
    extra = ' '.join(f'{k.replace("_", "-")}="{escape(str(v), quote=True)}"' for k, v in attrs.items())
    return f'<path d="{d}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def rr(x, y, w, h, r, fill=PAPER, stroke=INK, sw=8):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(r)}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}"/>'


def circle(x, y, r, fill=PAPER, stroke=INK, sw=7):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}"/>'


def screw(x, y, r=7):
    return circle(x, y, r, PAPER, INK, 5)


def layer(name, body, transform='', label=None, **data):
    attrs = ''.join(f' data-{k.replace("_", "-")}="{escape(str(v), quote=True)}"' for k, v in data.items())
    return f'<g id="{name}" inkscape:groupmode="layer" inkscape:label="{escape(label or name)}" transform="{transform}"{attrs}>{body}</g>'


def svg(body, w=1280, h=1600, title='Fixie F13 · TECNOFIX', bg=None, defs=True):
    definitions = '<defs><clipPath id="visor_clip"><path d="M29.4 33.8H70.6Q77 33.8 77 40.8V46.5Q77 53.1 70.6 53.1H29.4Q22.3 53.1 22.3 46.5V40.8Q22.3 33.8 29.4 33.8Z"/></clipPath></defs>' if defs else ''
    background = rr(0, 0, w, h, 0, bg, None, 0) if bg else ''
    return f'<svg xmlns="{NS}" xmlns:inkscape="{INKSCAPE}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{definitions}{background}{body}</svg>'


def eye(cx, cy=44.7, w=5, h=12.8, rot=0, kind='capsule'):
    return dict(cx=cx, cy=cy, w=w, h=h, rot=rot, kind=kind)


EXPRESSIONS = {
    'E01': dict(name='Neutral', eyes=[eye(39), eye(61)], note='Dos cápsulas verticales. Estado base y cierre de cada acción.'),
    'E02': dict(name='Atento', eyes=[eye(40, 44.7, 5.3, 13.2), eye(62, 44.7, 5.3, 13.2)], note='Mirada dirigida, cabeza adelantada apenas. Escucha y presentación.'),
    'E03': dict(name='Contento', eyes=[eye(39, 45, 8, 5.5, kind='arc'), eye(61, 45, 8, 5.5, kind='arc')], note='Arcos ascendentes del propio ojo. Hombros sueltos y manos abiertas.'),
    'E04': dict(name='Sorprendido', eyes=[eye(39, 44.7, 7, 14), eye(61, 44.7, 7, 14)], note='Sensores más anchos. Un único retroceso pequeño; después recupera.'),
    'E05': dict(name='Pensando', eyes=[eye(39, 43.8, 5, 13, -8), eye(61, 45.2, 5, 9.5, 8)], note='Asimetría leve y cabeza inclinada. Sin cejas adicionales.'),
    'E06': dict(name='Concentrado', eyes=[eye(39, 45, 5.5, 8), eye(61, 45, 5.5, 8)], note='Cápsulas cortas, cuerpo estable y mirada al trabajo.'),
    'E07': dict(name='Preocupado', eyes=[eye(39, 44.7, 5, 11.5, -12), eye(61, 44.7, 5, 11.5, 12)], note='Ojos inclinados hacia el centro; hombros ligeramente elevados.'),
    'E08': dict(name='Tranquilo', eyes=[eye(39, 45.2, 5, 10.2), eye(61, 45.2, 5, 10.2)], note='Movimiento lento, manos bajas y cabeza nivelada.'),
    'E09': dict(name='Orgulloso', eyes=[eye(39, 44.7, 5.5, 13.5, -4), eye(61, 44.7, 5.5, 13.5, 4)], note='Pecho elevado apenas y un asentimiento; celebra una reparación.'),
    'E10': dict(name='Cansado', eyes=[eye(39, 47, 7, 3.5, 6), eye(61, 47, 7, 3.5, -6)], note='Sólo para humor breve, no como estado habitual de atención.'),
    'E11': dict(name='Guiño', eyes=[eye(39, 44.7), eye(61, 46, 8, 2.2)], note='Guiño corto con el ojo izquierdo del personaje. Uso puntual.'),
    'E12': dict(name='Reposo', eyes=[eye(39, 47, 7, 1.8), eye(61, 47, 7, 1.8)], note='Dos trazos de reposo; se conservan ambos sensores.'),
}


def eye_path(e):
    x, y, w, h = e['cx'], e['cy'], e['w'], e['h']
    if e.get('kind') == 'arc':
        return path(f'M{f(x-w/2)} {f(y+h/2)} Q{f(x)} {f(y-h)} {f(x+w/2)} {f(y+h/2)}', None, PAPER, 3.4)
    return rr(x-w/2, y-h/2, w, h, min(w/2, h/2), PAPER, None, 0)


def eyes(expression='E01', gaze=(0, 0), blink=0):
    content = ''
    for side, e in zip(['R', 'L'], EXPRESSIONS[expression]['eyes']):
        content += layer('eye_' + side, eye_path(e), f'rotate({e["rot"]} {e["cx"]} {e["cy"]})')
    scale = max(.025, 1 - blink)
    return f'<g clip-path="url(#visor_clip)"><g id="eyes_gaze" transform="translate({f(gaze[0])} {f(gaze[1])})"><g id="eyes_blink" transform="translate(0 44.7) scale(1 {f(scale)}) translate(0 -44.7)">{content}</g></g></g>'


def head_art(expression='E01', gaze=(0, 0), blink=0):
    # Contorno F13: más alto que la cabeza del busto R05. Se conserva su silueta.
    out = layer('head_fin', path('M50.4 13L56 3.1Q57.9 .5 61 .5H69Q73.4 .5 75.5 5L81.6 23.5Q68 14 50.4 13Z',ORANGE,INK,1.8))
    ear = path('M8 36C3 36 1 40 1 45.5S3 55.5 8 55.5Z',PAPER,INK,1.8)
    ear += path('M10.8 31.5H15.5V58.2H10.8Q7.5 58.2 7.5 54.8V35Q7.5 31.5 10.8 31.5Z',PAPER,INK,1.8)
    ear += path('M8.1 54H15.1',None,INK,.75)
    out += layer('head_ear_R', ear)
    out += layer('head_ear_L', ear, 'translate(100 0) scale(-1 1)')
    shell=path('M41 13H60C73.5 13 84 22 84 33V52.5C84 63 76 69.5 64 69.5H35.8C23 69.5 15.4 62 15.4 52.5V33C15.4 22 26.5 13 41 13Z',PAPER,INK,1.8)
    shell+=path('M26.3 31.6V28.5C26.3 20 30.8 15 37 13.3 M73.7 31.6V28.5C73.7 20 69.2 15 63 13.3',None,INK,.75)
    shell+=path('M29.3 31.3H70.7Q79.4 31.3 79.4 40.8V46.9Q79.4 55.1 70.7 55.1H29.3Q20.2 55.1 20.2 46.9V40.8Q20.2 31.3 29.3 31.3Z',PAPER,INK,.8)
    for x, y in [(33.5,25.7),(66.5,25.7),(33.5,60.1),(66.5,60.1)]:
        shell += circle(x, y, 1.4, PAPER, INK, 1)
    out += layer('head_shell', shell)
    out += layer('visor',path('M29.4 33.8H70.6Q77 33.8 77 40.8V46.5Q77 53.1 70.6 53.1H29.4Q22.3 53.1 22.3 46.5V40.8Q22.3 33.8 29.4 33.8Z',INK,None,0))
    out += layer('eyes', eyes(expression, gaze, blink))
    return out


def hand_art(mode='relaxed'):
    out = rr(-43, -13, 86, 34, 15, INK)
    if mode == 'open':
        # Tres dedos separados y un pulgar; el lateral opuesto se refleja.
        for d in ['M-50 58Q-72 84-66 132Q-64 151-48 150Q-34 147-37 128L-31 75Z',
                  'M-24 58Q-40 93-27 150Q-23 167-8 163Q5 159-1 142L4 64Z',
                  'M6 58Q-4 95 13 143Q19 158 32 151Q45 145 36 130L32 63Z']:
            out += path(d)
        out += path('M30 34Q57 26 74 53L86 88Q89 105 72 110Q59 112 52 96L39 75L19 62Z')
        out += path('M-45 11Q-7-5 31 15L40 60Q20 91-30 79L-53 59Q-60 30-45 11Z')
    elif mode == 'point':
        out += path('M-47 55Q-65 95-54 165Q-51 184-35 181Q-21 178-26 160L-20 67Z')
        for x in [-15, 14]:
            out += path(f'M{x-14} 61Q{x-25} 91 {x-3} 118Q{x+12} 129 {x+22} 116Q{x+30} 104 {x+15} 91L{x+14} 65Z')
        out += path('M29 34Q58 27 72 54L69 91Q66 107 51 102L35 76L17 61Z')
        out += path('M-46 12Q-7-4 30 15L38 57Q15 86-29 77L-53 56Q-57 29-46 12Z')
    elif mode == 'fist':
        out += path('M-49 25Q-28 1 12 12Q43 13 52 41L56 89Q51 116 18 119H-23Q-56 112-60 85Z')
        out += path('M-42 69Q-12 53 35 68M-22 69L-20 108M5 65L7 110', None, INK, 5)
        out += path('M29 25Q60 20 72 48L65 77Q57 92 42 82L22 57Z')
    else:
        # Dedos con falanges curvas, visibles incluso a escala pequeña.
        for d in ['M-51 64Q-62 95-36 125Q-22 143-7 131Q4 122-11 108L-21 72Z',
                  'M-23 66Q-31 95-4 120Q13 137 26 123Q37 111 20 97L8 68Z',
                  'M4 64Q1 88 25 108Q42 122 53 108Q64 94 45 80L34 58Z']:
            out += path(d)
        out += path('M33 28Q60 27 72 57L70 88Q64 106 48 96L39 69L21 56Z', INK)
        out += path('M-46 11Q-10-5 29 13L39 55Q23 82-27 80L-52 59Q-59 31-46 11Z')
    return out


DEFAULT = dict(root_x=0, root_y=0, body=0, head=0, shoulder_R=26, elbow_R=-16, wrist_R=0,
               shoulder_L=-26, elbow_L=-16, wrist_L=0, hip_R=0, knee_R=0, ankle_R=0,
               hip_L=0, knee_L=0, ankle_L=0, gaze_x=0, gaze_y=0, blink=0)

POSES = {
    'P01': dict(name='Neutral', expression='E01', params={}, hands={'R':'relaxed','L':'relaxed'}),
    'P02': dict(name='Saludo', expression='E03', params=dict(shoulder_L=-38, elbow_L=125, wrist_L=-12, head=-3), hands={'R':'relaxed','L':'open'}),
    'P03': dict(name='Explica', expression='E02', params=dict(shoulder_L=-13, elbow_L=95, wrist_L=5, head=3, gaze_x=1), hands={'R':'relaxed','L':'open'}),
    'P04': dict(name='Señala', expression='E02', params=dict(shoulder_L=-30, elbow_L=105, wrist_L=3, head=5, gaze_x=1.6), hands={'R':'relaxed','L':'point'}),
    'P05': dict(name='Piensa', expression='E05', params=dict(shoulder_R=-35, elbow_R=-125, wrist_R=-10, head=7), hands={'R':'fist','L':'relaxed'}),
    'P06': dict(name='Celebra', expression='E03', params=dict(shoulder_R=48, elbow_R=119, shoulder_L=-48, elbow_L=119, head=-2), hands={'R':'open','L':'open'}),
    'P07': dict(name='Preocupado', expression='E07', params=dict(shoulder_R=20, elbow_R=-8, shoulder_L=-20, elbow_L=-8, head=5, body=-1), hands={'R':'open','L':'open'}),
    'P08': dict(name='Reposo', expression='E12', params=dict(head=4, shoulder_R=23, shoulder_L=-23), hands={'R':'relaxed','L':'relaxed'}),
    'P09': dict(name='Escucha', expression='E02', params=dict(head=-6,gaze_x=-.7,elbow_R=-10,elbow_L=-10),hands={'R':'relaxed','L':'relaxed'}),
    'P10': dict(name='Asiente', expression='E08', params=dict(head=6),hands={'R':'relaxed','L':'relaxed'}),
    'P11': dict(name='Presenta a izquierda', expression='E02',params=dict(shoulder_R=13,elbow_R=95,wrist_R=-5,head=-3,gaze_x=-1),hands={'R':'open','L':'relaxed'}),
    'P12': dict(name='Presenta con ambas', expression='E02',params=dict(shoulder_R=15,elbow_R=95,wrist_R=-6,shoulder_L=-15,elbow_L=95,wrist_L=6),hands={'R':'open','L':'open'}),
    'P13': dict(name='Señala a izquierda', expression='E02',params=dict(shoulder_R=30,elbow_R=105,wrist_R=-3,head=-5,gaze_x=-1.6),hands={'R':'point','L':'relaxed'}),
    'P14': dict(name='Señala abajo', expression='E02',params=dict(shoulder_R=40,elbow_R=-20,wrist_R=-12,head=4,gaze_x=-.4,gaze_y=.5),hands={'R':'point','L':'relaxed'}),
    'P15': dict(name='Observa arriba', expression='E04',params=dict(gaze_y=-.7),hands={'R':'relaxed','L':'relaxed'}),
    'P16': dict(name='Acompaña', expression='E08',params=dict(shoulder_R=20,shoulder_L=-20,elbow_R=-2,elbow_L=-2,body=.8,head=3),hands={'R':'open','L':'open'}),
    'P17': dict(name='Listo para trabajar', expression='E09',params=dict(elbow_R=-12,elbow_L=-12,head=-2,body=-1),hands={'R':'fist','L':'fist'}),
    'P18': dict(name='Pregunta', expression='E05',params=dict(shoulder_R=10,elbow_R=110,wrist_R=3,head=-8),hands={'R':'open','L':'relaxed'}),
    'P19': dict(name='Mira a derecha', expression='E02',params=dict(head=8,gaze_x=1.6),hands={'R':'relaxed','L':'relaxed'}),
    'P20': dict(name='Despedida', expression='E03',params=dict(shoulder_L=-20,elbow_L=115,wrist_L=10,head=5),hands={'R':'relaxed','L':'open'}),
}


def joint(name, px, py, angle, body, mirror=1):
    return layer(name, body, f'translate({f(px)} {f(py)}) rotate({f(angle)}) scale({mirror} 1)',
                 pivot_x=px, pivot_y=py, angle=angle, mirror=mirror)


def arm(side, p, hand='relaxed'):
    mirror = 1 if side == 'R' else -1
    upper=path('M-47 12Q-4-7 46 13L52 107Q37 159 0 170Q-42 154-57 111Z')
    upper+=path('M-53 12Q-3-5 52 12L52 43Q-4 61-54 42Z',INK)
    fore=path('M-60 12Q-101 34-99 109L-86 172Q-38 150 43 174Q88 136 83 70Q78 25 42 12Z')
    fore+=path('M-94 51Q-25 13 72 46',None,INK,5)
    fore+=screw(28,106,8)
    fore+=path('M-86 166Q-22 139 47 169L45 195Q-24 173-82 194Z',INK)
    fore+=joint('hand_'+side,0,185,p['wrist_'+side],layer('hand_'+side+'_shape',hand_art(hand),'scale(1.12)'))
    upper+=joint('forearm_'+side,0,167,p['elbow_'+side],fore)
    upper+=circle(0,167,39,INK)+circle(0,167,24,'#244453',INK,7)+circle(0,167,10,INK,None,0)
    return joint('arm_'+side,-216 if side=='R' else 215,-218,p['shoulder_'+side],upper,mirror)


def shoulder(side):
    cap=path('M-83 28Q-27 63 26 39L23 70Q-33 84-86 57Z',INK)
    cap+=path('M-116-5C-105-62-63-105-8-114C40-121 86-102 107-80C59-60 36-18 25 36Q-7 53-73 26L-108 14Q-121 9-116-5Z')
    cap+=screw(-8,-9,8)
    x=-216 if side=='R' else 215
    return layer('shoulder_shell_'+side,cap,f'translate({x} -218) scale({1 if side=="R" else -1} 1)')


def leg(side, p):
    mirror = 1 if side == 'R' else -1
    thigh=path('M-58-5Q-17-38 33-15Q73 27 73 86Q61 145 18 174H-42Q-91 139-88 74Q-84 22-58-5Z')
    thigh+=path('M-32-9Q-64 74-56 142',None,INK,5)+screw(-62,106,7)
    shin=path('M-49 30Q-91 24-112 85Q-136 154-137 219L-126 252Q-38 224 45 261Q83 217 88 146Q87 78 54 31Z')
    shin+=path('M-101 91Q-22 47 77 91 M-129 239Q-44 202 49 246',None,INK,5)
    for x,y in [(-83,106),(53,120),(-101,202),(48,215)]:shin+=screw(x,y,7)
    boot=path('M-177 111Q-175 58-137 30Q-109-1-51-6Q20-14 70 27Q104 55 106 116L109 141H-180Z')
    boot+=path('M-170 102Q-128 25-55 22Q20 18 65 65Q88 92 87 129',None,INK,5)
    boot+=screw(55,93,8)
    boot+=path('M-184 125Q-56 151 112 125V168Q-35 194-184 168Z',INK)
    shin+=joint('foot_'+side,-12,235,p['ankle_'+side],boot)
    shin+=circle(0,0,46,INK)+circle(0,0,28,'#244453',INK,7)+circle(0,0,10,INK,None,0)
    thigh+=joint('shin_'+side,-24,180,p['knee_'+side],shin)
    return joint('leg_'+side,438 if side=='R' else 648,829,p['hip_'+side],thigh,mirror)


def build(expression='E01', params=None, hands=None, background=None, only_head=False):
    p = {**DEFAULT, **(params or {})}
    hands = hands or dict(R='relaxed', L='relaxed')
    if only_head:
        return svg(f'<g transform="translate(25 25) scale(5.5)">{head_art(expression, (p["gaze_x"],p["gaze_y"]),p["blink"])}</g>',600,440, 'Fixie F13 · '+EXPRESSIONS[expression]['name'], background)
    # Piernas y pelvis permanecen bajo el giro del torso: pies plantados.
    root = leg('R',p) + leg('L',p)
    pelvis=path('M408 786Q452 791 509 858L501 891Q455 829 390 818Z',INK)
    pelvis+=path('M678 786Q634 791 577 858L585 891Q631 829 696 818Z',INK)
    pelvis+=path('M425 755Q543 778 660 755Q679 766 686 793C623 811 600 840 575 881H509C479 880 452 825 400 797Q404 766 425 755Z')
    root += layer('pelvis',pelvis)
    torso = ''
    core=rr(431,687,226,40,17,INK)+rr(429,722,230,40,18,INK)
    core+=path('M444 706H644 M442 742H646',None,'#244453',12)
    core+=path('M478 451Q543 435 605 451C671 471 709 551 724 612C722 653 701 682 672 700H414C385 683 362 654 360 616C371 535 416 469 478 451Z')
    core+=path('M431 457C378 493 353 554 359 614L375 642C365 562 394 494 447 461Z',INK)
    core+=path('M655 457C708 493 733 554 727 614L711 642C721 562 692 494 639 461Z',INK)
    core+=path('M443 596L480 531Q486 520 498 520H588Q598 520 605 531L644 596Z',ORANGE)
    core+=path('M445 592H642Q667 593 681 622L701 655C686 680 667 699 637 701H451C421 700 400 680 387 656L405 622Q416 594 445 592Z')
    for x,y in [(447,502),(641,502),(447,644),(641,644)]:
        core += screw(x,y,7)
    torso += layer('torso_shell',core,'translate(-543 -758)')
    torso += arm('R',p,hands.get('R','relaxed')) + arm('L',p,hands.get('L','relaxed'))
    torso += shoulder('R')+shoulder('L')
    neck=rr(467,397,152,35,17)+rr(467,431,152,36,17)
    torso += layer('neck',neck,'translate(-543 -758)')
    # El arte de la cabeza mantiene las coordenadas de 100 unidades del logo R05.
    head = f'<g transform="translate(-261 -393.7) scale(5.25)">{head_art(expression,(p["gaze_x"],p["gaze_y"]),p["blink"])}</g>'
    torso += joint('head',0,-334,p['head'],head)
    root += joint('torso',543,758,p['body'],torso)
    content = joint('fixie_root',97+p['root_x'],75+p['root_y'],0,root)
    return svg(content, title='Fixie F13 · Personaje vectorial por piezas', bg=background)


def pose(code):
    spec=POSES[code]
    return build(spec['expression'],spec['params'],spec['hands'])


def frame(t, params=None, expression='E01', hands=None):
    return dict(t=t,params={**DEFAULT,**(params or {})},expression=expression,hands=hands or dict(R='relaxed',L='relaxed'))


ANIMATIONS={
 'A01':dict(name='Espera',seconds=4,fps=24,frames=[frame(0),frame(1,dict(body=.6,head=-.8,shoulder_R=27,shoulder_L=-27)),frame(2,dict(body=0,head=0,gaze_x=1.2)),frame(3,dict(body=-.6,head=.8,shoulder_R=25,shoulder_L=-25)),frame(4)],blinks=[[.85,1.04],[2.7,2.9]]),
 'A02':dict(name='Saludo',seconds=4,fps=24,frames=[frame(0),frame(.65,POSES['P02']['params'],'E03',POSES['P02']['hands']),frame(1.05,{**POSES['P02']['params'],'wrist_L':16},'E03',POSES['P02']['hands']),frame(1.4,{**POSES['P02']['params'],'wrist_L':-15},'E03',POSES['P02']['hands']),frame(1.8,{**POSES['P02']['params'],'wrist_L':16},'E03',POSES['P02']['hands']),frame(2.2,{**POSES['P02']['params'],'wrist_L':-15},'E03',POSES['P02']['hands']),frame(2.8,POSES['P02']['params'],'E03',POSES['P02']['hands']),frame(3.6),frame(4)],blinks=[[3.15,3.32]]),
 'A03':dict(name='Explica',seconds=4,fps=24,frames=[frame(0),frame(.8,POSES['P03']['params'],'E02',POSES['P03']['hands']),frame(1.5,{**POSES['P03']['params'],'head':-2,'elbow_L':75},'E02',POSES['P03']['hands']),frame(2.4,{**POSES['P03']['params'],'head':3,'elbow_L':89},'E02',POSES['P03']['hands']),frame(3.4),frame(4)],blinks=[[2.65,2.82]]),
 'A04':dict(name='Celebra',seconds=4,fps=24,frames=[frame(0),frame(.6,dict(shoulder_R=5,elbow_R=-30,shoulder_L=-5,elbow_L=30,head=3),'E09'),frame(1.3,POSES['P06']['params'],'E03',POSES['P06']['hands']),frame(1.8,{**POSES['P06']['params'],'head':2},'E03',POSES['P06']['hands']),frame(2.35,POSES['P06']['params'],'E03',POSES['P06']['hands']),frame(3.5),frame(4)],blinks=[[3.6,3.78]]),
}

ANIMATIONS.update({
 'A05':dict(name='Piensa',seconds=4,fps=24,stateMode='hold',frames=[frame(0),frame(.85,POSES['P05']['params'],'E05',POSES['P05']['hands']),frame(2.2,{**POSES['P05']['params'],'head':4},'E05',POSES['P05']['hands']),frame(3.4),frame(4)],blinks=[[.75,.94],[3.2,3.38]]),
 'A06':dict(name='Presenta',seconds=4,fps=24,stateMode='hold',frames=[frame(0),frame(.9,POSES['P12']['params'],'E02',POSES['P12']['hands']),frame(2.3,{**POSES['P12']['params'],'head':-3},'E02',POSES['P12']['hands']),frame(3.5),frame(4)],blinks=[[.8,.98],[2.6,2.78]]),
 'A07':dict(name='Asiente',seconds=4,fps=24,stateMode='hold',frames=[frame(0),frame(.7,POSES['P09']['params'],'E02'),frame(1.1,POSES['P10']['params'],'E08'),frame(1.5,dict(head=-3),'E08'),frame(1.85,POSES['P10']['params'],'E08'),frame(2.3,dict(head=0),'E08'),frame(3.4),frame(4)],blinks=[[.58,.76],[2.6,2.79]]),
 'A08':dict(name='Despedida',seconds=4,fps=24,stateMode='hold',frames=[frame(0),frame(.7,POSES['P20']['params'],'E03',POSES['P20']['hands']),frame(1.2,{**POSES['P20']['params'],'wrist_L':-12},'E03',POSES['P20']['hands']),frame(1.65,{**POSES['P20']['params'],'wrist_L':12},'E03',POSES['P20']['hands']),frame(2.2,POSES['P20']['params'],'E03',POSES['P20']['hands']),frame(3.4),frame(4)],blinks=[[.6,.79],[3.3,3.49]]),
})


def animation_data():
    return dict(version='1.1.0',canvas=[1280,1600],root_origin=[97,75],controls=CONTROLS,default=DEFAULT,
                expressions=EXPRESSIONS,poses=POSES,animations=ANIMATIONS,
                hands={k:hand_art(k) for k in ['relaxed','open','point','fist']})


def sample(code,t):
    data=animation_data()
    return sample_normalized(normalize_clip(ANIMATIONS[code],data),t,DEFAULT)


def text(s,x,y,size=24,fill=INK,weight=500):
    return f'<text x="{x}" y="{y}" font-family="Space Grotesk,DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(s)}</text>'


def inner(doc,prefix):
    root=ET.fromstring(doc)
    content=''.join(ET.tostring(child,encoding='unicode') for child in root if not child.tag.endswith('title'))
    content=content.replace('ns0:','').replace('xmlns:ns0=', 'xmlns=')
    # IDs únicos en láminas con varias instancias del personaje.
    import re
    ids=re.findall(r'\bid="([^"]+)"',content)
    for ident in sorted(set(ids),key=len,reverse=True):
        content=content.replace(f'id="{ident}"',f'id="{prefix}{ident}"').replace(f'url(#{ident})',f'url(#{prefix}{ident})')
    return content


def sheets():
    out=rr(0,0,1600,1190,0,PAPER,None,0)+text('FIXIE F13 · Ojos y expresiones',55,65,40,weight=700)
    out+=text('Los dos sensores y el cuerpo cuentan la emoción. Sin boca ni cejas.',55,102,21,GRAY)
    for n,(code,e) in enumerate(EXPRESSIONS.items()):
        x=35+(n%4)*395; y=130+(n//4)*343
        out+=f'<g transform="translate({x} {y}) scale(.62)">{inner(build(code,only_head=True),code+"_")}</g>'
        out+=text(code+' · '+e['name'],x+36,y+285,23,weight=700)
    (BASE/'03_Expresiones/FIXIE_F13_expresiones.svg').write_text(svg(out,1600,1190,defs=False),encoding='utf-8')
    out=rr(0,0,1700,1270,0,PAPER,None,0)+text('FIXIE F13 · Poses de comunicación',50,60,40,weight=700)
    out+=text('L / R pertenecen al personaje. La aleta queda del lado izquierdo de Fixie.',50,98,20,GRAY)
    for n,(code,spec) in enumerate(list(POSES.items())[:8]):
        x=12+(n%4)*420; y=120+(n//4)*565
        out+=f'<g transform="translate({x} {y}) scale(.29)">{inner(pose(code),code+"_")}</g>'
        out+=text(code+' · '+spec['name'],x+55,y+510,23,weight=700)
    (BASE/'04_Poses/FIXIE_F13_poses.svg').write_text(svg(out,1700,1270,defs=False),encoding='utf-8')
    for codes,name,title in [(list(POSES)[8:],'FIXIE_F13_poses_adicionales','12 poses nuevas'),(list(POSES),'FIXIE_F13_catalogo_20_poses','Catálogo de 20 poses')]:
        height=140+math.ceil(len(codes)/4)*565
        out=rr(0,0,1700,height,0,PAPER,None,0)+text('FIXIE F13 · '+title,50,60,40,weight=700)
        out+=text('Mismas piezas rígidas y proporciones. Cambian giros, ojos y manos.',50,98,20,GRAY)
        for n,code in enumerate(codes):
            x=12+(n%4)*420;y=120+(n//4)*565
            out+=f'<g transform="translate({x} {y}) scale(.29)">{inner(pose(code),code+"_")}</g>'
            out+=text(code+' · '+POSES[code]['name'],x+18,y+510,21,weight=700)
        (BASE/'04_Poses'/f'{name}.svg').write_text(svg(out,1700,height,defs=False),encoding='utf-8')


def export_parts(doc):
    root=ET.fromstring(doc)
    parents={child:parent for parent in root.iter() for child in parent}
    names=['pelvis','torso_shell','neck','head_fin','head_ear_R','head_ear_L','head_shell','visor','eyes',
           'shoulder_shell_R','shoulder_shell_L','arm_R','arm_L','forearm_R','forearm_L','hand_R','hand_L',
           'leg_R','leg_L','shin_R','shin_L','foot_R','foot_L']
    # Las piezas de las cadenas son segmentos aislados, no la cadena entera.
    exclusions={'arm_R':['forearm_R','shoulder_shell_R'],'arm_L':['forearm_L','shoulder_shell_L'],
                'forearm_R':['hand_R'],'forearm_L':['hand_L'],'leg_R':['shin_R'],'leg_L':['shin_L'],
                'shin_R':['foot_R'],'shin_L':['foot_L']}
    records=[]
    for name in names:
        node=next(e for e in root.iter() if e.get('id')==name)
        piece=copy.deepcopy(node)
        for child in list(piece):
            if child.get('id') in exclusions.get(name,[]): piece.remove(child)
        parent=parents.get(node)
        chain=[]
        while parent is not None and parent is not root:
            chain.append(parent); parent=parents.get(parent)
        for ancestor in chain:
            wrapper=ET.Element('{'+NS+'}g',{'transform':ancestor.get('transform','')})
            wrapper.append(piece); piece=wrapper
        docpart=svg(ET.tostring(piece,encoding='unicode'),title='Fixie F13 · Pieza '+name)
        (BASE/'05_Rig_2D/piezas'/f'{name}.svg').write_text(docpart,encoding='utf-8')
        records.append(dict(id=name,svg=f'piezas/{name}.svg',png=f'piezas/{name}.png',canvas=[1280,1600],same_canvas=True))
    return records


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--build',action='store_true'); args=parser.parse_args()
    if not args.build: parser.print_help(); return
    for name in ['02_Vector','03_Expresiones','04_Poses','05_Rig_2D/piezas','06_Animacion','07_Produccion']:
        (BASE/name).mkdir(parents=True,exist_ok=True)
    doc=build()
    (BASE/'02_Vector/FIXIE_F13_master.svg').write_text(doc,encoding='utf-8')
    (BASE/'05_Rig_2D/FIXIE_F13_rig.svg').write_text(doc,encoding='utf-8')
    for code,spec in EXPRESSIONS.items():
        (BASE/'03_Expresiones'/f'{code}_{spec["name"].lower()}.svg').write_text(build(code,only_head=True),encoding='utf-8')
    for code,spec in POSES.items():
        (BASE/'04_Poses'/f'{code}.svg').write_text(pose(code),encoding='utf-8')
    for mode in ['relaxed','open','point','fist']:
        (BASE/'05_Rig_2D'/f'mano_{mode}.svg').write_text(svg(f'<g transform="translate(100 30)">{hand_art(mode)}</g>',210,220,'Fixie · Mano '+mode),encoding='utf-8')
    sheets()
    pieces=export_parts(doc)
    nodes=[]
    root=ET.fromstring(doc); parents={child:parent for parent in root.iter() for child in parent}
    for e in root.iter():
        if 'data-pivot-x' not in e.attrib: continue
        par=parents[e]
        while par is not root and 'data-pivot-x' not in par.attrib: par=parents[par]
        nodes.append(dict(id=e.get('id'),parent=par.get('id'),local_pivot=[float(e.get('data-pivot-x')),float(e.get('data-pivot-y'))],rest_angle=float(e.get('data-angle')),reflection_x=int(e.get('data-mirror')),transform_order='translate rotate scale'))
    rig=dict(version='1.1.0',character='Fixie',model='F13',date='2026-11-14',canvas=[1280,1600],units='SVG user units',sides='L/R anatómicos del personaje; R se ve a la izquierda en frente',root_origin=[97,75],nodes=nodes,pieces=pieces)
    (BASE/'05_Rig_2D/pivotes_y_capas.json').write_text(json.dumps(rig,ensure_ascii=False,indent=2),encoding='utf-8')
    data=animation_data()
    (BASE/'07_Produccion/controles.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    sdk=BASE/'08_Animacion_por_codigo';sdk.mkdir(parents=True,exist_ok=True)
    (sdk/'fixie-data.js').write_text('(function(g){const data='+json.dumps(data,ensure_ascii=False)+';if(typeof module==="object"&&module.exports)module.exports=data;else g.FIXIE_DATA=data;})(typeof globalThis!=="undefined"?globalThis:this);\n',encoding='utf-8')
    print(f'Fuentes SVG y datos creados en {BASE}')


if __name__=='__main__': main()
