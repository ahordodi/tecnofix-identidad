"""TECNOFIX · Navidad, variante "árbol": el mismo guion y los mismos tiempos que navidadscene, con otra puesta en escena.
Cada parte es una tarjeta colgada de un árbol gigante de papel; la cámara viaja de una a otra y al final se aleja y se ve entero.
  ESCENA=arbolscene python3 render.py   ·   python3 arbolscene.py 10,200 hoja.png   (antes, una sola vez: python3 papeles.py)
Papeles: cloveric/claude-drawing-skill (MIT). Tamaños de plano y "un solo mundo": reglas de bangtutorial/bang-motion (MIT)."""
import os, sys, math, functools
HERE = os.path.dirname(os.path.abspath(__file__)); PAP = os.path.join(HERE, "papeles")
import numpy as np, cv2
import scene as base
from lib import *


@functools.lru_cache(None)
def tira(w, h, seed, color="beige"): return np.load(os.path.join(PAP, f"tira_{w}_{h}_{seed}.npy"))


base.plain_sheet = tira
import navidadscene as nv
from navidadscene import STARTS, ENDS, cue, kw, fn_el, E, TINTA, MARFIL, NARANJA, ROJO, AZUL

DUR = nv.DUR; SFX = base.SFX
ESC, MAR = 2, 130
TARJ = {0: (258, 1168, -4), 1: (540, 1182, 2), 2: (822, 1168, 4), 3: (678, 915, 3), 4: (402, 915, -3), 5: (540, 668, 2)}
AW, AH = 196, 222                                        # tarjeta en el árbol (recorte 4:5 de la escena)
CARD = [0, 0, 1, 2, 3, 4, 5]; ZC = W / AW
FONDOS = ["pared", "pared", "noche", "carton", "calor", "pared", "noche2"]
BG, MUNDO = {}, {}
ANT, DES = 4, 14                                          # el viaje empieza 4 cuadros antes de la frase y termina 14 después

# plano dentro de cada escena: (cuadro, zoom, x, y); entre claves se mueve en 12 cuadros
def planos():
    c = cue
    return {3: [(STARTS[3], 1.42, 540, 900), (c(3, "acelera", -8), 1.0, 540, 900)],
            4: [(STARTS[4], 1.32, 300, 1080), (c(4, "chaco", -8), 1.0, 540, 900)],
            5: [(STARTS[5], 1.0, 540, 900), (c(5, "diez", -6), 1.16, 540, 700), (c(5, "nunca", -8), 1.0, 540, 900)]}


SHOT = {}


def plano(bi, f):
    ks = SHOT.get(bi)
    if not ks: return 1.0, W / 2, H / 2
    v = np.array(ks[0][1:], float)
    for k in ks[1:]:
        u = ease((f - k[0]) / 12); v = v * (1 - u) + np.array(k[1:], float) * u
    p = (f - STARTS[bi]) / (ENDS[bi] - STARTS[bi]); v[0] *= 1 + .03 * max(0, min(1, p))
    return v


def es_texto(el): return el["kind"] in ("ransom", "sheet", "fig") or (el.get("kwpop") and not el.get("mundo"))


