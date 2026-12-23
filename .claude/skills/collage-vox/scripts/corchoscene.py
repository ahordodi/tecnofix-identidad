"""TECNOFIX · "Dos PC, la misma mugre": un corcho gigante; la cámara viaja de foto en foto siguiendo el hilo.
  ESCENA=corchoscene VOZ=voz.wav python3 render.py   ·   python3 corchoscene.py 10,200 hoja.png
Fotos reales enteras y en su color en fotos/, cuadros de los dos videos del taller en vid/."""
import os, sys, math, functools
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, cv2
import scene as base, ilustraciones as il
from lib import *
from scene import cue, STARTS
from profundo import corcho, hilo, _chinche, sello, ROJO

DUR = base.DUR; SFX = base.SFX; FOT = os.path.join(HERE, "fotos"); VID = os.path.join(HERE, "vid")
TINTA, MARFIL, NARANJA = (20, 44, 58), (247, 244, 237), (240, 138, 37)
PX, PY = 1260, 1960
ST = {"A": (0, 0), "B": (1, 0), "C": (2, 0), "D": (2, 1), "E": (1, 1), "F": (0, 1), "G": (0, 2), "H": (1, 2), "K": (2, 2), "I": (1, 3), "J": (0, 3)}
ST = {k: (x * PX, y * PY) for k, (x, y) in ST.items()}
AF, FY = 960, 60                                              # ancho de las fotos en pantalla y corrimiento hacia abajo
S = {}                                                        # sprites uint8 con sus versiones chicas


