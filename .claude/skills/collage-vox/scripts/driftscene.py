"""TECNOFIX EXPLICA · Drift del joystick, estilo Vox sobre tablero TINTA (cambios respecto de pasta/PS3):
fondo oscuro, palabras clave grandes que caen de golpe (en vez de fichas FIG), transiciones en barrido con desenfoque,
cámara que empuja despacio en cada toma, despiece del control, pantalla dividida, gráfico de señal en vivo.
  python3 timing.py tiempos.json && ESCENA=driftscene python3 render.py
  python3 driftscene.py 10,200,400 hoja.png   (hoja de control)"""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, cv2
import lib
from lib import *
import figures as fg
import ilustraciones as il
import scene as base
from scene import E, P, draw_el, add_sfx_for, circle, arrow, cue, STARTS, ENDS, DUR

SFX = base.SFX
BEATS = []
TINTA = np.array([20, 44, 58], np.float32)
MARFIL = (247.0, 244.0, 237.0)
NARANJA = tuple(float(v) for v in YEL)
PIZARRA = np.array([58, 92, 112], np.float32)
# letras de rescate legibles sobre tinta (fondo claro o naranja)
lib.RANSOM_STYLES[:] = [("serifb", BEIGE, INK), ("anton", YEL, INK), ("serifb", PAPERW, YEL), ("elite", BEIGE, INK), ("anton", PIZARRA, PAPERW)]
TRANS = {1: "whip", 2: "whip", 3: "whip", 4: "punch", 5: "punch", 6: "whip", 7: "whip", 8: "whip", 9: "whip", 10: "whip"}
WALK_DIR = os.environ.get("FIXIE_WALK", os.path.join(os.path.dirname(HERE), "fixie_P21"))
FIXIE_DIR = os.environ.get("FIXIE_DIR", os.path.join(HERE, "fixie"))

# ------------------------------------------------------------------ piezas a color, con anclas en coordenadas del PNG de 2048
GEO = {}   # nombre -> (escala, ancho_bbox, alto_bbox, x0_bbox, y0_bbox)


def pieza(nombre, archivo, ancho, edge=9, caja=None, seed=1):
    im = il.leer(archivo)
    x0, x1, y0, y1 = caja or il.bbox(im)
    sub = np.ascontiguousarray(im[y0:y1, x0:x1]); s = ancho / sub.shape[1]
    P[nombre] = base.color_piece(sub, s, edge=edge, seed=seed)
    GEO[nombre] = (s, sub.shape[1], sub.shape[0], x0, y0)


def ancla(nombre, cx, cy, px, py):
    """Punto (px, py) del PNG de 2048 -> pantalla, con la pieza centrada en (cx, cy)."""
    s, bw, bh, x0, y0 = GEO[nombre]
    return cx + (px - x0 - bw / 2) * s, cy + (py - y0 - bh / 2) * s


# ------------------------------------------------------------------ elementos nuevos
def kw(at, text, x, y, size=84, color=MARFIL, ang=0.0, until=None, barra=False):
    """Palabra clave grande que cae de golpe (slap), con barra naranja opcional debajo."""
    img = text_img(text, "serifb", size, tuple(color), 0, False)

    def fn(cv, f, t):
        bx, by, br = boil(("kw", text, at), f, 1.2)
        if barra:
            w = img.shape[1] - 12; k = min(1, (t + 2) / 8)
            cv2.rectangle(cv, (int(x - w / 2 - 14), int(y + size * 0.28)), (int(x - w / 2 - 14 + (w + 28) * k), int(y + size * 0.62)), NARANJA, -1)
        place(cv, img, x + bx, y + by, ang + br, slap(t))
    el = E("func", at, fn=fn, kwpop=True)
    if until: el["until"] = until
    return el


def fn_el(at, fn, until=None):
    el = E("func", at, fn=fn)
    if until: el["until"] = until
    return el


def mover(nombre, at, x0, y0, x1, y1, dur=14, ang=0, until=None, sc=1.0):
    """Pieza que viaja de (x0,y0) a (x1,y1) con ease-out."""
    def fn(cv, f, t):
        k = ease_out(t / dur); bx, by, br = boil(("mv", nombre, at), f, 1.0)
        place(cv, P[nombre]["img"], x0 + (x1 - x0) * k + bx, y0 + (y1 - y0) * k + by, ang + br, sc)
    return fn_el(at, fn, until)


