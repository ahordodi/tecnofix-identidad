"""TECNOFIX · Navidad: la Play nueva no va adentro del mueble. Collage con fondo que cambia de color en cada escena,
guirnalda de luces, cámara que entra al mueble y aire en azul (entra) y naranja (sale).
  ESCENA=navidadscene python3 render.py   ·   python3 navidadscene.py 10,200 hoja.png"""
import os, math, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, cv2
import lib
from lib import *
import figures as fg
import ilustraciones as il
import scene as base
from scene import E, P, draw_el, add_sfx_for, circle, arrow, cue, STARTS, ENDS, DUR

SFX = base.SFX; BEATS = []
C = lambda *v: tuple(float(x) for x in v)
TINTA, MARFIL, NARANJA = C(20, 44, 58), C(247, 244, 237), C(240, 138, 37)
AZUL, ROJO, PARED, PISO = C(104, 186, 216), C(214, 62, 46), C(214, 226, 226), C(196, 160, 122)
MADERA, MADERA_O = C(184, 128, 84), C(112, 74, 52)
FONDO = [PARED, PARED, TINTA, C(239, 233, 220), NARANJA, PARED, TINTA, TINTA]
lib.RANSOM_STYLES[:] = [("serifb", BEIGE, INK), ("anton", YEL, INK), ("serifb", PAPERW, np.array(ROJO, np.float32)), ("elite", BEIGE, INK), ("anton", INK, PAPERW)]
TRANS = {2: "whip", 3: "whip", 4: "punch", 5: "whip", 6: "whip", 7: "punch"}
from raiz import RAIZ
FOTOS = os.environ.get("FOTOS", os.path.join(RAIZ, "TECNOFIX_R05/09_Publicaciones/REEL_limpieza_ps3/fotos"))
FIXIE = os.environ.get("FIXIE_DIR", os.path.join(HERE, "..", "fixie"))
GEO = {}


def pieza(nombre, archivo, ancho, edge=9, seed=1):
    im = il.leer(archivo) if isinstance(archivo, str) else archivo
    x0, x1, y0, y1 = il.bbox(im); s = ancho / (x1 - x0)
    P[nombre] = base.color_piece(np.ascontiguousarray(im[y0:y1, x0:x1]), s, edge=edge, seed=seed)
    GEO[nombre] = (s, x1 - x0, y1 - y0, x0, y0)


def ancla(nombre, cx, cy, px, py):
    s, bw, bh, x0, y0 = GEO[nombre]
    return cx + (px - x0 - bw / 2) * s, cy + (py - y0 - bh / 2) * s


def fn_el(at, fn, until=None, **k):
    el = E("func", at, fn=fn, **k)
    if until: el["until"] = until
    return el


def kw(at, text, x, y, size=84, color=TINTA, ang=0.0, until=None, barra=False):
    img = text_img(text, "serifb", size, tuple(color), 0, False)

    def fn(cv, f, t):
        bx, by, br = boil(("kw", text, at), f, 1.2)
        if barra:
            w = img.shape[1] - 12; k = min(1, (t + 2) / 8); x0 = x - w / 2 - 14
            cv2.rectangle(cv, (int(x0), int(y + size * .28)), (int(x0 + (w + 28) * k), int(y + size * .62)), NARANJA, -1)
        place(cv, img, x + bx, y + by, ang + br, slap(t))
    return fn_el(at, fn, until, kwpop=True, ty=y)