# ------------------------------------------------------------------ sprites
def guarda(n, im, esc=1.0):
    u = np.dstack([np.clip(im[..., :3], 0, 255), np.clip(im[..., 3], 0, 1) * 255]).astype(np.uint8); l = [u]
    while max(l[-1].shape[:2]) > 260 and len(l) < 4: l.append(cv2.resize(l[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    S[n] = (l, esc)


def foto(n, ancho=AF, res=1400):
    im = cv2.imread(f"{FOT}/{n}.png"); f = res / im.shape[1]
    im = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    guarda(n, base.color_piece(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]), 1, edge=22, seed=len(n))["img"], ancho / res)


def tira(txt, size=92, fondo=MARFIL, color=TINTA, seed=3):
    n = f"t_{txt}_{size}_{fondo}"
    if n in S: return n
    k = 1.5; sz = int(size * k); ls = txt.split("\n"); w = max(text_w(l, "anton", sz) for l in ls); lh = int(sz * 1.08)
    s = sheet(int(w + sz * .9), int(lh * len(ls) + sz * .42), np.float32(fondo), seed + len(txt), deckle=4)
    im = np.zeros(s.shape[:2] + (3,), np.float32); im[:] = s[..., :3]; h0 = s.shape[0]
    for i, l in enumerate(ls):
        t = text_img(l, "anton", sz, color, 0, False); x = (s.shape[1] - t.shape[1]) // 2; y = int(26 + sz * .21 + i * lh - (t.shape[0] - lh) / 2)
        a = t[..., 3:4]; y0 = max(0, y); t2 = t[y0 - y:, :]; a = a[y0 - y:]; hh = min(h0 - y0, t2.shape[0])
        im[y0:y0 + hh, x:x + t.shape[1]] = im[y0:y0 + hh, x:x + t.shape[1]] * (1 - a[:hh]) + t2[:hh, :, :3] * a[:hh]
    guarda(n, to_rgba(im, s[..., 3]), 1 / k); return n


def _warp(cam, n, X, Y, ang, s):
    """-> (recorte RGBA float en pantalla, x0, y0) o None."""
    l, e = S[n]; cx, cy, z = cam; k = s * e * z; i = 0
    while i + 1 < len(l) and k * 2 ** (i + 1) <= 1.02: i += 1
    im = l[i]; k *= l[0].shape[1] / im.shape[1]; h, w = im.shape[:2]
    px, py = (X - cx) * z + W / 2, (Y - cy) * z + H / 2; r = math.hypot(w, h) * k / 2 if abs(ang) > 6 else 0
    c, q = math.cos(math.radians(ang)) * k, math.sin(math.radians(ang)) * k
    bw, bh = max(r, (abs(c) * w + abs(q) * h) / 2) + 2, max(r, (abs(q) * w + abs(c) * h) / 2) + 2
    x0, y0, x1, y1 = max(0, int(px - bw)), max(0, int(py - bh)), min(W, int(px + bw) + 1), min(H, int(py + bh) + 1)
    if x0 >= x1 or y0 >= y1: return None
    M = np.float32([[c, q, px - x0 - c * w / 2 - q * h / 2], [-q, c, py - y0 + q * w / 2 - c * h / 2]])
    return cv2.warpAffine(im, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32), x0, y0


def pega(cv, cam, n, X, Y, ang=0, s=1.0, op=1.0, mult=False):
    r = _warp(cam, n, X, Y, ang, s)
    if r is None: return
    im, x0, y0 = r; d = cv[y0:y0 + im.shape[0], x0:x0 + im.shape[1]]; a = im[..., 3:4] * (op / 255)
    d[:] = d * (1 - a) + (d * im[..., :3] / 255 if mult else im[..., :3]) * a


def cambia(cv, cam, a, b, X, Y, ang, m):
    """Pega la foto `b` por adentro de la máscara m (0..1, en pantalla) y le deja un filo de papel roto; `a` ya está pegada."""
    r = _warp(cam, b, X, Y, ang, 1)
    if r is None: return
    im, x0, y0 = r; h, w = im.shape[:2]; m = m[y0:y0 + h, x0:x0 + w]; g = cv2.dilate(m, np.ones((17, 17), np.uint8)); al = im[..., 3:4] / 255
    m, g = cv2.GaussianBlur(m, (0, 0), .8)[..., None] * al, cv2.GaussianBlur(g, (0, 0), .8)[..., None] * al
    d = cv[y0:y0 + h, x0:x0 + w]; d[:] = d * (1 - g) + PAPERW * (g - m) + im[..., :3] * m


@functools.lru_cache(None)
def _borde(seed, n=150):
    r = np.random.default_rng(seed); return 1 + .05 * r.normal(0, 1, n) + .07 * np.sin(np.linspace(0, 2 * np.pi * 5, n) + seed)


def m_agujero(px, py, R, seed):
    m = np.zeros((H, W), np.float32)
    if R > 3:
        th = np.linspace(0, 2 * np.pi, 150, endpoint=False); q = R * _borde(seed)
        cv2.fillPoly(m, [np.stack([px + q * np.cos(th), py + q * np.sin(th)], 1).astype(np.int32)], 1.0)
    return m


def m_cepillo(cam, X, Y, u):
    """Pasadas de cepillo de lado a lado sobre la foto, de arriba hacia abajo."""
    m = np.zeros((H, W), np.float32); n = 5; pts = []
    for i in range(n):
        y = Y - AF * 2 / 3 + AF * 4 / 3 * (i + .5) / n; xs = np.linspace(-AF * .62, AF * .62, 24) * (1 if i % 2 == 0 else -1)
        pts += [(X + v, y - 60 + 120 * j / 23 + 14 * math.sin(j * 1.7 + i)) for j, v in enumerate(xs)]
    p = np.array(pts[:max(2, int(len(pts) * u))]); p = np.stack([(p[:, 0] - cam[0]) * cam[2] + W / 2, (p[:, 1] - cam[1]) * cam[2] + H / 2], 1)
    g = 330 * cam[2]; r = np.random.default_rng(3)
    for k in range(26):
        o = (k / 25 - .5) * g; cv2.polylines(m, [(p + [0, o] + r.normal(0, 3, 2)).astype(np.int32)], False, 1.0, int(g / 20 + r.uniform(0, 7)), cv2.LINE_AA)
    return m


# ------------------------------------------------------------------ elementos
EL = []


def add(kind, at, st, dx=0, dy=0, sfx=None, vol=.8, **k):
    X, Y = ST[st]; k.update(kind=kind, at=int(at), X=X + dx, Y=Y + dy, id=len(EL)); EL.append(k)
    if sfx: base.sfx(sfx, at, vol)
    return k


def cinta(at, st, txt, dy=-672, dx=0, ang=-1.5, size=92, fondo=MARFIL, color=TINTA, sfx="slap", vol=.6, **k):
    return add("spr", at, st, dx, dy, sfx=sfx, vol=vol, n=tira(txt, size, fondo, color), ang=ang, alto=True, **k)


def rel(st, u, v):
    """Punto (u, v) de una foto entera, de 0 a 1, en el mundo."""
    return ST[st][0] + (u - .5) * AF, ST[st][1] + FY + (v - .5) * AF * 4 / 3


def aro(at, st, u, v, rx, ry, seed=1, color=NARANJA, until=10 ** 9, w=13):
    x, y = rel(st, u, v); add("aro", at, st, sfx="marker", vol=.6, x=x, y=y, rx=rx, ry=ry, seed=seed, color=color, until=until, w=w)


C = {k: cue(*v) for k, v in dict(
    esto=(0, "esto"), adentro=(0, "adentro"), pelusa=(1, "pelusa"), cables=(1, "cables"), tierra=(1, "tierra"), placa=(1, "placa"),
    disi=(2, "disipador"), saca=(2, "saca"), calor=(2, "calor"), proc=(2, "procesador"), tapado=(2, "tapado"),
    taller=(3, "taller"), dos=(3, "dos"), fallaban=(3, "fallaban"), calor3=(3, "calor"), sacamos=(4, "sacamos"), mugre=(4, "mugre"), volvio=(4, "volvio"), metal=(4, "metal"),
    termica=(5, "termica"), afuera=(5, "afuera"), vieja=(5, "vieja"), nueva=(5, "nueva"), entre=(5, "entre"), proc5=(5, "procesador"), disi5=(5, "disipador"),
    mira=(6, "mira"), a1=(6, "antes"), ruido=(7, "ruido"), calienta=(7, "calienta"), noesp=(7, "no"), apague=(7, "apague"), escr=(8, "escribinos"), tec=(8, "tecnofix"), villa=(8, "villa")).items()}
C["d1"] = cue(6, "despues"); C["a2"] = cue(6, "antes", 0, 1); C["d2"] = cue(6, "despues", 0, 1)
E_CHIP = 900 / 1843


def historia():
    EL.clear(); base.SFX.clear(); q = STARTS
    # A · gancho
    add("foto", -50, "A", 0, FY, n="disip_antes", ang=-1.2)
    cinta(-50, "A", "¿ESTO RESPIRA?", size=112, fondo=NARANJA, sfx=None, dy=-625)
    aro(7, "A", .5, .55, 400, 400, 3, MARFIL, w=17)
    # B · pelusa y tierra
    add("foto", -50, "B", 0, FY, n="intel_antes", ang=1)
    x, y = rel("B", .5, .80); aro(C["pelusa"] + 6, "B", .50, .80, 250, 120, 5, w=11, until=C["tierra"] - 4)
    add("spr", C["pelusa"], "B", x - ST["B"][0] - 20, y - ST["B"][1] - 235, sfx="slap", n=tira("PELUSA", 78, NARANJA), ang=-3, alto=True, until=C["tierra"] - 4)
    x, y = rel("B", .40, .53); aro(C["tierra"] + 4, "B", .37, .55, 190, 215, 6, w=11)
    add("spr", C["tierra"] - 2, "B", x - ST["B"][0] + 60, y - ST["B"][1] + 262, sfx="slap", n=tira("TIERRA", 78, NARANJA), ang=2.5, alto=True)
    # C · qué hace el disipador
    add("spr", -50, "C", 0, FY, n="hoja", ang=.6)
    cinta(q[2] + 6, "C", "EL DISIPADOR")
    base_y = 610
    add("spr", -50, "C", 0, FY + base_y - 1866 * E_CHIP / 2, n="disipador")
    for i, dx in enumerate((-190, 0, 190)):
        add("flecha", C["saca"] - 2 + 4 * i, "C", sfx="marker" if i == 0 else None, vol=.6, x=ST["C"][0] + dx, y0=ST["C"][1] + 470, y1=ST["C"][1] - 330, until=C["tapado"] + 2)
    add("spr", C["calor"] - 2, "C", -285, -470, sfx="pop", n=tira("CALOR", 66, NARANJA), ang=-4, until=C["tapado"], alto=True)
    add("spr", C["proc"] + 2, "C", 0, 610, sfx="pop", vol=.6, n=tira("PROCESADOR", 60), ang=1.5, alto=True)
    add("polvo", C["tapado"] - 6, "C", 0, FY + base_y - 1866 * E_CHIP / 2, sfx="hiss", vol=.35, n="polvo")
    add("spr", C["tapado"], "C", 0, 40, sfx="slap", vol=1, n=tira("TAPADO", 150, NARANJA), ang=-5, alto=True)
    # D · llegaron dos
    add("video", -50, "D", 0, 60, n="sucio", t0=q[3] - 8, ancho=800, ang=-1.5)
    cinta(C["dos"] - 4, "D", "LLEGARON DOS", dy=-660)
    add("termo", C["fallaban"] - 6, "D", 370, 130, sfx="slap", t1=C["calor3"] + 16)
    cinta(C["fallaban"], "D", "FALLABAN\nPOR EL CALOR", dy=440, dx=-90, fondo=NARANJA, ang=-2.5, size=86, vol=.9)
    # E · limpieza
    add("cepillo", -50, "E", 0, FY, a="disip_antes", b="disip_despues", t0=C["sacamos"] - 6, dur=38, ang=1)
    for i in range(4): base.sfx("scribble", C["sacamos"] - 4 + 9 * i, .7)
    cinta(q[4] + 6, "E", "SACAMOS LA MUGRE", size=88)
    aro(C["volvio"], "E", .52, .415, 215, 205, 8)
    cinta(C["metal"] - 4, "E", "METAL OTRA VEZ", dy=470, fondo=NARANJA, ang=1.5, sfx="ding", vol=.5)
    # F · pasta térmica
    add("rompe", -50, "F", 0, FY, a="pasta_vieja", b="pasta_limpia", t0=C["afuera"] + 4, foco=(.46, .60), ang=-1, until=C["nueva"] - 2)
    base.sfx("slide", C["afuera"] + 4, 1)
    cinta(q[5] + 6, "F", "PASTA TÉRMICA")
    aro(C["termica"] - 8, "F", .375, .68, 130, 110, 9, until=C["vieja"] + 2); aro(C["termica"], "F", .46, .435, 95, 90, 4, until=C["vieja"] + 2)
    add("spr", C["afuera"] - 2, "F", -210, 560, sfx="pop", n=tira("LA VIEJA, AFUERA", 60), ang=-3, until=C["nueva"] - 2, alto=True)
    add("spr", C["nueva"] - 4, "F", 0, FY, sfx="slide", n="hoja", ang=-.6)
    add("spr", C["nueva"] - 2, "F", 0, FY + base_y - 321 * E_CHIP / 2, n="chip")
    add("pasta", C["nueva"] + 2, "F", 0, FY + base_y - 321 * E_CHIP + 6, sfx="pop")
    add("spr", C["nueva"] + 2, "F", 0, 60, sfx="slap", n=tira("PASTA NUEVA", 96, NARANJA), ang=-2, until=C["proc5"] + 8, alto=True)
    add("baja", C["proc5"] + 6, "F", 0, FY + base_y - 1866 * E_CHIP / 2, sfx="slide", n="disipador_solo"); base.sfx("slap", C["disi5"] + 2, .9)
    # G y H · los dos cambios
    for st, k, a, d, fc in (("G", "amd", C["a1"], C["d1"], (.35, .47)), ("H", "intel", C["a2"], C["d2"], (.45, .47))):
        add("rompe", -50, st, 0, FY, a=f"{k}_antes", b=f"{k}_despues", t0=d - 5, foco=fc, ang=(-.8 if st == "G" else .8), dur=9)
        cinta(a - 6, st, "ANTES", until=d - 3); cinta(d - 3, st, "DESPUÉS", fondo=NARANJA, sfx="ding", vol=.6); base.sfx("slide", d - 3, 1)
    add("spr", -50, "K", 0, 60, n=tira("DOS PC,\nLA MISMA\nMUGRE", 190, NARANJA), ang=-3)
    # I · síntomas
    add("spr", -50, "I", 0, FY, n="hoja", ang=-.6)
    cinta(q[7] + 2, "I", "¿HACE RUIDO?")
    add("spr", -50, "I", -120, 10, n="cooler"); add("giro", -50, "I", -120, 10, n="aspas")
    add("spr", C["ruido"] - 2, "I", -170, -440, sfx="pop", n=tira("¡FIUUUUU!", 92, TINTA, MARFIL), ang=-5, alto=True)
    add("termo", -50, "I", 385, 90, t0=C["calienta"] - 14, t1=C["calienta"] + 26)
    cinta(C["calienta"] - 4, "I", "¿SE CALIENTA?", dy=530, dx=-60, fondo=NARANJA, ang=-2)
    add("spr", C["apague"] - 4, "I", 0, 40, sfx="slap", vol=1, n=tira("NO ESPERES A\nQUE SE APAGUE", 108, TINTA, MARFIL), ang=-3, alto=True); base.sfx("glitch", C["apague"], .4)
    # J · cierre
    add("video", -50, "J", -110, 0, n="limpio", t0=q[8] - 14, ancho=700, ang=-1.5)
    add("sello", C["tec"] - 12, "J", -120, -470, sfx="slap", vol=.9, n="sello", ang=-9)
    add("fixie", q[8] - 8, "J", 300, 130, n="fixie")
    add("spr", C["escr"] - 2, "J", 0, 330, sfx="slap", vol=1, n=tira("ESCRIBINOS", 142, NARANJA), ang=-2, alto=True)
    add("spr", C["tec"], "J", 0, 478, sfx="pop", n=tira("TECNOFIX · VILLA ÁNGELA", 58), ang=1, alto=True)
    ruta = "ABCDEFGHIJ"
    for i, (a, b) in enumerate(zip(ruta, ruta[1:])):
        at = {**{ruta[j + 1]: STARTS[j + 1] - 6 for j in range(6)}, "G": C["mira"] - 6, "H": C["a2"] - 13, "I": STARTS[7] - 6, "J": STARTS[8] - 8}[b]
        HILOS.append((a, b, at)); base.sfx("whoosh", at + 2, .75)


HILOS = []


def alfiler(k): return ST[k][0] + (30 if k in "ACEG" else -30), ST[k][1] - (568 if k not in "DJ" else 610)


# ------------------------------------------------------------------ cámara: (cuadro de salida, duración, x, y, zoom)
def ruta():
    q = STARTS; s = lambda k, dx=0, dy=0: (ST[k][0] + dx, ST[k][1] + dy); r = rel
    k = [(-1, 1, *s("A"), 1.06), (1, 12, *s("A"), 1.0), (32, 9, *r("A", .5, .55), 1.62), (C["esto"] - 6, 9, *s("A"), 1.03), (q[1] - 6, 15, *s("B"), 1.0), (C["pelusa"] + 2, 14, *r("B", .5, .74), 1.62), (C["tierra"] - 8, 14, *r("B", .43, .58), 1.62),
         (q[2] - 6, 17, *s("C"), 1.0), (q[3] - 6, 16, *s("D"), 1.0), (q[4] - 6, 16, *s("E"), 1.0), (C["volvio"] - 8, 16, *s("E", 0, -25), 1.10), (q[5] - 8, 16, *s("F"), 1.0),
         (C["nueva"] - 4, 12, *s("F", 0, 250), 1.13), (C["proc5"] + 4, 16, *s("F"), 1.0),
         (C["mira"] - 10, 18, PX, PY + 20, .283), (C["a1"] - 15, 13, *s("G"), 1.0), (C["a2"] - 13, 13, *s("H"), 1.0), (q[7] - 6, 16, *s("I"), 1.0), (q[8] - 8, 16, *s("J"), 1.0), (q[8] + 27, 14, *s("J", 0, 10), 1.07)]
    return k


def camara(f):
    K = RUTA; i = max(j for j in range(len(K)) if K[j][0] <= f); t, d, x, y, z = K[i]; fin = K[i + 1][0] if i + 1 < len(K) else DUR
    dr = lambda j, u: K[j][4] * (1 + (.035 if K[j][4] > .5 else .05) * u)                             # empuje lento mientras está quieta
    zf = dr(i, max(0, f - t) / max(30, fin - t))
    if i == 0 or f >= t + d: return x, y, zf
    _, _, xa, ya, _ = K[i - 1]; za = dr(i - 1, (t - K[i - 1][0]) / max(30, t - K[i - 1][0])); u = (f - t + 1) / d; u = 1 - (1 - u) ** 3 if u > .35 else u * (1 - .65 ** 3) / .35
    lejos = math.hypot(x - xa, y - ya) > 900 and min(z, za) > .5
    lz = math.log(za) * (1 - u) + math.log(zf) * u - (.36 * math.sin(math.pi * u) if lejos else 0)
    return xa + (x - xa) * u, ya + (y - ya) * u, math.exp(lz)


RUTA = []


# ------------------------------------------------------------------ dibujo
def P2(cam, x, y): return (x - cam[0]) * cam[2] + W / 2, (y - cam[1]) * cam[2] + H / 2


@functools.lru_cache(12)
def cuadro(n, i):
    im = cv2.imread(f"{VID}/{n}_{i:03d}.jpg"); im = cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA)
    return cv2.copyMakeBorder(im, 14, 14, 14, 14, cv2.BORDER_CONSTANT, value=(238, 244, 246))[..., ::-1]