# ------------------------------------------------------------------ tele con Fixie caminando
WALK = []
TV_SCREEN = (450, 552, 1599, 1214)       # pantalla negra en tele.jpg (2048)


def cargar_walk(alto):
    WALK.clear()
    for i in range(0, 72, 2):
        im = cv2.imread(os.path.join(WALK_DIR, f"Fixie_P21_{i:04d}.png"), cv2.IMREAD_UNCHANGED)
        s = alto / im.shape[0]
        im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        WALK.append((im[..., 2::-1].astype(np.float32), im[..., 3].astype(np.float32)[..., None] / 255))


def tele(at, cx, cy, until=None, t_on=0, x_ini=0.0):
    """Tele (pieza) + juego en la pantalla: Fixie cruza caminando aunque nadie toque el control."""
    def fn(cv, f, t):
        bx, by, br = boil(("tv", at), f, 0.8)
        place(cv, P["tele"]["img"], cx + bx, cy + by, br * 0.3, slap(t))
        if slap(t) != 1.0: return
        x0, y0 = ancla("tele", cx + bx, cy + by, TV_SCREEN[0] + 10, TV_SCREEN[1] + 10)
        x1, y1 = ancla("tele", cx + bx, cy + by, TV_SCREEN[2] - 10, TV_SCREEN[3] - 10)
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        scr = cv[y0:y1, x0:x1]; h, w = scr.shape[:2]
        g = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
        scr[:] = np.array([28, 58, 76], np.float32) * (1 - g) + np.array([44, 80, 100], np.float32) * g
        suelo = int(h * 0.86)
        scr[suelo:] = np.array([240, 138, 37], np.float32) * 0.55 + np.array([20, 44, 58], np.float32) * 0.45
        cv2.line(scr, (0, suelo), (w, suelo), MARFIL, 3, cv2.LINE_AA)
        for k in range(6):   # nubes/pixeles de fondo que pasan
            px = int((k * 197 - (t + t_on) * 1.5) % (w + 80)) - 40
            cv2.rectangle(scr, (px, int(h * (0.18 + 0.09 * (k % 3)))), (px + 46, int(h * (0.18 + 0.09 * (k % 3))) + 14), (80, 116, 136), -1)
        rgb, a = WALK[((t + t_on) // 2) % len(WALK)]
        fh, fw = a.shape[:2]
        avance = 1.1873 * fw / 72.0
        xc = int(-fw * 0.3 + (x_ini * w + (t + t_on) * avance) % (w + fw * 0.6))
        yt = suelo - int(fh * 0.93)
        sx0, sx1 = max(0, xc - fw // 2), min(w, xc + fw - fw // 2)
        sy0, sy1 = max(0, yt), min(h, yt + fh)
        if sx1 > sx0 and sy1 > sy0:
            fx0, fy0 = sx0 - (xc - fw // 2), sy0 - yt
            r = rgb[fy0:fy0 + sy1 - sy0, fx0:fx0 + sx1 - sx0]; al = a[fy0:fy0 + sy1 - sy0, fx0:fx0 + sx1 - sx0]
            scr[sy0:sy1, sx0:sx1] = scr[sy0:sy1, sx0:sx1] * (1 - al) + r * al
        # brillo de pantalla
        scr[: int(h * 0.12)] = scr[: int(h * 0.12)] * 0.92 + 255 * 0.08
    return fn_el(at, fn, until)


# ------------------------------------------------------------------ potenciómetro: pista + patita que gira sobre el eje
HUB_PISTA = (1023.3, 964.0)
HUB_PATITA = (1023.35, 1208.4)
REL_PATITA = 0.65                        # agujero de la patita -> agujero de la pista


def patita_piece(nombre, escala_pista):
    im = il.leer("patita_v2.png"); im = np.pad(im, ((300, 300), (300, 300), (0, 0)))
    cx, cy, R = int(HUB_PATITA[0]) + 300, int(HUB_PATITA[1]) + 300, 940
    sq = np.ascontiguousarray(im[cy - R:cy + R, cx - R:cx + R])
    P[nombre] = base.color_piece(sq, escala_pista * REL_PATITA, edge=4, seed=6)


def pote(at, cx, cy, angulo, gastada_desde=None, until=None, ancho=860, polvo=None, limpia=None, vuelve=None):
    """Pista (nueva -> gastada) + patita girando según angulo(f). La patita gira sobre el centro del agujero."""
    pn, pg, pp = f"pista_n_{ancho}", f"pista_g_{ancho}", f"patita_{ancho}"

    def fn(cv, f, t):
        bx, by, br = boil(("pote", at), f, 0.7)
        place(cv, P[pn]["img"], cx + bx, cy + by, 0, slap(t))
        if gastada_desde is not None and f >= gastada_desde:
            place(cv, P[pg]["img"], cx + bx, cy + by, 0, slap(f - gastada_desde))
        if polvo is not None and f >= polvo: dibujar_polvo(cv, f - polvo, cx, cy, GEO[pn][0], limpia=(None if limpia is None else f - limpia), vuelve=(None if vuelve is None else f - vuelve))
        hx, hy = ancla(pn, cx + bx, cy + by, *HUB_PISTA)
        place(cv, P[pp]["img"], hx, hy, angulo(f), slap(t))
    return fn_el(at, fn, until)


def dibujar_polvo(cv, t, cx, cy, s, limpia=None, vuelve=None):
    r = np.random.default_rng(12)
    n = 90
    ang = r.uniform(-math.pi * 0.95, math.pi * 0.95, n) - math.pi / 2
    rad = r.uniform(470, 760, n) * s
    t0 = r.uniform(0, 30, n); size = r.uniform(3, 9, n)
    for i in range(n):
        k = (t - t0[i]) / 18
        if vuelve is not None and vuelve >= 0: k = (vuelve - t0[i] * 0.5) / 14
        elif limpia is not None and limpia > i * 0.25: continue
        if k <= 0: continue
        k = min(1, k)
        x = cx + math.cos(ang[i]) * rad[i]; y = cy - 40 * s + math.sin(ang[i]) * rad[i] - (1 - k) * 220
        col = (120 + 30 * (i % 3), 104 + 20 * (i % 2), 86)
        cv2.circle(cv, (int(x), int(y)), int(size[i]), col, -1, cv2.LINE_AA)


# ------------------------------------------------------------------ gráfico de señal en vivo (osciloscopio)
def grafico(at, x0, y0, w, h, valor, until=None, etiqueta="SEÑAL"):
    tag = text_img(etiqueta, "serifb", 34, NARANJA, 2, False)

    def fn(cv, f, t):
        k = slap(t)
        if k == 0: return
        cv2.rectangle(cv, (x0, y0), (x0 + w, y0 + h), (12, 30, 40), -1)
        for gx in range(x0, x0 + w, 60): cv2.line(cv, (gx, y0), (gx, y0 + h), (34, 62, 78), 1)
        for gy in range(y0, y0 + h, 60): cv2.line(cv, (x0, gy), (x0 + w, gy), (34, 62, 78), 1)
        cv2.line(cv, (x0, y0 + h // 2), (x0 + w, y0 + h // 2), (70, 104, 122), 2)
        cv2.rectangle(cv, (x0, y0), (x0 + w, y0 + h), MARFIL, 5, cv2.LINE_AA)
        N = 150; pts = []
        for i in range(N):
            ff = f - (N - 1 - i)
            if ff < at: continue
            v = max(-1, min(1, valor(ff)))
            pts.append((x0 + 20 + (w - 60) * i / (N - 1), y0 + h / 2 - v * (h / 2 - 34)))
        if len(pts) > 1:
            arr = np.array(pts, np.int32)
            cv2.polylines(cv, [arr], False, (120, 70, 20), 16, cv2.LINE_AA)
            cv2.polylines(cv, [arr], False, NARANJA, 7, cv2.LINE_AA)
            cv2.circle(cv, tuple(int(v) for v in arr[-1]), 13, MARFIL, -1, cv2.LINE_AA)
        place(cv, tag, x0 + 24 + tag.shape[1] / 2, y0 + 34)
    return fn_el(at, fn, until)


def ruido(ff):
    """Lectura que salta con la palanca quieta."""
    r = np.random.default_rng(ff // 3)
    base_ = 0.05 * math.sin(ff / 7)
    return base_ + (r.uniform(-0.95, 0.95) if r.random() < 0.33 else r.normal(0, 0.06))


def glow(at, x, y, r0, until=None, color=NARANJA):
    def fn(cv, f, t):
        p = 0.5 + 0.5 * math.sin(t / 3.0)
        for k, a in ((3, 0.18), (2, 0.3), (1, 0.55)):
            lay = cv.copy(); cv2.circle(lay, (int(x), int(y)), int(r0 * (0.8 + 0.25 * k) * (0.9 + 0.2 * p)), color, -1, cv2.LINE_AA)
            cv[:] = cv * (1 - a * 0.35) + lay * a * 0.35
    return fn_el(at, fn, until)


def fantasma(sc=1.0, dx=0, dy=0):
    def T(p): return [(540 + (x - 540) * sc + dx, 560 + (y - 560) * sc + dy) for x, y in p]
    body = spline([(410, 720), (405, 560), (430, 460), (540, 395), (650, 460), (675, 560), (670, 720), (640, 690), (610, 725),
                   (575, 692), (540, 727), (505, 692), (470, 725), (440, 690), (410, 720)], 16)
    ojos = [ellipse_pts(540 + (ex - 540) * sc + dx, 560 + (540 - 560) * sc + dy, 20 * sc, 28 * sc, seed=k, turns=1.05) for k, ex in ((2, 495), (3, 585))]
    return [np.array(T(body))] + ojos


# ------------------------------------------------------------------ beats
def b0():   # ¿Tu personaje camina solo… aunque no estés tocando nada?
    s = 0
    cx, cy = 540, 1390
    lx, ly = ancla("control", cx, cy, 811, 1081)
    return [
        tele(0, 540, 470),
        E("sheet", cue(0, "camina", -6), x=540, y=900, w=960, h=180, seed=31, ang=-1.0),
        E("ransom", cue(0, "camina", -4), text="¿CAMINA SOLO?", x=540, y=900, size=104, seed=5, every=1),
        E("piece", 6, name="control", x=cx, y=cy, ang=-2, boil=0.8),
        E("ink", cue(0, "tocando", -2), strokes=circle(lx, ly, 92, 80, seed=4), w=10, color=YEL, dur=10),
        E("note", cue(0, "tocando", -6), text="¡nadie lo toca!", x=560, y=1700, size=62, ang=-4, color=MARFIL),
    ]


def b1():   # No es un fantasma. Se llama drift.
    s = STARTS[1]
    return [
        E("ink", s + 2, strokes=fantasma(1.45, 0, 120), w=12, color=MARFIL, dur=14),
        kw(cue(1, "fantasma", -4), "NO ES UN FANTASMA", 540, 1040, 76),
        E("ink", cue(1, "fantasma", 8), strokes=[spline([(330, 330), (750, 900)], 8), spline([(750, 330), (330, 900)], 8)], w=24, color=YEL, dur=8),
        kw(cue(1, "se", -2), "se llama", 540, 1250, 64, color=(170, 190, 200)),
        E("sheet", cue(1, "drift", -10), x=540, y=1500, w=900, h=300, seed=32, ang=1.2),
        E("ransom", cue(1, "drift", -8), text="DRIFT", x=540, y=1500, size=220, seed=9, every=2),
    ]


EXPLOTA = [  # (pieza, y destino) dibujadas de abajo hacia arriba
    ("carcasa_int", 1390), ("motores", 1390), ("placa", 905), ("capuchones", 640), ("carcasa_sup", 420)]


def b2():   # Adentro de cada palanca hay dos sensores chiquitos: uno mide izquierda y derecha, el otro, arriba y abajo.
    s = STARTS[2]; ab = cue(2, "adentro", -2); sen = cue(2, "sensores", -8)

    def despiece(cv, f, t):
        k = ease_out((f - ab) / 16) if f >= ab else 0
        for i, (n, yt) in enumerate(EXPLOTA):
            bx, by, br = boil(("exp", n), f, 1.0)
            vib = (3 * math.sin(f * 2.1) if n == "motores" and f > ab + 16 else 0)
            place(cv, P[n]["img"], 540 + bx + vib, 1000 + (yt - 1000) * k + by, br)
    px, py = ancla("placa", 540, 905, 530, 1325); qx, qy = ancla("placa", 540, 905, 1516, 1325)
    mx, my = 540, 1090
    l1 = ancla("modulo", mx, my, 652, 1155); l2 = ancla("modulo", mx, my, 1404, 1155)
    return [
        E("piece", s + 2, name="control_med", x=540, y=1000, ang=0, boil=0.8, until=ab),
        fn_el(ab, despiece, until=sen),
        E("ink", cue(2, "palanca", -2), strokes=circle(px, py, 54, 50, seed=6) + circle(qx, qy, 54, 50, seed=7), w=9, color=YEL, dur=10, until=sen),
        kw(cue(2, "palanca", -4), "CADA PALANCA", 540, 1790, 72, barra=True, until=sen),
        kw(sen, "2 SENSORES", 540, 250, 96, barra=True),
        E("piece", sen + 2, name="modulo", x=mx, y=my, ang=0, boil=0.7),
        E("ink", cue(2, "izquierda", -4), strokes=circle(*l1, 95, 120, seed=8), w=10, color=YEL, dur=8),
        kw(cue(2, "izquierda", -2), "IZQUIERDA / DERECHA", 330, 1640, 46),
        E("ink", cue(2, "izquierda", 4), strokes=[spline([(l1[0] - 20, l1[1] + 130), (300, 1590)], 8)], w=6, color=MARFIL, dur=6),
        E("ink", cue(2, "arriba", -4), strokes=circle(*l2, 95, 120, seed=9), w=10, color=YEL, dur=8),
        kw(cue(2, "arriba", -2), "ARRIBA / ABAJO", 760, 1760, 46),
        E("ink", cue(2, "arriba", 4), strokes=[spline([(l2[0] + 20, l2[1] + 130), (790, 1710)], 8)], w=6, color=MARFIL, dur=6),
    ]


def ang_quieto(f): return 0.0


def b3():   # Cada uno es un potenciómetro: una pista de carbón, y una patita de metal que se desliza encima.
    s = STARTS[3]; cx, cy = 540, 1060; d0 = cue(3, "desliza", -4)
    hx, hy = 540, 1022

    def ang(f): return 0 if f < d0 else 48 * math.sin((f - d0) / 11)
    return [
        kw(cue(3, "potenciometro", -4), "POTENCIÓMETRO", 540, 250, 88, barra=True),
        pote(s + 2, cx, cy, ang),
        kw(cue(3, "pista", -2), "PISTA DE CARBÓN", 540, 1640, 56, color=NARANJA),
        E("ink", cue(3, "pista", 6), strokes=arrow([(330, 1600), (230, 1420), (285, 1200)], head=26), w=7, color=MARFIL, dur=8),
        kw(cue(3, "patita", -2), "PATITA DE METAL", 540, 1780, 56),
        E("ink", cue(3, "patita", 6), strokes=arrow([(800, 1745), (900, 1450), (640, 1080)], head=26), w=7, color=MARFIL, dur=8),
    ]


def b4():   # Según dónde esté la patita, el joystick le avisa a la consola cuánto lo moviste.
    s = STARTS[4]

    def ang(f): return 52 * math.sin((f - s) / 13)
    return [
        pote(s, 300, 560, ang, ancho=500),
        E("piece", s + 6, name="consola", x=820, y=600, ang=3, boil=1.0),
        E("ink", cue(4, "avisa", -4), strokes=arrow([(560, 520), (640, 470), (700, 520)], head=24), w=8, color=YEL, dur=8),
        grafico(s + 4, 90, 960, 900, 560, lambda ff: ang(ff) / 52),
        kw(cue(4, "cuanto", -4), "¿CUÁNTO LO MOVISTE?", 540, 1660, 66, barra=True),
    ]


def b5():   # El problema: con el uso, la pista se gasta… y se mete polvo.
    s = STARTS[5]; cx, cy = 540, 1060

    def ang(f): return 50 * math.sin((f - s) / 4.2)
    return [
        kw(cue(5, "problema", -4), "EL PROBLEMA", 540, 250, 92, color=NARANJA),
        pote(s, cx, cy, ang, gastada_desde=cue(5, "gasta", -4), polvo=cue(5, "polvo", -6)),
        E("sheet", cue(5, "gasta", -6), x=540, y=1660, w=820, h=170, seed=33, ang=-1.0),
        E("ransom", cue(5, "gasta", -4), text="SE GASTA", x=540, y=1660, size=104, seed=4, every=1),
        E("note", cue(5, "polvo", -2), text="+ polvo", x=640, y=1760, size=66, ang=-5, color=MARFIL),
    ]


def b6():   # Entonces la lectura salta, aunque la palanca esté quieta. Y la consola cree que la estás moviendo.
    s = STARTS[6]; cree = cue(6, "cree", -6)
    cx, cy = 540, 1350
    lx, ly = ancla("control_b6", cx, cy, 811, 1081)
    return [
        grafico(s + 2, 90, 240, 900, 520, ruido, etiqueta="LECTURA"),
        kw(cue(6, "salta", -4), "¡SALTA!", 540, 850, 104, color=NARANJA),
        E("piece", s + 4, name="control_b6", x=cx, y=cy, ang=0, boil=0.3, until=cree),
        E("ink", cue(6, "quieta", -4), strokes=circle(lx, ly, 80, 70, seed=12), w=9, color=YEL, dur=8, until=cree),
        E("note", cue(6, "quieta", 0), text="quieta", x=640, y=1600, size=72, ang=-4, color=MARFIL, until=cree),
        tele(cree, 540, 1340, x_ini=0.35),
        kw(cue(6, "moviendo", -6), "¡SE MUEVE SOLO!", 540, 1790, 72, barra=True),
    ]


def b7():   # Limpiarla a veces ayuda, pero dura poco. ... cambiar el módulo de la palanca, que va soldado a la placa… en el taller.
    s = STARTS[7]; cam = cue(7, "cambiar", -6); sol = cue(7, "soldado", -8)
    cx, cy = 540, 1040

    def ang(f): return 40 * math.sin((f - s) / 5)
    tx, ty = ancla("soldador", 540, 1000, 604, 1410)
    mx, my = 540, 1080
    l1 = ancla("modulo", mx, my, 652, 1155); l2 = ancla("modulo", mx, my, 1404, 1155)
    brillos = sum([[spline([(x - 26, y), (x + 26, y)], 4), spline([(x, y - 26), (x, y + 26)], 4)] for x, y in ((300, 820), (760, 760), (840, 1160))], [])
    barrido = [spline([(220 + i * 30, 640 + i * 110), (540, 600 + i * 110 + 40), (860 - i * 30, 640 + i * 110)], 14) for i in range(7)]
    return [
        kw(cue(7, "limpiarla", -4), "LIMPIAR", 540, 250, 92, until=cam),
        pote(s, cx, cy, ang, gastada_desde=s - 999, polvo=s - 300, limpia=cue(7, "limpiarla", 0), vuelve=cue(7, "dura", -2), until=cam),
        E("ink", cue(7, "ayuda", -4), strokes=brillos, w=7, color=MARFIL, dur=8, until=cue(7, "dura", -4)),
        E("ink", cue(7, "ayuda", -2), strokes=[spline([(760, 250), (790, 290), (860, 190)], 10)], w=14, color=YEL, dur=6, until=cam),
        kw(cue(7, "dura", -4), "DURA POCO", 540, 1700, 96, color=NARANJA, until=cam),
        kw(cam, "CAMBIAR EL MÓDULO", 540, 250, 76, barra=True, until=sol),
        E("piece", cam + 2, name="modulo", x=mx, y=my, ang=0, boil=0.7, until=sol),
        E("ink", cue(7, "modulo", 0), strokes=circle(mx, my + 20, 420, 440, seed=15), w=10, color=YEL, dur=10, until=sol),
        kw(cue(7, "palanca", -4), "NUEVO", 540, 1720, 96, color=NARANJA, until=sol),
        kw(sol, "VA SOLDADO", 540, 250, 96, barra=True),
        E("piece", sol + 2, name="soldador", x=540, y=1000, ang=0, boil=0.6),
        glow(sol + 4, tx, ty, 34),
        kw(cue(7, "placa", -4), "A LA PLACA", 540, 1480, 70),
        E("sheet", cue(7, "taller", -10), x=540, y=1680, w=920, h=190, seed=34, ang=-1.0),
        E("ransom", cue(7, "taller", -8), text="EN EL TALLER", x=540, y=1680, size=100, seed=6, every=1),
    ]


def b8():   # ¿Querés ir un paso más allá? Te ponemos módulos de efecto Hall: miden con imanes, sin rozar, ...
    s = STARTS[8]; ef = cue(8, "efecto", -6)
    hx, hy = 540, 1060
    gx, gy = ancla("hall", hx, hy, 1023, 1251)
    return [
        kw(cue(8, "queres", -4), "¿UN PASO MÁS?", 540, 250, 92, until=ef),
        E("sheet", ef, x=540, y=260, w=1010, h=170, seed=35, ang=1.0),
        E("ransom", ef + 2, text="EFECTO HALL", x=540, y=260, size=78, seed=7, every=1),
        E("piece", s + 4, name="hall", x=hx, y=hy, ang=0, boil=0.6),
        glow(cue(8, "imanes", -4), gx, gy, 90),
        kw(cue(8, "imanes", -2), "IMANES", 250, 1600, 66, color=NARANJA),
        kw(cue(8, "rozar", -4), "SIN ROZAR", 790, 1600, 66),
        E("piece", cue(8, "tienen", -4), name="pista_mini", x=540, y=1770, ang=-4, boil=0.8),
        E("ink", cue(8, "gaste", -6), strokes=[spline([(440, 1670), (640, 1870)], 8), spline([(640, 1670), (440, 1870)], 8)], w=16, color=YEL, dur=6),
    ]


SW_PARTES = [("sw_tapa", 135, 668), ("sw_vastago", 692, 1121), ("sw_base", 1138, 1919)]


def b9():   # Y también cambiamos los switches de teclados y mouse.
    s = STARTS[9]; sw = cue(9, "switches", -8)
    swx, swy = 290, 1180
    hx, hy = ancla("teclado", 540, 560, 578, 1113)
    mx, my = 730, 1430
    cx_, cy_ = ancla("mouse_abierto", mx, my, 530, 1028)
    s_sw = GEO["sw_tapa"][0]

    def arma(cv, f, t):
        k = ease(t / 16)
        if t >= 18:
            place(cv, P["switch"]["img"], swx, swy, 0, slap(t - 18)); return
        for n, y0, y1 in SW_PARTES:
            yc = (y0 + y1) / 2; yrel = (yc - 1027) * s_sw
            place(cv, P[n]["img"], swx, swy + yrel * (1 - 0.72 * k), 0)
    return [
        E("piece", s + 2, name="teclado", x=540, y=560, ang=-2, boil=0.8),
        E("ink", cue(9, "switches", -4), strokes=circle(hx, hy, 48, 40, seed=21), w=8, color=YEL, dur=6),
        E("ink", cue(9, "switches", 0), strokes=arrow([(hx - 10, hy + 50), (240, 820), (260, 900)], head=22), w=7, color=MARFIL, dur=6),
        fn_el(sw, arma),
        E("piece", cue(9, "mouse", -6), name="mouse_abierto", x=mx, y=my, ang=2, boil=0.8),
        glow(cue(9, "mouse", 0), cx_, cy_, 40),
        kw(cue(9, "switches", -2), "SWITCHES", 740, 1010, 84, barra=True),
    ]


def b10():  # ¿Tu joystick se mueve solo? Escribinos y lo revisamos.
    s = STARTS[10]
    fx = E("piece", s + 2, name="fixie", x=544, y=931, ang=-2, boil=0.8)
    if FIXIE_SEQ: fx["seq"] = FIXIE_SEQ
    return [
        kw(s + 2, "¿TU JOYSTICK", 540, 210, 76),
        kw(cue(10, "mueve", -4), "SE MUEVE SOLO?", 540, 310, 76, color=NARANJA),
        E("block", s, x=540, y=1000, w=820, h=820, seed=71, shape="disc", silent=True),
        fx,
        E("sheet", cue(10, "escribinos", -8), x=540, y=1440, w=900, h=200, seed=90, ang=0.8),
        E("ransom", cue(10, "escribinos", -4), text="ESCRIBINOS", x=540, y=1440, size=104, seed=6, every=2),
        E("fig", cue(10, "revisamos", -2), x=540, y=1572, text="@TECNO_FIXVA · WHATSAPP", size=30),
        E("note", cue(10, "revisamos", 0), text="y lo revisamos", x=560, y=1660, size=56, ang=-3, color=MARFIL),
    ]


FIXIE_SEQ = []


def build():
    global BEATS
    pieza("tele", "tele.png", 860)
    cargar_walk(int((TV_SCREEN[3] - TV_SCREEN[1]) * GEO["tele"][0] * 0.92))
    pieza("control", "control.png", 820)
    pieza("control_b6", "control.png", 760, seed=3)
    pieza("control_med", "control.png", 760, seed=2)
    caja = (259, 1788, 493, 1555)
    pieza("carcasa_int", "carcasa_abajo_interior.png", 680, caja=caja)
    pieza("motores", "motores.png", 680, caja=caja, edge=5)
    pieza("carcasa_sup", "carcasa_arriba.png", 680, caja=caja)
    pieza("placa", "placa_realista.png", 520)
    pieza("capuchones", "capuchones.png", 400)
    pieza("modulo", "modulo.png", 700)
    for w in (860, 500):
        pieza(f"pista_n_{w}", "pista_nueva.png", w)
        pieza(f"pista_g_{w}", "pista_gastada.png", w, caja=il.bbox(il.leer("pista_nueva.png")))
        patita_piece(f"patita_{w}", GEO[f"pista_n_{w}"][0])
    P["consola"] = base.piece_from(fg.console(), 0.62)
    pieza("soldador", "soldador.png", 960)
    pieza("hall", "hall.png", 800)
    pieza("pista_mini", "pista_gastada.png", 200, edge=6)
    pieza("teclado", "teclado.png", 960)
    pieza("mouse_abierto", "mouse_abierto.png", 620)
    pieza("switch", "switch.png", 360)
    sw = il.leer("switch_explotado.png"); x0, x1, _, _ = il.bbox(sw)
    for n, y0, y1 in SW_PARTES:
        pieza(n, "switch_explotado.png", (x1 - x0) * 360 / 1307 * 1.25, caja=(x0, x1, y0, y1), edge=6)
    P["fixie"] = base.color_piece(os.path.join(HERE, "..", "..", "pasta_vox", "fixie_pulgar.png"), 0.78) \
        if os.path.exists(os.path.join(HERE, "..", "..", "pasta_vox", "fixie_pulgar.png")) else {"img": np.zeros((2, 2, 4), np.float32)}
    FIXIE_SEQ[:] = base.fixie_seq(FIXIE_DIR, vaivenes=3)
    BEATS = [b0(), b1(), b2(), b3(), b4(), b5(), b6(), b7(), b8(), b9(), b10()]
    base.SFX.clear()
    for i, els in enumerate(BEATS):
        for j, el in enumerate(els): el["id"] = j
        add_sfx_for(els)
        for el in els:
            if el.get("kwpop"): base.sfx("pop", el["at"], 0.35)
        if TRANS.get(i) == "whip": base.sfx("whoosh", STARTS[i] - 2, 0.7)
    base.sfx("glitch", cue(6, "salta", -4), 0.5)
    base.sfx("glitch", cue(6, "cree", -6), 0.35)
    base.sfx("click", cue(9, "mouse", 0), 0.8)
    base.sfx("click", cue(9, "switches", 10), 0.6)


def setup():
    build()


PAPER = SPECKS = None
_CACHE = {}


def render_beat(bi, sf):
    cv = np.empty((H, W, 3), np.float32); cv[:] = TINTA
    for el in BEATS[bi]: draw_el(el, cv, sf, bi)
    # cámara que empuja despacio
    p = (sf - STARTS[bi]) / max(1, ENDS[bi] - STARTS[bi])
    z = 1 + 0.035 * ease(p)
    if TRANS.get(bi) == "punch" and sf < STARTS[bi] + 6: z += 0.07 * (1 - (sf - STARTS[bi]) / 6)
    if z > 1.0005:
        M = cv2.getRotationMatrix2D((W / 2, H * 0.52), 0, z)
        cv = cv2.warpAffine(cv, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv


def frame(f):
    global PAPER, SPECKS
    if PAPER is None:
        PAPER = make_paper(); SPECKS = [make_specks(s) for s in (1, 2, 3)]
    sf = (f // 2) * 2
    bi = max(i for i in range(len(BEATS)) if STARTS[i] <= sf)
    cv = render_beat(bi, sf)
    k = sf - STARTS[bi]
    if TRANS.get(bi) == "whip" and k < 8 and bi > 0:
        prev = render_beat(bi - 1, STARTS[bi] - 2)
        off = int(W * ease_out((k + 2) / 8))
        out = np.empty_like(cv)
        out[:, :W - off] = prev[:, off:]
        out[:, W - off:] = cv[:, :off]
        bl = int(70 * math.sin(math.pi * (k + 2) / 10)) + 1
        cv = cv2.blur(out, (bl, 1)) if bl > 2 else out
    cv *= PAPER[..., None] * 0.6 + 0.4
    cv *= SPECKS[(f // 8) % 3][..., None] * 0.25 + 0.75
    return np.clip(cv, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    import sys
    setup()
    tiles = [cv2.resize(cv2.cvtColor(frame(int(x)), cv2.COLOR_RGB2BGR), (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[1].split(",")]
    for t, x in zip(tiles, sys.argv[1].split(",")): cv2.putText(t, x, (8, 630), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    while len(tiles) % 4: tiles.append(np.full_like(tiles[0], 255))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]))