# ------------------------------------------------------------------ guirnalda de luces (arriba, en todas las escenas)
def guirnalda(cv, f, y0=26, caida=86):
    pts = []
    for tramo in range(3):
        for i in range(13):
            u = i / 12; pts.append((tramo * 390 - 45 + 390 * u, y0 + caida * 4 * u * (1 - u)))
    cable = (38, 62, 58) if cv[4, 540].mean() > 120 else (120, 146, 150)
    cv2.polylines(cv, [np.array(pts, np.int32)], False, cable, 6, cv2.LINE_AA)
    cols = [NARANJA, ROJO, MARFIL, AZUL]
    for j, k in enumerate(range(2, len(pts), 4)):
        x, y = pts[k]; on = (f // 12 + j) % 2 == 0; col = cols[j % 4]
        if on:
            x0, x1, a0, a1 = max(0, int(x - 62)), min(W, int(x + 62)), max(0, int(y - 34)), int(y + 90)
            yy, xx = np.mgrid[a0:a1, x0:x1]; g = np.clip(1 - np.hypot(xx - x, yy - (y + 28)) / 60, 0, 1)[..., None] ** 1.6 * .65
            cv[a0:a1, x0:x1] = cv[a0:a1, x0:x1] * (1 - g) + np.array(col, np.float32) * g
        c = col if on else tuple(v * .55 for v in col)
        cv2.rectangle(cv, (int(x - 9), int(y - 2)), (int(x + 9), int(y + 12)), (38, 62, 58), -1)
        cv2.ellipse(cv, (int(x), int(y + 30)), (16, 23), 0, 0, 360, c, -1, cv2.LINE_AA)
        cv2.ellipse(cv, (int(x), int(y + 30)), (16, 23), 0, 0, 360, TINTA, 3, cv2.LINE_AA)


# ------------------------------------------------------------------ mueble (dibujo del usuario) con cámara
NX0, NX1, NY0, NY1 = 781, 1269, 1347, 1517      # hueco del mueble en tele.png (2048)
PANT = (460, 562, 1589, 1204)                     # pantalla
MU = {}


def preparar_mueble():
    im = il.leer("tele.png"); k = 2
    big = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    rgb = np.ascontiguousarray(big[..., 2::-1]); a = big[..., 3]
    q = lambda *p: np.array(p, np.int32) * k
    OSC, FON, PIS, LAT = (18, 28, 52), (110, 73, 52), (160, 108, 72), (146, 98, 66)
    cv2.rectangle(rgb, (NX0 * k, NY0 * k), (NX1 * k, NY1 * k), FON, -1)
    fx0, fx1, fy1 = NX0 + 24, NX1 - 24, NY1 - 30
    cv2.fillPoly(rgb, [q((NX0, NY1), (fx0, fy1), (fx1, fy1), (NX1, NY1))], PIS)
    cv2.fillPoly(rgb, [q((NX0, NY0), (fx0, NY0), (fx0, fy1), (NX0, NY1))], LAT)
    cv2.fillPoly(rgb, [q((NX1, NY0), (fx1, NY0), (fx1, fy1), (NX1, NY1))], LAT)
    for p in (((fx0, NY0), (fx0, fy1)), ((fx1, NY0), (fx1, fy1)), ((fx0, fy1), (fx1, fy1)), ((NX0, NY1), (fx0, fy1)), ((NX1, NY1), (fx1, fy1))):
        cv2.line(rgb, tuple(q(*p)[0]), tuple(q(*p)[1]), OSC, 9, cv2.LINE_AA)
    cv2.rectangle(rgb, (NX0 * k, NY0 * k), (NX1 * k, NY1 * k), OSC, 10, cv2.LINE_AA)
    MU["img"] = np.dstack([rgb, a]); MU["k"] = k
    MU["chico"] = cv2.resize(MU["img"], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)


def capa(cv, img, M):
    o = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
    a = o[..., 3:] / 255; cv[:] = cv * (1 - a) + o[..., :3] * a


def habitacion(cv, f, z, fx, fy, sy, ps5=None, calor=0.0, texto=None):
    """z = escala; (fx, fy) punto de tele.png que queda en (540, sy)."""
    X = lambda x: 540 + (x - fx) * z
    Y = lambda y: sy + (y - fy) * z
    piso = int(Y(1560)); cv[max(0, piso):] = np.array(PISO, np.float32)
    if 0 < piso < H:
        cv2.rectangle(cv, (0, piso - 16), (W, piso), MARFIL, -1); cv2.line(cv, (0, piso), (W, piso), TINTA, 5)
    for i in range(1, 7):
        y = int(piso + 22 * z * i * (1 + i * .55))
        if 0 < y < H: cv2.line(cv, (0, y), (W, y), (168, 132, 98), 4)
    cv2.ellipse(cv, (int(X(1022)), int(Y(1634))), (int(700 * z), int(26 * z)), 0, 0, 360, (150, 116, 86), -1, cv2.LINE_AA)
    k = 1 if z < 1 else MU["k"]; img = MU["chico"] if z < 1 else MU["img"]
    capa(cv, img, np.array([[z / k, 0, 540 - fx * z], [0, z / k, sy - fy * z]], np.float32))
    # pantalla encendida
    x0, y0, x1, y1 = [int(v) for v in (X(PANT[0]), Y(PANT[1]), X(PANT[2]), Y(PANT[3]))]
    cx0, cx1, cy0, cy1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if cy1 > cy0:
        g = np.linspace(0, 1, cy1 - cy0, dtype=np.float32)[:, None, None]
        cv[cy0:cy1, cx0:cx1] = np.array([24, 58, 80], np.float32) * (1 - g) + np.array([46, 92, 110], np.float32) * g
        if z < 1: juego(cv[cy0:cy1, cx0:cx1], f)
    if texto: texto(cv, f)
    if calor > 0:                                   # el hueco se pone al rojo
        a0, a1, b0, b1 = max(0, int(X(NX0))), min(W, int(X(NX1))), int(Y(NY0)), int(Y(NY1))
        p = calor * (.55 + .12 * math.sin(f / 4)); cv[b0:b1, a0:a1] = cv[b0:b1, a0:a1] * (1 - p) + np.array([255, 96, 24], np.float32) * p
    regalo(cv, X, Y, z, 'atras')
    if not ps5 or ps5[1] < 1500: regalo(cv, X, Y, z, 'frente')
    if ps5:
        px, py, s, ang = ps5; n = "ps5_cerca" if s * z > .30 else "ps5_lejos"
        place(cv, P[n]["img"], X(px), Y(py), ang, s * z / GEO[n][0])
        if ps5[1] >= 1500: regalo(cv, X, Y, z, 'frente')
    return X, Y


def regalo(cv, X, Y, z, parte):
    q = lambda *p: np.array([(X(a), Y(b)) for a, b in p], np.int32); g = max(4, int(9 * z)); RO, RC = (190, 48, 40), (214, 74, 58)
    if parte == "atras":
        cv2.fillPoly(cv, [q((640, 1700), (1404, 1700), (1444, 1770), (600, 1770))], (112, 28, 26), cv2.LINE_AA); cv2.polylines(cv, [q((640, 1700), (1404, 1700), (1444, 1770), (600, 1770))], True, TINTA, g, cv2.LINE_AA)
        return
    cv2.fillPoly(cv, [q((600, 1770), (1444, 1770), (1420, 2010), (624, 2010))], RO, cv2.LINE_AA)
    for i in range(9): cv2.fillPoly(cv, [q((620 + i * 94, 1770), (655 + i * 94, 1770), (650 + i * 92, 2010), (618 + i * 92, 2010))], RC, cv2.LINE_AA)
    cv2.fillPoly(cv, [q((970, 1770), (1074, 1770), (1070, 2010), (974, 2010))], MARFIL, cv2.LINE_AA); cv2.polylines(cv, [q((970, 1770), (1074, 1770), (1070, 2010), (974, 2010))], True, TINTA, g, cv2.LINE_AA)
    cv2.polylines(cv, [q((600, 1770), (1444, 1770), (1420, 2010), (624, 2010))], True, TINTA, g, cv2.LINE_AA)
    for l in (-1, 1):
        m = spline([(1022, 1800), (1022 + l * 70, 1735), (1022 + l * 165, 1745), (1022 + l * 150, 1835), (1022, 1800)], 14)
        cv2.fillPoly(cv, [q(*m)], NARANJA, cv2.LINE_AA); cv2.polylines(cv, [q(*m)], True, TINTA, g, cv2.LINE_AA)
    cv2.circle(cv, (int(X(1022)), int(Y(1800))), int(34 * z), NARANJA, -1, cv2.LINE_AA); cv2.circle(cv, (int(X(1022)), int(Y(1800))), int(34 * z), TINTA, g, cv2.LINE_AA)


def juego(scr, f):
    h, w = scr.shape[:2]; su = int(h * .8); scr[su:] = np.array([196, 104, 40], np.float32)
    cv2.line(scr, (0, su), (w, su), MARFIL, 4)
    for k in range(5):
        px = int((k * 211 - f * 3) % (w + 120)) - 60; py = int(h * (.2 + .1 * (k % 3)))
        cv2.rectangle(scr, (px, py), (px + 60, py + 16), (96, 140, 156), -1); cv2.rectangle(scr, (px + 14, py - 12), (px + 44, py), (96, 140, 156), -1)
    for k in range(4):
        px = int((k * 260 + 120 - f * 6) % (w + 80)) - 40; r = 17
        cv2.ellipse(scr, (px, su - 120 + int(8 * math.sin(f / 5 + k))), (max(3, int(r * abs(math.cos(f / 6 + k)))), r), 0, 0, 360, NARANJA, -1, cv2.LINE_AA)
    x = int(w * .3); salto = abs(math.sin(f / 11)) * 120; y = int(su - 34 - salto)
    cv2.rectangle(scr, (x - 32, y - 32), (x + 32, y + 32), MARFIL, -1); cv2.rectangle(scr, (x - 32, y - 32), (x + 32, y + 32), TINTA, 5)
    cv2.rectangle(scr, (x + 2, y - 14), (x + 9, y + 6), TINTA, -1); cv2.rectangle(scr, (x + 17, y - 14), (x + 24, y + 6), TINTA, -1)


HUECO = (1025, 1436, 362 / 1696, 0)               # Play de 39 cm contra una tele de 55": 362 px del dibujo


def b0():   # Ojo: la Play nueva no va adentro del mueble de la tele.
    ent = cue(0, "adentro", -8); mu = cue(0, "mueble", -4)

    def sala(cv, f, t):
        k = ease((f - ent) / 14); u = ease((f - mu) / 16)
        z = .72 + .20 * u; px, py, s, _ = HUECO
        fl = 5 * math.sin(f / 6) * (1 - k)
        ps5 = (px, 1680 + fl + (py - 1680) * k, (.41 + (s - .41) * k), -4 * (1 - k))
        habitacion(cv, f, z, 1022, 1436, 1300 + 50 * u, ps5)
    return [fn_el(0, sala),
            E("sheet", 0, x=540, y=330, w=940, h=270, seed=31, ang=-1.0, slap=False),
            E("ransom", -14, text="NO LA PONGAS", x=540, y=275, size=104, seed=5, every=1),
            E("ransom", 2, text="AHÍ", x=540, y=400, size=116, seed=8, every=2),
            E("ink", mu + 14, strokes=[spline([(330, 1235), (750, 1465)], 8), spline([(750, 1235), (330, 1465)], 8)], w=26, color=ROJO, dur=7)]


def b1():   # Queda linda, sí. Pero ahí adentro se cocina.
    s = STARTS[1]; pe = cue(1, "pero", -4); co = cue(1, "cocina", -6)
    lin = text_img("QUEDA LINDA, SÍ", "serifb", 92, MARFIL, 0, False); per = text_img("PERO AHÍ ADENTRO…", "serifb", 80, NARANJA, 0, False)

    def sala(cv, f, t):
        u = ease(t / 10); z = .92 + 1.0 * u; cal = max(0, min(1, (f - pe) / 24))
        def txt(cv, f):
            if t >= 6: place(cv, lin if f < pe else per, 540, 330, 0, slap(t - 6 if f < pe else f - pe))
        px, py, sc, _ = HUECO; tie = (1.5 * math.sin(f * 1.9) if f > co else 0)
        X, Y = habitacion(cv, f, z, 1022, 1436, 1350 + (1010 - 1350) * u, (px + tie, py, sc, 0), cal, txt)
        if cal > 0:
            for i in range(7):       # olitas de calor saliendo del hueco
                q = ((f * 1.6 + i * 31) % 120) / 120; x = 130 + i * 137; y = 890 - q * 330
                pts = [(x + 15 * math.sin(j / 2.2 + f / 5 + i), y - j * 11) for j in range(12)]
                if q < .85 and cal > .3: cv2.polylines(cv, [np.array(pts, np.int32)], False, NARANJA if i % 2 else ROJO, 11, cv2.LINE_AA)
    chispa = sum([[spline([(x - 34, y), (x + 34, y)], 4), spline([(x, y - 34), (x, y + 34)], 4)] for x, y in ((130, 250), (950, 260), (170, 450), (910, 460))], [])
    return [fn_el(s, sala),
            E("ink", s + 14, strokes=chispa, w=10, color=NARANJA, dur=8, until=pe),
            E("sheet", co - 2, x=540, y=1500, w=900, h=230, seed=33, ang=1.0),
            E("ransom", co, text="SE COCINA", x=540, y=1500, size=150, seed=4, every=1)]


# ------------------------------------------------------------------ aire
def corriente(cv, f, t, caminos, color, vel=.017, n=5, grosor=17):
    """Flechas de aire que recorren cada camino (spline)."""
    for c, cam in enumerate(caminos):
        p = np.array(cam); L = len(p)
        for i in range(n):
            q = (t * vel + i / n + c * .13) % 1.0
            if t * vel < i / n * .55: continue
            a = int(q * (L - 1)); b = max(0, a - int(L * .14))
            if a - b < 2: continue
            seg = p[b:a + 1].astype(np.int32); cv2.polylines(cv, [seg], False, color, grosor, cv2.LINE_AA)
            d = p[a] - p[b]; d = d / (np.linalg.norm(d) + 1e-6); m = np.array([-d[1], d[0]]); tip = p[a] + d * 26
            cv2.fillPoly(cv, [np.array([tip, p[a] + m * 25 - d * 8, p[a] - m * 25 - d * 8], np.int32)], color, cv2.LINE_AA)


def cam(*pts): return spline(list(pts), 40)


_r = np.random.default_rng(4); DISCO = np.array([(540 + (500 + _r.normal(0, 5)) * math.cos(a), 900 + (500 + _r.normal(0, 5)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 90)], np.int32)


def b2():   # La consola toma aire fresco y tira aire caliente. Si está encerrada, vuelve a respirar su propio calor.
    s = STARTS[2]; fr = cue(2, "toma", -8); ca = cue(2, "tira", -4); en = cue(2, "encerrada", -8); re_ = cue(2, "vuelve", -4)
    cy = 900; T_ = lambda x, y: ancla("ps5_cerca", 540, cy, x, y)
    boca = [T_(x, 1010) for x in (1080, 1330, 1560)]; atras = [T_(x, 720) for x in (700, 1020, 1360)]
    entra = [cam((bx - 150 + i * 60, 1500), (bx - 90 + i * 40, 1270), (bx, by + 40)) for i, (bx, by) in enumerate(boca)]
    sale = [cam((x, y), (x - 40 + i * 40, 510), (x - 110 + i * 110, 350)) for i, (x, y) in enumerate(atras)]
    vuelta = [cam((720, 660), (840, 500), (972, 640), (978, 1080), (850, 1240), boca[2]), cam((380, 660), (240, 500), (106, 640), (104, 1080), (300, 1240), boca[0]),
              cam((540, 650), (500, 520), (300, 490), (170, 600), (160, 1140), (420, 1290), boca[1])]

    def detras(cv, f, t):
        if f < en: cv2.fillPoly(cv, [DISCO], (36, 72, 92), cv2.LINE_AA)
        if f >= en:
            k = slap(f - en)
            if k:
                cv2.rectangle(cv, (58, 410), (1022, 1360), MADERA_O, -1)
                p = min(.6, max(0, (f - re_) / 60)); cv[410:1360, 58:1022] = cv[410:1360, 58:1022] * (1 - p) + np.array([226, 78, 26], np.float32) * p
        if ca <= f < en: corriente(cv, f, f - ca, sale, NARANJA, n=3, grosor=21)
    def delante(cv, f, t):
        if fr <= f < en: corriente(cv, f, f - fr, entra, AZUL, n=3, grosor=21)
        if f >= en:
            for g, c in ((56, TINTA), (44, MADERA)): cv2.rectangle(cv, (58, 410), (1022, 1360), c, g)
        if f >= re_ - 6: corriente(cv, f, f - re_ + 6, vuelta, NARANJA, vel=.02, n=5)
    return [fn_el(s, detras), E("piece", s + 2, name="ps5_cerca", x=540, y=cy, ang=0, boil=.6), fn_el(s, delante),
            kw(cue(2, "aire", -4), "ENTRA AIRE FRESCO", 540, 1590, 84, AZUL, until=en),
            kw(cue(2, "caliente", -4), "SALE AIRE CALIENTE", 540, 270, 84, NARANJA, until=en),
            kw(en, "SI ESTÁ ENCERRADA", 540, 280, 78, MARFIL, barra=True),
            E("sheet", cue(2, "propio", -12), x=540, y=1530, w=960, h=280, seed=35, ang=-1),
            E("ransom", cue(2, "propio", -10), text="RESPIRA SU", x=540, y=1400, size=96, seed=7, every=1),
            E("ransom", cue(2, "propio", 2), text="PROPIO CALOR", x=540, y=1595, size=96, seed=9, every=1)]


def b3():   # Entonces el ventilador se acelera, hace más ruido y junta más polvo.
    s = STARTS[3]; ac = cue(3, "acelera", -4); ru = cue(3, "ruido", -6); po = cue(3, "polvo", -6); cx, cy = 540, 900

    def giro(f):
        t = f - s; a = 5 * t
        if f > ac: a += .55 * min(f - ac, 40) ** 2 + 44 * max(0, f - ac - 40)
        return -a
    def fan(cv, f, t):
        vib = (0, 0) if f < ru else (5 * math.sin(f * 2.3), 4 * math.cos(f * 1.7)); k = slap(t)
        place(cv, P["fan"]["img"], cx + vib[0], cy + vib[1], 0, k)
        dx, dy = GEO["fan"]; vel = abs(giro(f) - giro(f - 2)); x, y = cx + dx + vib[0], cy + dy + vib[1]
        if vel < 26: place(cv, ASPAS[0], x, y, giro(f), k)
        else: place(cv, ASPAS[1], x, y, giro(f), k)
    def ruido(cv, f, t):
        for lado in (-1, 1):
            for i in range(2):
                if (f // 4 + i) % 3 == 2: continue
                cv2.ellipse(cv, (int(cx + lado * (405 + i * 42)), cy), (50 + i * 16, 150 + i * 64), 0, -62 if lado > 0 else 118, 62 if lado > 0 else 242, ROJO if i % 2 else NARANJA, 15, cv2.LINE_AA)
    r = np.random.default_rng(5); n = 150; ang = r.uniform(0, 2 * math.pi, n); r0 = r.uniform(560, 900, n); r1 = r.uniform(60, 360, n); t0 = r.uniform(0, 30, n); z = r.uniform(5, 15, n)
    def polvo(cv, f, t):
        for i in range(n):
            k = ease((t - t0[i]) / 20)
            if k <= 0: continue
            rr = r0[i] + (r1[i] - r0[i]) * k; a = ang[i] + 1.2 * k
            c = [(112, 98, 84), (142, 126, 108), (88, 78, 70)][i % 3]
            cv2.ellipse(cv, (int(cx + rr * math.cos(a)), int(cy + rr * math.sin(a))), (int(z[i] * 1.5), int(z[i])), ang[i] * 57, 0, 360, c, -1, cv2.LINE_AA)
    return [fn_el(s, fan), fn_el(ru, ruido), fn_el(po, polvo),
            kw(ac, "SE ACELERA", 540, 270, 126, TINTA, barra=True),
            kw(ru, "+ RUIDO", 290, 1400, 118, ROJO, ang=3), kw(po, "+ POLVO", 740, 1610, 118, C(104, 84, 66), ang=-3)]


def b4():   # Y con el calor del Chaco en diciembre, peor.
    s = STARTS[4]; ch = cue(4, "chaco", -6); pe = cue(4, "peor", -5)

    def sol(cv, f, t):
        for i in range(16):
            a = i * math.pi / 8 + f / 70; b = .115
            cv2.fillPoly(cv, [np.array([(540, 900), (540 + 1700 * math.cos(a - b), 900 + 1700 * math.sin(a - b)), (540 + 1700 * math.cos(a + b), 900 + 1700 * math.sin(a + b))], np.int32)], (250, 168, 70), cv2.LINE_AA)
        cv2.circle(cv, (540, 900), int(430 + 10 * math.sin(f / 5)), (255, 206, 96), -1, cv2.LINE_AA)
    def termo(cv, f, t):
        i = int(min(1, t / max(8, pe - s)) * (len(TERMO) - 1)); tr = 4 * math.sin(f * 2.2) if f > pe else 0
        place(cv, TERMO[i], 235 + tr, 1000, -4, slap(t))
    def fixie(cv, f, t):
        place(cv, FX7[(t // 2) % len(FX7)], 700, 1000, 0, slap(t))
        for i in range(4):           # gotas de sudor
            q = ((f * 1.3 + i * 23) % 60) / 60; lado = -1 if i % 2 else 1
            x, y = 700 + lado * (170 + 60 * q), 600 + (i // 2) * 60 + 170 * q * q
            cv2.circle(cv, (int(x), int(y)), 14, AZUL, -1, cv2.LINE_AA); cv2.fillPoly(cv, [np.array([(x - 12, y - 6), (x + 12, y - 6), (x, y - 32)], np.int32)], AZUL, cv2.LINE_AA)
    return [fn_el(s, sol), fn_el(s + 2, termo, slapme=True), fn_el(s + 4, fixie, slapme=True),
            E("sheet", ch - 2, x=540, y=335, w=880, h=290, seed=41, ang=-1), E("ransom", ch, text="CHACO", x=540, y=275, size=118, seed=3, every=1), E("ransom", cue(4, "diciembre", -6), text="DICIEMBRE", x=540, y=405, size=108, seed=4, every=1),
            E("sheet", pe - 1, x=540, y=1580, w=640, h=230, seed=42, ang=1.5), E("ransom", pe, text="PEOR", x=540, y=1580, size=180, seed=6, every=1)]


def b5():   # Ponela en un lugar abierto, con diez centímetros libres atrás. Nunca sobre la alfombra o la cama.
    s = STARTS[5]; di = cue(5, "diez", -6); at = cue(5, "atras", -4); nu = cue(5, "nunca", -6); al = cue(5, "alfombra", -5); ca = cue(5, "o", -3)
    cy = 1030; arriba = ancla("ps5_cerca", 540, cy, 1020, 690)[1]; pared = 560

    def mesa(cv, f, t):
        atras_ = cv.copy()
        cv2.fillPoly(cv, [np.array([(90, pared), (990, pared), (1140, 1400), (-60, 1400)], np.int32)], MADERA, cv2.LINE_AA)
        for i in range(1, 6):
            y = int(pared + (1400 - pared) * (i / 6) ** 1.25); cv2.line(cv, (0, y), (W, y), (164, 110, 70), 4)
        mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [np.array([(0, pared), (90, pared), (-60, 1400), (0, 1400)], np.int32), np.array([(W, pared), (990, pared), (1140, 1400), (W, 1400)], np.int32)], 1); cv[mk > 0] = atras_[mk > 0]
        cv2.rectangle(cv, (0, 1400), (W, 1470), (146, 96, 62), -1); cv2.line(cv, (0, 1400), (W, 1400), TINTA, 7); cv2.line(cv, (0, 1470), (W, 1470), TINTA, 7)
        cv2.rectangle(cv, (0, pared - 22), (W, pared), MARFIL, -1); cv2.line(cv, (0, pared), (W, pared), TINTA, 6)
        cv2.ellipse(cv, (548, cy + 176), (430, 34), 0, 0, 360, (128, 84, 54), -1, cv2.LINE_AA)
    def tejido(cv, f, t):            # alfombra peluda
        r = np.random.default_rng(3); cv[470:1480] = np.array(PISO, np.float32) * .9
        cv2.rectangle(cv, (40, 580), (1040, 1380), (164, 52, 44), -1); cv2.rectangle(cv, (90, 630), (990, 1330), MARFIL, 12); cv2.rectangle(cv, (120, 660), (960, 1300), (196, 84, 60), -1)
        for i in range(2600):
            x, y = int(r.integers(34, 1046)), int(r.integers(574, 1386)); d = int(r.integers(-9, 10)); c = [(142, 42, 36), (214, 104, 78), (180, 62, 50)][i % 3]
            cv2.line(cv, (x, y), (x + d, y - 22), c, 4, cv2.LINE_AA)
        for x in range(46, 1040, 26): cv2.line(cv, (x, 1380), (x + int(5 * math.sin(x)), 1426), MARFIL, 9, cv2.LINE_AA)
    def pelos(cv, f, t):             # los pelos tapan la parte de abajo de la consola
        r = np.random.default_rng(8)
        for i in range(420):
            x = int(r.integers(120, 960)); y = 1172 + int(r.integers(-6, 30)); c = [(142, 42, 36), (214, 104, 78), (180, 62, 50)][i % 3]
            cv2.line(cv, (x, y), (x + int(r.integers(-10, 11)), y - int(r.integers(30, 66))), c, 6, cv2.LINE_AA)
    def cama(cv, f, t):
        cv[470:1480] = np.array(PARED, np.float32) * .94
        cv2.rectangle(cv, (60, 540), (1020, 860), (146, 96, 62), -1); cv2.rectangle(cv, (60, 540), (1020, 860), TINTA, 8)
        for x in (300, 780):
            cv2.ellipse(cv, (x, 780), (200, 84), 0, 0, 360, MARFIL, -1, cv2.LINE_AA); cv2.ellipse(cv, (x, 780), (200, 84), 0, 0, 360, TINTA, 7, cv2.LINE_AA)
        pts = [(20, 850)] + [(20 + i * 104, 850 + 16 * math.sin(i * 1.7)) for i in range(11)] + [(1060, 1440), (20, 1440)]
        cv2.fillPoly(cv, [np.array(pts, np.int32)], (112, 160, 184), cv2.LINE_AA); cv2.polylines(cv, [np.array(pts, np.int32)], True, TINTA, 8, cv2.LINE_AA)
        for i in range(5): cv2.polylines(cv, [np.array(spline([(80 + i * 220, 910), (110 + i * 215, 1120), (70 + i * 225, 1410)], 20), np.int32)], False, (86, 130, 154), 7, cv2.LINE_AA)
    def colcha(cv, f, t):
        pts = [(90, 1220)] + [tuple(p) for p in spline([(90, 1160), (300, 1125), (540, 1172), (800, 1122), (1000, 1160)], 16)] + [(1000, 1220), (540, 1250)]
        cv2.fillPoly(cv, [np.array(pts, np.int32)], (132, 178, 200), cv2.LINE_AA); cv2.polylines(cv, [np.array(pts[1:-2], np.int32)], False, TINTA, 7, cv2.LINE_AA)
    def flecha(cv, f, t):
        k = ease_out(t / 8); a, b = pared + 12, arriba - 6; m = (a + b) / 2
        for x in (300, 780):
            y0, y1 = int(m - (m - a) * k), int(m + (b - m) * k); cv2.line(cv, (x, y0 + 18), (x, y1 - 18), ROJO, 13, cv2.LINE_AA)
            cv2.fillPoly(cv, [np.array([(x, y0), (x - 24, y0 + 32), (x + 24, y0 + 32)], np.int32)], ROJO, cv2.LINE_AA); cv2.fillPoly(cv, [np.array([(x, y1), (x - 24, y1 - 32), (x + 24, y1 - 32)], np.int32)], ROJO, cv2.LINE_AA)
    X_ = [spline([(250, 770), (830, 1250)], 8), spline([(830, 770), (250, 1250)], 8)]
    return [fn_el(s, mesa, al), fn_el(al, tejido, ca), fn_el(ca, cama),
            E("piece", s + 2, name="ps5_cerca", x=540, y=cy, boil=.5, until=al),
            fn_el(nu, lambda cv, f, t: None),
            E("piece", al, name="ps5_media", x=540, y=1020, ang=-1, boil=.5, until=ca), fn_el(al, pelos, ca),
            E("piece", ca, name="ps5_media", x=540, y=1030, ang=4, boil=.5), fn_el(ca, colcha),
            kw(s + 8, "LUGAR ABIERTO", 540, 330, 116, TINTA, barra=True, until=nu),
            fn_el(di, flecha, nu), kw(di, "10 CM", 540, (pared + arriba) / 2, 92, ROJO, until=nu),
            kw(at, "LIBRES ATRÁS", 540, 1590, 108, TINTA, until=nu),
            kw(nu, "NUNCA SOBRE", 540, 320, 120, ROJO),
            E("sheet", al, x=540, y=1580, w=900, h=210, seed=51, ang=-1, until=ca), E("ransom", al + 1, text="LA ALFOMBRA", x=540, y=1580, size=112, seed=4, every=1, until=ca),
            E("sheet", ca, x=540, y=1580, w=700, h=210, seed=52, ang=1), E("ransom", ca + 1, text="LA CAMA", x=540, y=1580, size=130, seed=5, every=1),
            E("ink", al + 5, strokes=X_, w=26, color=ROJO, dur=6, until=ca), E("ink", ca + 5, strokes=X_, w=26, color=ROJO, dur=6)]


def b6():   # ¿Y la consola vieja? Si se apaga o hace ruido, no la tires. Escribinos y la revisamos.
    s = STARTS[6]; ap = cue(6, "apaga", -8); no = cue(6, "no", -5); es = cue(6, "escribinos", -6)
    return [kw(s + 1, "¿Y LA VIEJA?", 540, 270, 112, MARFIL, barra=True, until=no),
            E("piece", s + 2, name="foto1", x=540, y=880, ang=-2, boil=.7),
            E("piece", ap, name="foto2", x=556, y=895, ang=2.5, boil=.7),
            kw(ap + 2, "¿SE APAGA?", 290, 1520, 70, NARANJA, until=es), kw(cue(6, "ruido", -5), "¿HACE RUIDO?", 780, 1520, 70, NARANJA, until=es),
            E("sheet", no - 1, x=540, y=285, w=920, h=210, seed=61, ang=-1), E("ransom", no, text="NO LA TIRES", x=540, y=285, size=118, seed=6, every=1),
            E("sheet", es, x=540, y=1520, w=940, h=230, seed=62, ang=1), E("ransom", es + 1, text="ESCRIBINOS", x=540, y=1520, size=122, seed=9, every=1),
            E("fig", cue(6, "revisamos", -4), x=540, y=1680, text="@TECNO_FIXVA · WHATSAPP", size=36)]


def b7():   # ¡Feliz Navidad, de parte de TECNOFIX!
    s = STARTS[7]; te = cue(7, "tecnofix", -5)

    def fuegos(cv, f, t):
        for i, (x, y, d, c) in enumerate(((190, 640, 0, NARANJA), (900, 600, 8, ROJO), (150, 1180, 18, AZUL), (940, 1150, 26, MARFIL), (540, 560, 34, NARANJA))):
            q = ((t - d) % 48) / 26
            if t < d or q > 1.35: continue
            for j in range(14):
                a = j * math.pi / 7; r1 = 215 * ease_out(min(1, q)); r0 = 215 * max(0, q - .45)
                if r1 > r0: cv2.line(cv, (int(x + r0 * math.cos(a)), int(y + r0 * math.sin(a))), (int(x + r1 * math.cos(a)), int(y + r1 * math.sin(a))), c, 9, cv2.LINE_AA)
    def fixie(cv, f, t): place(cv, FX6[(t // 2) % len(FX6)], 540, 1000, 0, slap(t))
    return [fn_el(s, fuegos), E("block", s, x=540, y=1030, w=760, h=760, seed=71, shape="disc", silent=True), fn_el(s + 2, fixie, slapme=True),
            E("sheet", s, x=540, y=340, w=960, h=310, seed=72, ang=-1),
            E("ransom", s + 1, text="¡FELIZ", x=540, y=275, size=120, seed=5, every=1), E("ransom", s + 7, text="NAVIDAD!", x=540, y=415, size=134, seed=3, every=1),
            kw(te, "TECNOFIX", 540, 1560, 120, MARFIL, barra=True), E("fig", te + 4, x=540, y=1690, text="@TECNO_FIXVA · WHATSAPP", size=36)]


# ------------------------------------------------------------------ Fixie con gorro (la aleta naranja siempre se ve)
def gorro_img():
    g = np.zeros((420, 460, 4), np.uint8); s = lambda p: np.array(p, np.int32)
    cuerpo = [tuple(p) for p in spline([(60, 330), (92, 190), (190, 80), (300, 62), (392, 130)], 14)] + [(420, 176)] + [tuple(p) for p in spline([(396, 196), (340, 158), (292, 180), (318, 330)], 12)]
    cv2.fillPoly(g, [s(cuerpo)], (46, 62, 214, 255), cv2.LINE_AA); cv2.polylines(g, [s(cuerpo)], True, (16, 10, 8, 255), 13, cv2.LINE_AA)
    cv2.polylines(g, [s(spline([(150, 300), (170, 210), (240, 140)], 12))], False, (34, 44, 160, 255), 12, cv2.LINE_AA)
    cv2.circle(g, (412, 190), 42, (237, 244, 247, 255), -1, cv2.LINE_AA); cv2.circle(g, (412, 190), 42, (16, 10, 8, 255), 12, cv2.LINE_AA)
    cv2.rectangle(g, (52, 318), (330, 372), (237, 244, 247, 255), -1)
    for c in ((52, 345), (330, 345)): cv2.circle(g, c, 27, (237, 244, 247, 255), -1, cv2.LINE_AA)
    cv2.line(g, (52, 318), (330, 318), (16, 10, 8, 255), 12, cv2.LINE_AA); cv2.line(g, (52, 372), (330, 372), (16, 10, 8, 255), 12, cv2.LINE_AA)
    cv2.ellipse(g, (52, 345), (27, 27), 0, 90, 270, (16, 10, 8, 255), 12, cv2.LINE_AA); cv2.ellipse(g, (330, 345), (27, 27), 0, -90, 90, (16, 10, 8, 255), 12, cv2.LINE_AA)
    return g


def con_gorro(im):
    """Ubica el gorro con dos puntos medidos en cada cuadro: el centro del visor y la aleta."""
    b, g, r, a = [im[..., i].astype(int) for i in range(4)]
    ys = np.where(a.max(1) > 128)[0]; top = ys.min(); alto = int((ys.max() - top) * .26)
    nar = (r > 200) & (g > 90) & (g < 180) & (b < 90) & (a > 128); nar[top + int(alto * .5):] = False
    vis = ((r < 60) & (b > 40) & (b < 110) & (a > 128)).astype(np.uint8); vis[top + int(alto * 1.25):] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(vis)
    if n < 2 or nar.sum() < 50: return im
    v = cen[1 + np.argmax(st[1:, 4])]; yy, xx = np.where(nar); al = np.array([xx.mean(), yy.mean()])
    return v, al, top


def cargar_fixie(clip, alto, gorro=False, paso=2):
    import glob
    fs = sorted(glob.glob(os.path.join(FIXIE, f"Fixie_{clip}_*.png")))[::paso]; ims = [cv2.imread(f, -1) for f in fs]
    xs = [il.bbox(i) for i in ims]; x0, x1, y0, y1 = min(x[0] for x in xs), max(x[1] for x in xs), min(x[2] for x in xs), max(x[3] for x in xs)
    out = []; G = gorro_img() if gorro else None; ref = None
    pad = 150
    for im in ims:
        im = cv2.copyMakeBorder(im, pad, 0, 0, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        if gorro:
            m = con_gorro(im)
            if isinstance(m, tuple):
                v, al, _ = m; d = al - v; ang = math.atan2(d[1], d[0]); L = np.hypot(*d)
                if ref is None: ref = (ang, L)
                da = ang - ref[0]; esc = GORRO["s"]
                up = np.array([math.sin(da), -math.cos(da)]); der = np.array([math.cos(da), math.sin(da)])
                pos = v + der * GORRO["dx"] + up * GORRO["dy"]          # centro del borde blanco
                M = cv2.getRotationMatrix2D((191, 345), -math.degrees(da) + GORRO["ang"], esc); M[0, 2] += pos[0] - 191; M[1, 2] += pos[1] - 345
                g = cv2.warpAffine(G, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA); k = g[..., 3:].astype(np.float32) / 255
                o = im.astype(np.float32); oa = o[..., 3:] / 255; na = k + oa * (1 - k)
                rgb = (g[..., :3] * k + o[..., :3] * oa * (1 - k)) / np.maximum(na, 1e-4); im = np.dstack([rgb, na * 255]).astype(np.uint8)
        im = np.ascontiguousarray(im[y0 + (0 if gorro else pad):y1 + pad, x0:x1])
        out.append(base.color_piece(im, alto / (y1 - y0), edge=8)["img"])
    return out


GORRO = dict(s=.62, dx=-62, dy=92, ang=8)
FX6, FX7, TERMO, ASPAS = [], [], [], []


def build():
    global BEATS
    preparar_mueble()
    ps = cv2.imread(os.path.join(il.ILUS, "ps5.png"), -1)
    pieza("ps5_cerca", ps, 860); pieza("ps5_media", ps, 760, seed=2); pieza("ps5_lejos", ps, 400, edge=5)
    marco, asp, (dx, dy) = il.ventilador_partes(); s = 880 / marco.shape[1]
    P["fan"] = base.color_piece(marco, s); GEO["fan"] = (dx * s, dy * s)
    a = cv2.resize(asp, None, fx=s, fy=s, interpolation=cv2.INTER_AREA).astype(np.float32); a[..., :3] = a[..., 2::-1]; a[..., 3] /= 255
    ASPAS[:] = [a]; ac = 0; pm = a.copy(); pm[..., :3] *= pm[..., 3:]
    for i in range(11): ac = ac + transform_c(pm, i * 3.2 - 16)
    ac /= 11; ac[..., :3] /= np.maximum(ac[..., 3:], 1e-4); ASPAS.append(ac)
    TERMO[:] = [base.color_piece(np.ascontiguousarray(x), 1000 / x.shape[0], edge=9)["img"] for x in il.termo_niveles(26)[0]]
    FX7[:] = cargar_fixie("P07", 900); FX6[:] = cargar_fixie("P06", 860, gorro=True)
    P["foto1"] = base.foto_piece(os.path.join(FOTOS, "antes12.jpg"), 690, color=True); P["foto2"] = base.foto_piece(os.path.join(FOTOS, "antes14.jpg"), 690, color=True, seed=3)
    BEATS = [b0(), b1(), b2(), b3(), b4(), b5(), b6(), b7()]
    base.SFX.clear()
    for i, els in enumerate(BEATS):
        for j, el in enumerate(els): el["id"] = j
        add_sfx_for(els)
        for el in els:
            if el.get("kwpop"): base.sfx("pop", el["at"], .35)
            if el.get("slapme"): base.sfx("slap", el["at"], .45)
        if TRANS.get(i) == "whip": base.sfx("whoosh", STARTS[i] - 2, .7)
    base.sfx("whoosh", cue(0, "adentro", -8), .6); base.sfx("whoosh", STARTS[1], .6); base.sfx("hiss", cue(1, "cocina", -6), .25)
    te = cue(7, "tecnofix", -5); base.sfx("ding", te, .9)
    for d in (8, 18, 26, 34, 56, 66, 74): base.sfx("pop", STARTS[7] + d, .4)
    base.sfx("whoosh", cue(2, "encerrada", -8), .5); base.sfx("slide", 62, .5)
    base.SFX[:] = [e for e in base.SFX if e[1] >= 0]


def transform_c(img, ang):
    h, w = img.shape[:2]; return cv2.warpAffine(img, cv2.getRotationMatrix2D((w / 2, h / 2), ang, 1), (w, h), flags=cv2.INTER_LINEAR)


def setup(): build()


PAPER = SPECKS = None


def render_beat(bi, sf):
    cv = np.empty((H, W, 3), np.float32); cv[:] = np.array(FONDO[bi], np.float32)
    for el in BEATS[bi]: draw_el(el, cv, sf, bi)
    p = (sf - STARTS[bi]) / max(1, ENDS[bi] - STARTS[bi]); z = 1 + (0 if bi < 2 else .03 * ease(p))
    if TRANS.get(bi) == "punch" and sf < STARTS[bi] + 6: z += .07 * (1 - (sf - STARTS[bi]) / 6)
    if z > 1.0005: cv = cv2.warpAffine(cv, cv2.getRotationMatrix2D((W / 2, H * .52), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    guirnalda(cv, sf)
    return cv


def frame(f):
    global PAPER, SPECKS
    if PAPER is None: PAPER = make_paper(); SPECKS = [make_specks(s) for s in (1, 2, 3)]
    sf = (f // 2) * 2; bi = max(i for i in range(len(BEATS)) if STARTS[i] <= sf); cv = render_beat(bi, sf); k = sf - STARTS[bi]
    if TRANS.get(bi) == "whip" and k < 8:
        prev = render_beat(bi - 1, STARTS[bi] - 2); off = int(W * ease_out((k + 2) / 8)); out = np.empty_like(cv)
        out[:, :W - off] = prev[:, off:]; out[:, W - off:] = cv[:, :off]
        bl = int(70 * math.sin(math.pi * (k + 2) / 10)) + 1; cv = cv2.blur(out, (bl, 1)) if bl > 2 else out
    cv *= PAPER[..., None] * .7 + .3; cv *= SPECKS[(f // 8) % 3][..., None] * .2 + .8
    return np.clip(cv, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    setup(); fr = [int(x) for x in sys.argv[1].split(",")]; tiles = []
    for x in fr:
        t = cv2.resize(cv2.cvtColor(frame(x), cv2.COLOR_RGB2BGR), (405, 720), interpolation=cv2.INTER_AREA); cv2.putText(t, str(x), (8, 710), 0, .6, (0, 0, 255), 2); tiles.append(t)
    while len(tiles) % 5: tiles.append(np.full_like(tiles[0], 255))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]))