@functools.lru_cache(16)
def escena(bi, sf, mini=False):
    """La escena entera (1080x1920): los objetos se mueven con el plano; los textos quedan quietos y nítidos."""
    cv = BG[FONDOS[bi]].copy(); els = nv.BEATS[bi]
    for el in els:
        if not es_texto(el): draw_el(el, cv, sf, bi)
    z, fx, fy = plano(bi, sf)
    if z > 1.001:
        tx = min(0, max(W - W * z, W / 2 - fx * z)); ty = min(0, max(H - H * z, 900 - fy * z))
        cv = cv2.warpAffine(cv, np.array([[z, 0, tx], [0, z, ty]], np.float32), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    for el in els:
        if es_texto(el) and not (mini and el.get("y", el.get("ty", 999)) < 620): draw_el(el, cv, sf, bi)
    if not mini: nv.guirnalda(cv, sf)
    return np.clip(cv, 0, 255).astype(np.uint8)


draw_el = base.draw_el


# ------------------------------------------------------------------ cámara del árbol
def camara(f):
    """zoom, centro (unidades del árbol) y tarjeta de destino para el cuadro f."""
    bi = max(i for i in range(len(STARTS)) if STARTS[i] <= f + ANT); fin = STARTS[7]
    if f >= fin - ANT:                                      # se aleja: árbol entero, y después se acerca a Fixie
        u = ease_out((f - fin + ANT) / 34); x, y, _ = TARJ[5]
        z = math.exp(math.log(ZC) * (1 - u)); q = max(0, f - fin - 30) / (DUR - fin - 30)
        z *= 1 + .045 * q; cy = y + (900 - y) * u - 14 * q
        return z, x, cy, u
    c = CARD[bi]; x, y, _ = TARJ[c]
    if bi and CARD[bi - 1] != c and f < STARTS[bi] + DES:
        u = ease((f - STARTS[bi] + ANT) / (ANT + DES)); xa, ya, _ = TARJ[CARD[bi - 1]]
        z = ZC * math.exp(-1.02 * math.sin(math.pi * u)); return z, xa + (x - xa) * u, ya + (y - ya) * u, None
    return ZC, x, y, None


def luces_pts():
    p = []
    orden = [TARJ[i] for i in range(6)]; al = [(60, 1040)] + [(x, y - AH / 2 - 8) for x, y, _ in orden] + [(540, 470)]
    return spline(al, 16)


LUZ = luces_pts()


def arbol(f, z, x, y, sub=0.0):
    """Mundo visto por la cámara: árbol, luces, tarjetas."""
    k = z / ESC; M = np.array([[k, 0, W / 2 - (x + MAR) * z], [0, k, H / 2 - (y + MAR) * z]], np.float32)
    fl = cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR
    cv = cv2.warpAffine(MUNDO["img"], M, (W, H), flags=fl, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    X = lambda a, b: (W / 2 + (a - x) * z, H / 2 + (b - y) * z); fin = f >= STARTS[7] - ANT
    # guirnalda que une las tarjetas
    cv2.polylines(cv, [np.array([X(*p) for p in LUZ], np.int32)], False, (24, 48, 44), max(2, int(2.4 * z)), cv2.LINE_AA)
    n = len(LUZ); hasta = n if fin else (CARD[max(i for i in range(7) if STARTS[i] <= f + ANT)] + 1.4) / 7 * n
    for j, i in enumerate(range(2, n, 4)):
        a, b = X(*LUZ[i]); r = 6.2 * z
        if not (-90 < a < W + 90 and -90 < b < H + 90): continue
        col = (NARANJA, ROJO, MARFIL, AZUL)[j % 4]; on = i < hasta and ((f // 12 + j) % 3 != 0)
        if on:
            R = int(r * 3.2) + 2; x0, x1, y0, y1 = max(0, int(a - R)), min(W, int(a + R)), max(0, int(b - R)), min(H, int(b + R))
            if x1 > x0 and y1 > y0:
                yy, xx = np.mgrid[y0:y1, x0:x1]; g = np.clip(1 - np.hypot(xx - a, yy - b) / R, 0, 1)[..., None] ** 1.8 * .6
                cv[y0:y1, x0:x1] = cv[y0:y1, x0:x1] * (1 - g) + np.array(col, np.float32) * g
        c = col if on else tuple(v * .5 for v in col); cv2.ellipse(cv, (int(a), int(b + r * .5)), (int(r * .8), int(r * 1.15)), 0, 0, 360, c, -1, cv2.LINE_AA)
        cv2.ellipse(cv, (int(a), int(b + r * .5)), (int(r * .8), int(r * 1.15)), 0, 0, 360, TINTA, max(1, int(z * .8)), cv2.LINE_AA)
    # tarjetas ya visitadas + la actual
    act = max(i for i in range(7) if STARTS[i] <= f + ANT)
    for bi in sorted((0, 2, 3, 4, 5, 6), key=lambda b: -math.hypot(TARJ[CARD[b]][0] - x, TARJ[CARD[b]][1] - y)):   # la más cercana a la cámara, arriba
        c = CARD[bi]
        if c > CARD[act]: continue
        if bi == 0 and act > 0: bi = 1
        cx, cy, ang = TARJ[c]; sx, sy = X(cx, cy)
        if abs(sx - W / 2) > W / 2 + AW * z * .75 or abs(sy - H / 2) > H / 2 + AH * z: continue
        g = int(min(max(f, STARTS[bi] + 6), ENDS[bi] - 2) // 2 * 2); cerca = ease((z / ZC - .62) / .36)
        im = escena(bi, g) if cerca > .98 else escena(bi, g, True)
        if .02 < cerca <= .98: im = cv2.addWeighted(escena(bi, g), cerca, im, 1 - cerca, 0)
        al = 1223 + (H - 1223) * cerca; y0 = 425 * (1 - cerca); a = ang * (1 - cerca)
        pega(cv, im, y0, al, sx, sy, a, z / ZC, 1 - cerca)
    return cv


def pega(cv, im, y0, al, sx, sy, ang, s, marco):
    """Tarjeta con borde de papel y sombra, girada y escalada."""
    b = 44 * marco; R = cv2.getRotationMatrix2D((0, 0), ang, s); cy = y0 + al / 2
    A = np.array([[R[0, 0], R[0, 1], sx - R[0, 0] * W / 2 - R[0, 1] * cy], [R[1, 0], R[1, 1], sy - R[1, 0] * W / 2 - R[1, 1] * cy]], np.float32)
    q = lambda e, dx=0, dy=0, ex=0: np.array([(A @ np.array([px, py, 1])) + (dx, dy) for px, py in ((-e, y0 - e), (W + e, y0 - e), (W + e, y0 + al + e + ex), (-e, y0 + al + e + ex))])
    if marco > .02:
        m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(q(b, 14 * s + 3, 20 * s + 4, b))], 1.0); m = cv2.GaussianBlur(m, (0, 0), max(1.5, 26 * s))[..., None] * .5
        cv *= 1 - m; cv += np.array([6, 16, 22], np.float32) * m
        cv2.fillPoly(cv, [np.int32(q(b, 0, 0, b))], MARFIL, cv2.LINE_AA)
    src = im
    if s < .5: 
        n = .5 if s > .25 else .25; src = cv2.resize(im, None, fx=n, fy=n, interpolation=cv2.INTER_AREA); A2 = A.copy(); A2[:, :2] /= n
    else: A2 = A
    w = cv2.warpAffine(src, A2, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(q(0))], 255, cv2.LINE_AA); m = m[..., None].astype(np.float32) / 255
    cv *= 1 - m; cv += w * m


# ------------------------------------------------------------------ cierre
def estrella(cv, f, z, x, y):
    t = f - (STARTS[7] + 14); k = slap(t)
    if not k: return
    cx, cy = W / 2 + (540 - x) * z, H / 2 + (462 - y) * z; R = 62 * z * k; a0 = -math.pi / 2 + .06 * math.sin(f / 9)
    g0 = 230 * z; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); g = np.clip(1 - np.hypot(xx - cx, yy - cy) / g0, 0, 1)[..., None] ** 2 * (.5 + .1 * math.sin(f / 5)); cv *= 1 - g; cv += np.array([255, 196, 96], np.float32) * g
    P_ = lambda R: np.array([(cx + (R if i % 2 == 0 else R * .45) * math.cos(a0 + i * math.pi / 5), cy + (R if i % 2 == 0 else R * .45) * math.sin(a0 + i * math.pi / 5)) for i in range(10)], np.int32)
    cv2.fillPoly(cv, [P_(R * 1.22)], MARFIL, cv2.LINE_AA); cv2.fillPoly(cv, [P_(R)], NARANJA, cv2.LINE_AA); cv2.polylines(cv, [P_(R)], True, TINTA, 5, cv2.LINE_AA)


def regalos(cv, z, x, y):
    X = lambda a, b: (int(W / 2 + (a - x) * z), int(H / 2 + (b - y) * z))
    for a, b, w, h, c, l in ((118, 1402, 170, 140, (190, 48, 40), NARANJA), (262, 1424, 116, 100, AZUL, MARFIL), (962, 1398, 176, 150, NARANJA, MARFIL), (822, 1426, 110, 96, MARFIL, ROJO)):
        cv2.rectangle(cv, X(a - w / 2 + 6, b - h / 2 + 8), X(a + w / 2 + 6, b + h / 2 + 8), (10, 26, 36), -1)
        cv2.rectangle(cv, X(a - w / 2, b - h / 2), X(a + w / 2, b + h / 2), c, -1); cv2.rectangle(cv, X(a - 12, b - h / 2), X(a + 12, b + h / 2), l, -1)
        cv2.rectangle(cv, X(a - w / 2 - 7, b - h / 2 - 12), X(a + w / 2 + 7, b - h / 2 + 20), tuple(v * .86 for v in c), -1); cv2.rectangle(cv, X(a - w / 2 - 7, b - h / 2 - 12), X(a + w / 2 + 7, b - h / 2 + 20), TINTA, 4)
        cv2.rectangle(cv, X(a - w / 2, b - h / 2 + 20), X(a + w / 2, b + h / 2), TINTA, 4)
        for s in (-1, 1):
            m = spline([(a, b - h / 2 - 10), (a + s * 18, b - h / 2 - 44), (a + s * 48, b - h / 2 - 40), (a + s * 42, b - h / 2 - 14), (a, b - h / 2 - 10)], 8); m = np.array([X(*p) for p in m], np.int32)
            cv2.fillPoly(cv, [m], l, cv2.LINE_AA); cv2.polylines(cv, [m], True, TINTA, 4, cv2.LINE_AA)


def cierre(f, sf):
    z, x, y, u = camara(f); cv = arbol(sf, z, x, y); s = STARTS[7]
    if f >= s: fuegos(cv, sf, sf - s)
    if f >= s: estrella(cv, sf, z, x, y); regalos(cv, z, x, y)
    t = sf - (s + 10); k = slap(t)
    if k:
        im = nv.FX6[(t // 2) % len(nv.FX6)]; esc = 470 / 860; place(cv, im, W / 2 + (540 - x) * z, H / 2 + (1262 - y) * z, 0, k * esc * z)
    for el in FIN: draw_el(el, cv, sf, 7)
    return cv


def fuegos(cv, f, t):
    for x, y, d, c in ((165, 640, 6, NARANJA), (925, 610, 14, ROJO), (120, 900, 30, AZUL), (968, 880, 40, MARFIL)):
        q = ((t - d) % 48) / 26
        if t < d or q > 1.35: continue
        for j in range(14):
            a = j * math.pi / 7; r1 = 118 * ease_out(min(1, q)); r0 = 118 * max(0, q - .45)
            if r1 > r0: cv2.line(cv, (int(x + r0 * math.cos(a)), int(y + r0 * math.sin(a))), (int(x + r1 * math.cos(a)), int(y + r1 * math.sin(a))), c, 8, cv2.LINE_AA)


FIN = []
PAPER = SPECKS = None


def setup():
    nv.build()
    for n in set(FONDOS): BG[n] = cv2.cvtColor(cv2.imread(os.path.join(PAP, n + ".png")), cv2.COLOR_BGR2RGB).astype(np.float32)
    MUNDO["img"] = cv2.cvtColor(cv2.imread(os.path.join(PAP, "mundo.png")), cv2.COLOR_BGR2RGB)
    SHOT.update(planos()); s = STARTS[7]; te = cue(7, "tecnofix", -5)
    # el "10 CM" va pegado a las flechas: se mueve con el plano
    for el in nv.BEATS[5]:
        if el.get("kwpop") and el["at"] == cue(5, "diez", -6): el["mundo"] = True
    # la consola asoma en azul: el ventilador va sobre un disco oscuro, sus textos sobre tiras
    letrero = sheet(640, 150, np.array(NARANJA, np.float32), 91); tx = text_img("TECNOFIX", "serifb", 124, TINTA, 0, False)
    blend_local(letrero, tx, letrero.shape[1] / 2 - tx.shape[1] / 2, letrero.shape[0] / 2 - tx.shape[0] / 2 - 2)
    def cartel(cv, f, t): bx, by, br = boil("cartel", f, 1.2); place(cv, letrero, 540 + bx, 1530 + by, -1.5 + br, slap(t))
    FIN[:] = [E("sheet", s + 1, x=540, y=275, w=940, h=270, seed=31, ang=-1), E("ransom", s + 2, text="¡FELIZ", x=540, y=215, size=104, seed=5, every=1),
              E("ransom", s + 8, text="NAVIDAD!", x=540, y=338, size=116, seed=3, every=1),
              fn_el(te, cartel), E("fig", te + 4, x=540, y=1650, text="@TECNO_FIXVA · WHATSAPP", size=36)]
    B3 = nv.BEATS[3]; tiras3 = [E("sheet", cue(3, "acelera", -5), x=540, y=292, w=860, h=200, seed=81, ang=-1), E("sheet", cue(3, "ruido", -7), x=300, y=1418, w=600, h=190, seed=82, ang=2), E("sheet", cue(3, "polvo", -7), x=745, y=1628, w=600, h=190, seed=83, ang=-2)]
    for i, el in enumerate(tiras3): el["id"] = 800 + i
    k = next(i for i, el in enumerate(B3) if el.get("kwpop")); B3[k:k] = tiras3
    for i, el in enumerate(FIN): el["id"] = 900 + i
    SFX.append(("slap", s + 14, .8)); SFX.append(("whoosh", s - 8, .8)); SFX.append(("whoosh", STARTS[4] - 2, .7)); SFX.append(("slap", cue(7, "tecnofix", -5), .8))


def frame(f):
    global PAPER, SPECKS
    if PAPER is None: PAPER = make_paper(); SPECKS = [make_specks(s) for s in (1, 2, 3)]
    sf = f // 2 * 2; viaje = any(CARD[b] != CARD[b - 1] and -ANT <= f - STARTS[b] < DES for b in range(1, 7)); 
    if f >= STARTS[7] - ANT:
        cv = cierre(f, sf)
    elif viaje:                                             # la cámara va a 30 cuadros reales, con desenfoque de movimiento
        cv = 0
        n = 7
        for q in range(n):
            z, x, y, _ = camara(f + .45 * q / n); cv = cv + arbol(sf, z, x, y) / n
    else:
        bi = max(i for i in range(7) if STARTS[i] <= sf); cv = escena(bi, sf if bi in (0, 1) else max(sf, STARTS[bi] + 6)).astype(np.float32)
    cv = cv * (PAPER[..., None] * .5 + .5); cv *= SPECKS[(f // 8) % 3][..., None] * .15 + .85
    return np.clip(cv, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    import time; setup(); tiles = []
    for x in [int(x) for x in sys.argv[1].split(",")]:
        t0 = time.time(); t = cv2.resize(cv2.cvtColor(frame(x), cv2.COLOR_RGB2BGR), (405, 720), interpolation=cv2.INTER_AREA); cv2.putText(t, f"{x} {time.time() - t0:.1f}s", (8, 710), 0, .6, (0, 0, 255), 2); tiles.append(t)
    while len(tiles) % 5: tiles.append(np.full_like(tiles[0], 255))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]))