def dibuja(e, cv, cam, f):
    t = f - e["at"]
    if t < 0 or f >= e.get("until", 10 ** 9): return
    k = e["kind"]; X, Y = e["X"], e["Y"]; sf = f // 2 * 2; bx, by, br = boil(("c", e["id"]), sf, 1.2); ang = e.get("ang", 0) + (br if e.get("alto") else 0)
    if e.get("alto"): X += bx; Y += by
    s = (slap(t) if e["at"] > 0 else 1)
    if k == "spr": pega(cv, cam, e["n"], X, Y, ang, s)
    elif k == "foto": pega(cv, cam, e["n"], X, Y, ang)
    elif k in ("rompe", "cepillo"):
        u = (f // 2 * 2 - e["t0"]) / e.get("dur", 14)
        if u >= 1.15: pega(cv, cam, e["b"], X, Y, ang); return
        pega(cv, cam, e["a"], X, Y, ang)
        if u > 0:
            if k == "cepillo": m = m_cepillo(cam, X, Y, min(1, u))
            else:
                fx, fy = e["foco"]; px, py = P2(cam, X + (fx - .5) * AF, Y + (fy - .5) * AF * 4 / 3); m = m_agujero(px, py, 1250 * cam[2] * min(1.15, u) ** 1.7, e["id"])
            cambia(cv, cam, e["a"], e["b"], X, Y, ang, m)
    elif k == "video":
        n = 197 if e["n"] == "sucio" else 93; i = min(n, max(1, f - e["t0"] + 1)); im = cuadro(e["n"], i)
        S["_v"] = ([np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])], e["ancho"] / 720); pega(cv, cam, "sombra", X + 10, Y + 14, ang, e["ancho"] / 720); pega(cv, cam, "_v", X, Y, ang)
    elif k == "aro":
        a, b = P2(cam, e["x"], e["y"]); z = cam[2]
        if -400 < a < W + 400 and -400 < b < H + 400: ink(cv, base.circle(a, b, e["rx"] * z, e["ry"] * z, seed=e["seed"]), min(1, (t + 2) / 11), sf, weight=e["w"] * z, key=("aro", e["id"]), color=np.float32(e["color"]))
    elif k == "flecha":
        a, y0 = P2(cam, e["x"], e["y0"]); _, y1 = P2(cam, 0, e["y1"])
        if -200 < a < W + 200: ink(cv, base.arrow([(a, y0), (a + 26, (y0 * 2 + y1) / 3), (a - 22, (y0 + y1 * 2) / 3), (a, y1)], head=46), min(1, (t + 2) / 14), sf, weight=17, key=("fl", e["id"]), color=np.float32(NARANJA))
    elif k == "polvo":
        r = _warp(cam, "polvo", X, Y, 0, 1)
        if r is not None:
            im, x0, y0 = r; h = im.shape[0]; yy = (np.arange(h) / h)[:, None]; a = im[..., 3] / 255 * np.clip((min(1, t / 12) * 1.25 - yy) * 9, 0, 1); d = cv[y0:y0 + h, x0:x0 + im.shape[1]]; d[:] = d * (1 - a[..., None]) + im[..., :3] * a[..., None]
    elif k == "termo":
        u = (f - e.get("t0", e["at"])) / max(1, e["t1"] - e.get("t0", e["at"])); pega(cv, cam, f"termo_{int(min(1, max(0, u)) * 25)}", X, Y, 0, s)
    elif k == "giro": pega(cv, cam, e["n"], X + OFF[0], Y + OFF[1], -(f - STARTS[7]) * 19 if f < C["apague"] else -(C["apague"] - STARTS[7]) * 19 - 60 * (1 - .9 ** (f - C["apague"])))
    elif k == "pasta":
        u = ease_out(t / 12); a, b = P2(cam, X, Y); w_, h_ = 200 * u * cam[2], (24 if f < C["disi5"] else 12) * cam[2]
        if u > 0: cv2.ellipse(cv, (int(a), int(b)), (int(w_), int(h_ + 3)), 0, 180, 360, tuple(float(v) for v in TINTA), -1, cv2.LINE_AA); cv2.ellipse(cv, (int(a), int(b)), (max(1, int(w_ - 4)), int(h_)), 0, 180, 360, tuple(float(v) for v in NARANJA), -1, cv2.LINE_AA)
    elif k == "baja":
        u = ease(t / max(6, C["disi5"] + 2 - e["at"])); pega(cv, cam, e["n"], X, Y - 74 - 700 * (1 - u))
    elif k == "sello": pega(cv, cam, "sello", X, Y, ang, 1.25 if t < 2 else 1, mult=False)
    elif k == "fixie":
        n = FX[min(t // 2, len(FX) - 1)] if FX else "fixie"; pega(cv, cam, n, X, Y, 0, s)


OFF, FX, PAPEL = [0, 0], [], {}


def setup():
    for n in ("disip_antes", "disip_despues", "intel_antes", "intel_despues", "amd_antes", "amd_despues", "pasta_vieja", "pasta_limpia"): foto(n)
    guarda("hoja", grid_panel(1000, 1330, 12))
    ch, di = il.recortar(il.leer("chip.png")), il.recortar(il.leer("disipador.png")); guarda("chip", base.color_piece(ch, E_CHIP, edge=5)["img"]); guarda("disipador", base.color_piece(di, E_CHIP, edge=5)["img"])
    solo = di.copy(); hh = solo.shape[0]; solo[hh - 163:] = 0; solo[hh - 300:, :375] = 0; solo[hh - 300:, 1475:] = 0; pad = base.color_piece(di, E_CHIP, edge=5)["img"].shape; so = base.color_piece(solo, E_CHIP, edge=5)["img"]; guarda("disipador_solo", so)
    d = S["disipador"][0][0].astype(np.float32); h, w = d.shape[:2]; r = np.random.default_rng(4); g = sum(k * cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), s) * s for s, k in ((2, .7), (6, 1), (18, 1.1)))
    g /= g.std(); yy = np.linspace(0, 1, h)[:, None]; a = np.clip((g + 1.9 - 1.6 * yy) * 1.6, 0, 1) * (yy < .86) * (d[..., 3] > 250); col = np.float32([178, 156, 128]) * (1 + .10 * cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.2)[..., None] * 2 + .05 * g[..., None])
    guarda("polvo", to_rgba(col, a.astype(np.float32) * .97))
    marco, aspas, off = il.ventilador_partes(); ef = 760 / marco.shape[1]; guarda("cooler", base.color_piece(marco, ef, edge=6)["img"]); guarda("aspas", base.color_piece(aspas, ef, edge=1)["img"]); OFF[:] = [off[0] * ef, off[1] * ef]
    for k, im in enumerate(il.termo_niveles(26)[0]): guarda(f"termo_{k}", base.color_piece(im, 820 / 1844, edge=7, seed=4)["img"])
    m = np.zeros((1400, 840), np.float32); m[50:-50, 50:-50] = .5; guarda("sombra", solid(1400, 840, (10, 24, 32), cv2.GaussianBlur(m, (0, 0), 13)))
    s = sello("LIMPIAS", 150, ROJO); im = np.float32(MARFIL) * np.ones(s.shape[:2] + (3,), np.float32); a = s[..., 3:4]; im = im * (1 - a) + s[..., :3] * a; sh = sheet(s.shape[1] - 20, s.shape[0] - 20, np.float32(MARFIL), 8, deckle=4); b = np.zeros(sh.shape[:2] + (3,), np.float32); b[:] = sh[..., :3]; y0, x0 = 16, 16; b[y0:y0 + s.shape[0], x0:x0 + s.shape[1]] = im * 1.0; guarda("sello", to_rgba(b, sh[..., 3]))
    for r_ in (17,): guarda("chinche", _chinche(26, ROJO))
    fx = base.fixie_seq(os.environ.get("FIXIE_DIR", os.path.join(HERE, "fixie")), scale=.52, vaivenes=6); FX[:] = fx
    for n in set(fx): guarda(n, base.P[n]["img"])
    guarda("fixie", base.color_piece(os.path.join(HERE, "fixie_pulgar.png"), .52)["img"])
    HILOS.clear(); historia(); RUTA[:] = ruta()
    c = corcho(3, False).astype(np.uint8); PAPEL["c"] = [c] + [cv2.resize(c, None, fx=.5 ** i, fy=.5 ** i, interpolation=cv2.INTER_AREA) for i in (1, 2)]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); PAPEL["mota"] = [solid(q * 10, q * 10, (232, 216, 190), np.exp(-((np.mgrid[0:q * 10, 0:q * 10] - q * 5) ** 2).sum(0) / (2 * (q * 1.5) ** 2)).astype(np.float32)) for q in (3, 5, 9)]; PAPEL["v"] = (1.03 - .5 * (((xx - W / 2) / W) ** 2 + ((yy - H * .48) / H) ** 2))[..., None]


