"""Ejemplo TECNOFIX: "El cerebro de la Play 3 se diseñó en Texas". Mapa grabado del Pacífico, cámara con keyframes,
recortes de papel pegados a lugares, tinta de marcador, letras recortadas. Vertical 1080x1920.
Para otra historia: cambiá lugares, KEYS (cámara), PINTAR (regiones naranjas) y build() (cada beat)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import math
import numpy as np, cv2
from lib import *
import figures as fg
import atlas
import scene as base

cue, STARTS, DUR = base.cue, base.STARTS, base.DUR
SFX = []


def sfx(name, at, vol=1.0): SFX.append((name, int(at), vol))


A = atlas
MIPS = CAPAS = None
PAPER = SPECKS = None
P = base.P

# lugares
TOK = (139.69, 35.69); AUS = (-97.74, 30.27); VA = (-60.71, -27.57)


# ------------------------------------------------------------------ cámara
def C(lon, lat, z):
    x, y = A.M(lon, lat); return (x, y, z)


JAP = C(140, 33.5, 0.95); JAP2 = C(140, 33.5, 1.05)
MEDIO1 = C(-165, 44, 0.42)
AUS1 = C(-99, 27.5, 0.85); AUS2 = C(-99, 27.5, 1.0); AUS3 = C(-99, 27.5, 1.25)
MEDIO2 = C(-170, 38, 0.42)
MEDIO3 = C(-140, -8, 0.4)
VIL = C(-61.5, -31.5, 0.95); VIL2 = C(-61.5, -31.5, 1.12)

KEYS = [(0, JAP), (STARTS[1], JAP2), (cue(1, "armaron", 0), MEDIO1), (cue(1, "austin", -2), AUS1),
        (STARTS[2], AUS1), (cue(2, "chip", 0), AUS2), (STARTS[4], AUS3),
        (STARTS[4] + 22, MEDIO2), (cue(4, "japon", -4), JAP), (STARTS[5], JAP2),
        (STARTS[5] + 24, MEDIO3), (cue(5, "taller", -6), VIL), (DUR, VIL2)]


def _clamp(c):
    """La cámara nunca muestra tablero vacío más allá del borde del mapa."""
    x, y, z = c; hw, hh = W / 2 / z, H / 2 / z
    x = A.MW / 2 if A.MW < 2 * hw else min(max(x, hw), A.MW - hw)
    y = A.MH / 2 if A.MH < 2 * hh else min(max(y, hh), A.MH - hh)
    return (x, y, z)


def cam(f):
    for (f0, a), (f1, b) in zip(KEYS, KEYS[1:]):
        if f0 <= f <= f1:
            t = ease((f - f0) / max(1, f1 - f0))
            z = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * t)
            return _clamp((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z))
    return _clamp(KEYS[-1][1])


def S(lon, lat, c, dx=0, dy=0):
    x, y = A.M(lon, lat)
    return ((x - c[0]) * c[2] + W / 2 + dx, (y - c[1]) * c[2] + H / 2 + dy)


# región -> (frame en que se pinta, latitud sur, latitud norte) ; se pinta de sur a norte
PINTAR = {}


def draw_map(cv, c, f):
    cx, cy, z = c
    L = int(min(3, max(0, math.floor(math.log2(1 / z) + 0.15))))
    sL = 0.5 ** L; Az = z / sL
    Mx = np.float32([[Az, 0, W / 2 - cx * z], [0, Az, H / 2 - cy * z]])
    g = cv2.warpAffine(MIPS[L], Mx, (W, H), flags=cv2.INTER_LINEAR, borderValue=255).astype(np.float32) / 255
    cv[:] = BOARD[None, None] * g[..., None] + INK[None, None] * (1 - g[..., None])
    for nombre, (t0, la0, la1) in PINTAR.items():
        if f < t0: continue
        YA, YS = CAPAS[nombre]
        My = np.float32([[z * 2, 0, W / 2 - cx * z], [0, z * 2, H / 2 - cy * z]])
        a = cv2.warpAffine(YA, My, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
        if a.max() <= 0: continue
        sh = cv2.warpAffine(YS, My, (W, H), flags=cv2.INTER_LINEAR, borderValue=1)
        p = min(1, (f - t0) / 16)
        if p < 1:
            y_lo = A.M(0, la0)[1]; y_hi = A.M(0, la1)[1]; thr = y_lo + (y_hi - y_lo) * p
            ys = (np.arange(H, dtype=np.float32) - H / 2) / z + cy
            a = a * np.clip((ys[:, None] - thr) / 40 + 0.5, 0, 1)
        a = (a * 0.9)[..., None]
        col = YEL[None, None] / 255 * sh[..., None]
        cv[:] = cv * (1 - a) + cv * col * a


# ------------------------------------------------------------------ elementos
def E(kind, at, **k):
    k.update(kind=kind, at=int(at)); return k


def anchor(el, c):
    if "ll" in el: return S(*el["ll"], c, el.get("dx", 0), el.get("dy", 0))
    return el["x"], el["y"]


def draw_el(el, cv, f, c):
    at = el["at"]
    if f < at or f >= el.get("until", 10 ** 9): return
    t = f - at; key = el["id"]
    bx, by, br = boil(key, f, el.get("boil", 1.3))
    k = el["kind"]
    if k in ("piece", "sheet", "fig"):
        x, y = anchor(el, c)
        if x < -700 or x > W + 700 or y < -700 or y > H + 700: return
        if k == "piece" and el.get("seq"): img = P[el["seq"][min(t // 2, len(el["seq"]) - 1)]]["img"]
        elif k == "piece": img = P[el["name"]]["img"]
        elif k == "sheet": img = base.plain_sheet(el["w"], el["h"], el.get("seed", 3), el.get("color", "beige"))
        else: img = base.fig_tag(el["text"], el.get("size", 24))
        sc = (slap(t) if el.get("slap", True) else 1.0) * el.get("scale", 1.0)
        place(cv, img, x + bx, y + by, el.get("ang", 0) + br, sc)
    elif k == "title":
        x, y = anchor(el, c); n = int(t * el.get("cps", 1.0)) + 1
        draw_text(cv, el["text"], x, y, el.get("font", "serifb"), el["size"], n=n, spacing=el.get("sp", 0), anchor=el.get("anchor", "lt"))
    elif k == "note":
        x, y = anchor(el, c); lines = el["text"].split("\n"); n = int(t * 1.3) + 1
        for i, l in enumerate(lines):
            draw_text(cv, l, x + bx * .5, y + i * el["size"] * 1.05 + by * .5, "marker", el["size"], n=n, ang=el.get("ang", 0), color=el.get("color", INK))
            n -= len(l)
            if n <= 0: break
    elif k == "ink":
        dur = el.get("dur", 12); frac = min(1.0, (t + 1) / dur)
        if "path" in el:
            pts = [S(lo, la, c) for lo, la in el["path"]]
            st = [spline(pts, 30)]
            if el.get("arrow"): st = arrow_strokes(st[0], el.get("head", 26))
        elif "circle" in el:
            x, y = S(*el["circle"], c, el.get("dx", 0), el.get("dy", 0)); rx, ry = el["r"]
            st = [ellipse_pts(x, y, rx, ry, seed=el.get("seed", 1))]
        elif "ring" in el:
            x, y = el["ring"]; rx, ry = el["r"]
            st = [ellipse_pts(x, y, rx, ry, seed=el.get("seed", 1))]
        elif "cross" in el:
            x, y = S(*el["cross"], c) if el.get("geo", True) else el["cross"]; r = el.get("r", 22)
            st = [np.array([(x - r, y - r), (x + r, y + r)]), np.array([(x + r, y - r), (x - r, y + r)])]
        else:
            st = [spline(el["pts"], 20)]
        ink(cv, st, frac, f, weight=el.get("w", 5), key=key, color=el.get("color", INK), kind=el.get("style", "marker"), dashed=el.get("dashed", False))
    elif k == "ransom":
        x, y = anchor(el, c)
        ransom(cv, el["text"], x, y, el["size"], f, at, seed=el.get("seed", 3), every=el.get("every", 3), maxw=el.get("maxw", 900))


def card(b, lines, until, note=None, fig=None, size=78):
    """Tarjeta de título arriba (zona de lectura): hoja beige con líneas tipeadas en Space Grotesk."""
    s = STARTS[b]
    h = 70 + len(lines) * (size + 14) + (size + 10 if note else 0)
    els = [E("sheet", s, x=540, y=200 + h / 2, w=900, h=h, seed=80 + b, ang=-1.0, until=until),
           E("fig", s + 2, x=200, y=208, text=fig or f"FIG. {b + 1:02d}", until=until)]
    for i, (text, at) in enumerate(lines):
        els.append(E("title", at, x=130, y=245 + i * (size + 14), text=text, size=size, until=until))
    if note:
        els.append(E("note", note[1], x=140, y=245 + len(lines) * (size + 14), text=note[0], size=size - 6, ang=-3, until=until))
    return els


FIXIE_DIR = os.environ.get("FIXIE_DIR", os.path.join(HERE, "fixie"))
FIXIE_SEQ = []


def fixie_seq():
    """Fixie animado en el CTA: salta (P25), levanta el pulgar (P27) y queda con un vaivén del pulgar.
    Cuadros de `node fixie.cjs png P25 DIR` y `png P27 DIR` (1080x1350). Animado en dos. Sin la carpeta: recorte fijo."""
    if not os.path.exists(os.path.join(FIXIE_DIR, "Fixie_P27_0036.png")): return []
    pasos = [("P25", i) for i in range(0, 57, 2)] + [("P27", i) for i in range(8, 37, 2)]
    vaiven = [("P27", i) for i in (38, 40, 42, 44, 46, 44, 42, 40, 38, 36)]
    pasos += vaiven * 4
    nombres = []
    for clip, i in pasos:
        n = f"fx_{clip}_{i}"
        if n not in P:
            im = cv2.imread(os.path.join(FIXIE_DIR, f"Fixie_{clip}_{i:04d}.png"), cv2.IMREAD_UNCHANGED)[87:1212, 41:998]
            P[n] = base.color_piece(np.ascontiguousarray(im), 0.78)
        nombres.append(n)
    return nombres


def build():
    global MIPS, CAPAS
    base.build_pieces()
    for name, pic, sc, kw in [("consola", fg.console(), 0.72, {}), ("consola_s", fg.console(), 0.42, {}),
                              ("chip", fg.chip(), 0.86, {}), ("bolsa", fg.money_bag(False), 1.1, {})]:
        P[name] = base.piece_from(pic, sc, **kw)
    P["fixie"] = base.color_piece(os.environ.get("FIXIE_PNG", os.path.join(HERE, "fixie_pulgar.png")), 0.78)
    FIXIE_SEQ.clear(); FIXIE_SEQ.extend(fixie_seq())
    MIPS, CAPAS = atlas.build()
    PINTAR.update({"japon": (6, 30, 46), "texas": (cue(1, "austin", -4), 25.5, 36.7), "argentina": (cue(5, "taller", -4), -55, -21.5)})
    els = []
    # ---- beat 1: ¿el cerebro de la Play 3 se diseñó en Texas?
    e1 = STARTS[1]
    els += card(0, [("La Play 3", 4), ("es japonesa.", cue(0, "japonesa", -4))], e1)
    els += [
        E("piece", 3, name="consola", ll=TOK, dx=-60, dy=420, ang=-4, until=e1 + 16),
        E("fig", cue(0, "sony", -2), ll=TOK, dx=170, dy=40, text="SONY · TOKIO", size=30, until=e1),
        E("note", cue(0, "cerebro", -4), x=720, y=1120, text="pero el\ncerebro...", size=64, ang=-6, until=e1),
        E("sheet", cue(0, "texas", -12), x=540, y=1460, w=820, h=210, seed=31, ang=1.2, until=e1 + 16),
        E("ransom", cue(0, "texas", -8), x=540, y=1460, text="¡TEXAS!", size=140, seed=5, every=2, until=e1 + 16),
    ]
    # ---- beat 2: 2001, Sony, Toshiba e IBM en Austin, a 10.540 km de Tokio
    e2 = STARTS[2]; s2 = STARTS[1]
    arco = [TOK, (160, 45), (-170, 51), (-140, 47), (-115, 38), AUS]
    els += card(1, [("El chip:", s2 + 4), ("Austin, Texas, 2001.", cue(1, "dos", -6))], e2)
    els += [
        E("fig", cue(1, "sony", -2), x=250, y=560, text="SONY", size=34, ang=-3, until=e2),
        E("fig", cue(1, "toshiba", -2), x=540, y=560, text="TOSHIBA", size=34, ang=2, until=e2),
        E("fig", cue(1, "b", -6), x=830, y=560, text="IBM", size=34, ang=-2, until=e2),
        E("ink", s2 + 6, path=arco, dashed=True, w=6, dur=cue(1, "austin", 2) - s2 - 6, arrow=True, until=STARTS[3]),
        E("ink", cue(1, "austin", 2), circle=AUS, r=(56, 44), seed=3, w=6, dur=10, until=e2 + 20),
        E("fig", cue(1, "austin", 6), ll=AUS, dx=40, dy=90, text="AUSTIN", size=30, until=STARTS[4]),
        E("fig", cue(1, "diez", -4), x=420, y=690, text="10.540 KM DE TOKIO", size=30, ang=-4, until=e2),
    ]
    # ---- beat 3: US$ 400 millones para un solo chip: el Cell
    e3 = STARTS[3]; s3 = STARTS[2]
    els += card(2, [("US$ 400 millones", cue(2, "cuatrocientos", -6)), ("para un chip.", cue(2, "chip", -6))], e3)
    els += [
        E("piece", cue(2, "dolares", -4), name="bolsa", ll=AUS, dx=250, dy=240, ang=6, until=cue(2, "chip", 0)),
        E("sheet", cue(2, "cuatrocientos", -8), x=540, y=1460, w=940, h=200, seed=55, ang=-1.0, until=cue(2, "chip", 0)),
        E("ransom", cue(2, "cuatrocientos", -4), x=540, y=1460, text="US$400.000.000", size=96, seed=4, every=2, maxw=820, until=cue(2, "chip", 0)),
        E("piece", cue(2, "chip", -2), name="chip", x=540, y=1000, ang=-2, boil=0.8, until=STARTS[4]),
        E("fig", cue(2, "cell", -2), x=540, y=650, text="EL  CELL", size=44, ang=2, until=STARTS[4]),
    ]
    # ---- beat 4: 8 núcleos; 1 apagado de fábrica, 1 para el sistema, 6 para los juegos
    e4 = STARTS[4]; s4 = STARTS[3]
    cx, cy, ca = 540, 1000, -2
    spe = [base.pt("chip", cx, cy, ca, f"spe{i}") for i in range(8)]
    els += card(3, [("8 núcleos.", cue(3, "ocho", -4)), ("6 para jugar.", cue(3, "seis", -6))], e4)
    els += [
        E("ink", cue(3, "nucleos", 0), pts=[(spe[0][0] - 40, spe[0][1]), (spe[3][0] + 40, spe[3][1])], w=60, color=YEL, style="highlight", dur=8, until=e4),
        E("ink", cue(3, "nucleos", 6), pts=[(spe[4][0] - 40, spe[4][1]), (spe[7][0] + 40, spe[7][1])], w=60, color=YEL, style="highlight", dur=8, until=e4),
        E("ink", cue(3, "apagado", -2), cross=spe[7], geo=False, r=34, w=9, dur=6, until=e4),
        E("fig", cue(3, "apagado", 2), x=790, y=1340, text="APAGADO", size=30, ang=4, until=e4),
        E("ink", cue(3, "sistema", -6), ring=spe[6], r=(48, 66), seed=5, w=7, dur=8, until=e4),
        E("fig", cue(3, "sistema", -2), x=300, y=1340, text="SISTEMA", size=30, ang=-3, until=e4),
        E("sheet", cue(3, "seis", -8), x=540, y=1520, w=760, h=190, seed=56, ang=1.0, until=e4),
        E("ransom", cue(3, "seis", -4), x=540, y=1520, text="6 PARA JUGAR", size=86, seed=7, every=2, until=e4),
        E("note", cue(3, "fabrica", 2), x=730, y=1420, text="de fábrica", size=56, ang=-5, until=cue(3, "sistema", -8)),
    ]
    # ---- beat 5: noviembre de 2006 en Japón, más de 87 millones
    e5 = STARTS[5]; s5 = STARTS[4]
    els += card(4, [("Noviembre", s5 + 6), ("de 2006.", cue(4, "noviembre", 6))], e5)
    els += [
        E("ink", cue(4, "japon", 0), circle=TOK, r=(54, 42), seed=11, w=6, dur=10, until=e5),
        E("fig", cue(4, "japon", 4), ll=TOK, dx=-60, dy=-110, text="TOKIO · 11/11/2006", size=30, ang=-3, until=e5),
        E("piece", cue(4, "vendieron", -2), name="consola_s", ll=TOK, dx=-200, dy=330, ang=-6, until=e5),
        E("piece", cue(4, "vendieron", 4), name="consola_s", ll=TOK, dx=110, dy=380, ang=5, until=e5),
        E("piece", cue(4, "vendieron", 10), name="consola_s", ll=TOK, dx=-60, dy=500, ang=-2, until=e5),
        E("sheet", cue(4, "ochenta", -8), x=540, y=1500, w=900, h=200, seed=57, ang=-1.2, until=e5),
        E("ransom", cue(4, "ochenta", -4), x=540, y=1500, text="+87 MILLONES", size=100, seed=9, every=2, until=e5),
    ]
    # ---- beat 6: casi 20 años después, todavía llegan al taller en Villa Ángela
    e6 = STARTS[6]; s6 = STARTS[5]
    viaje = [TOK, (175, 12), (-150, -12), (-110, -28), (-80, -31), VA]
    els += card(5, [("20 años después:", s6 + 4)], e6, note=("¡todavía llegan!", cue(5, "todavia", -2)))
    els += [
        E("ink", s6 + 8, path=viaje, dashed=True, w=6, dur=cue(5, "taller", -2) - s6 - 8, arrow=True, until=DUR + 1),
        E("ink", cue(5, "villa", -2), circle=VA, r=(54, 42), seed=13, w=6, dur=10, until=DUR + 1),
        E("fig", cue(5, "villa", 2), ll=VA, dx=-30, dy=90, text="VILLA ÁNGELA · CHACO", size=30, ang=-2, until=DUR + 1),
        E("piece", cue(5, "llegan", 0), name="consola", ll=VA, dx=40, dy=420, ang=4, until=e6),
    ]
    # ---- beat 7: si tu Play 3 anda mal, escribinos
    s7 = STARTS[6]
    els += card(6, [("Play 3 · 4 · 5", s7 + 4), ("y otras consolas.", cue(6, "otras", -4))], DUR + 1, fig="TECNOFIX")
    fin_c = cue(6, "si", -4)
    for n, (x, y, a) in enumerate([(250, 1430, -5), (540, 1370, 3), (830, 1430, -2)]):
        els += [E("piece", cue(6, "play", -2, nth=n), name="consola_s", x=x, y=y, ang=a, until=fin_c),
                E("fig", cue(6, "play", 4, nth=n), x=x, y=y + 120, text=f"PLAY {n + 3}", size=30, ang=-a, until=fin_c)]
    els += [E("note", cue(6, "otras", 0), x=560, y=1700, text="¡y más!", size=72, ang=-4, until=fin_c)]
    els += [
        (E("piece", fin_c, name="fixie", x=544, y=931, ang=-2, boil=0.8, seq=FIXIE_SEQ) if FIXIE_SEQ
         else E("piece", fin_c, name="fixie", x=560, y=960, ang=-2, boil=0.8)),
        E("sheet", cue(6, "escribinos", -8), x=540, y=1440, w=900, h=200, seed=90, ang=0.8),
        E("ransom", cue(6, "escribinos", -4), x=540, y=1440, text="ESCRIBINOS", size=104, seed=6, every=2),
        E("fig", cue(6, "escribinos", 14), x=540, y=1572, text="@TECNO_FIXVA · WHATSAPP", size=30),
        E("ink", cue(6, "escribinos", 22), pts=[(200, 1520), (540, 1513), (880, 1522)], w=22, color=YEL, style="highlight", dur=10),
    ]
    for i, e in enumerate(els): e["id"] = ("m", i)
    for e in els:
        k, at = e["kind"], e["at"]
        if e.get("silent"): continue
        if k == "piece" and e.get("slap", True): sfx("slap", at, 0.5)
        elif k in ("sheet", "fig"): sfx("slap", at, 0.35)
        elif k == "title": sfx("type", at, 0.4)
        elif k == "note": sfx("marker", at, 0.5)
        elif k == "ink": sfx("scribble" if e.get("style") == "highlight" else "marker", at, 0.4)
        elif k == "ransom":
            for i, ch in enumerate(e["text"]):
                if ch not in " .,": sfx("slap", at + i * e.get("every", 3), 0.3)
    for (f0, a), (f1, b) in zip(KEYS, KEYS[1:]):
        if a != b and f1 - f0 > 12 and abs(a[2] - b[2]) + abs(a[0] - b[0]) / 2000 > 0.2: sfx("whoosh", f0, 0.45)
    for t0, *_ in PINTAR.values(): sfx("scribble", t0, 0.4)
    return els


ELS = []


def frame(f):
    global PAPER, SPECKS, ELS
    if PAPER is None:
        PAPER = make_paper(); SPECKS = [make_specks(s) for s in (1, 2, 3)]
    sf = (f // 2) * 2
    c = cam(sf)
    cv = np.empty((H, W, 3), np.float32)
    draw_map(cv, c, sf)
    for el in ELS: draw_el(el, cv, sf, c)
    cv *= PAPER[..., None]
    cv *= SPECKS[(f // 8) % 3][..., None] * 0.35 + 0.65
    return np.clip(cv, 0, 255).astype(np.uint8)


def setup():
    global ELS
    ELS = build()