def frame(f):
    cam = camara(f); cx, cy, z = cam; i = 0 if z > .75 else 1 if z > .4 else 2; t = PAPEL["c"][i]; k = z * 2 ** i
    cv = cv2.warpAffine(t, np.float32([[k, 0, W / 2 - cx * z], [0, k, H / 2 - cy * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    bajo = [e for e in EL if not e.get("alto") and e["kind"] not in ("aro", "flecha", "sello", "fixie", "polvo")]; alto = [e for e in EL if e.get("alto") or e["kind"] in ("aro", "flecha", "sello", "fixie", "polvo")]
    m = (W / z / 2 + 760, H / z / 2 + 900); ver = lambda e: abs(e["X"] - cx) < m[0] and abs(e["Y"] - cy) < m[1]
    for e in bajo:
        if ver(e): dibuja(e, cv, cam, f)
    for a, b, at in HILOS:
        u = ease((f - at + 1) / 14)
        if u <= 0: continue
        p, q = P2(cam, *alfiler(a)), P2(cam, *alfiler(b))
        if max(p[0], q[0]) > -60 and min(p[0], q[0]) < W + 60 and max(p[1], q[1]) > -60 and min(p[1], q[1]) < H + 60: hilo(cv, p, q, u, grosor=max(3, int(8 * z)), panza=.045)
    for n in ST:
        if n == "K": continue
        x, y = alfiler(n); pega(cv, cam, "chinche", x, y)
    for e in sorted(alto, key=lambda e: (e["kind"] not in ("aro", "flecha", "polvo"), e["at"])):
        if ver(e): dibuja(e, cv, cam, f)
    lim = C["volvio"]
    if f < lim:
        rr = np.random.default_rng(8); op = min(1, (lim - f) / 20)
        for j in range(16):
            a, b, d, v = rr.uniform(0, 1), rr.uniform(0, 1), rr.uniform(1.4, 2.2), rr.uniform(.4, 1.3)
            px = (a * 1500 - cx * z * d + f * v * 1.3 + 30 * math.sin(f / 23 + j)) % 1400 - 160; py = (b * 2200 - cy * z * d + f * v + 20 * math.sin(f / 31 + j)) % 2200 - 140
            mo = PAPEL["mota"][j % 3]; blend(cv, mo, px, py, opacity=.55 * op)
    cv *= PAPEL["v"]
    return np.clip(cv, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    import time; t0 = time.time(); setup(); print("setup", round(time.time() - t0, 1)); fs = [int(x) for x in sys.argv[1].split(",")]; ims = []
    t0 = time.time()
    for x in fs:
        im = cv2.resize(cv2.cvtColor(frame(x), cv2.COLOR_RGB2BGR), (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(im, str(x), (6, 566), 0, .6, (0, 0, 255), 2); ims.append(im)
    print("por cuadro", round((time.time() - t0) / len(fs), 2)); n = 6
    while len(ims) % n: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]))
