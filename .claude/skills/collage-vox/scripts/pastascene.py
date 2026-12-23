"""TECNOFIX EXPLICA · La pasta térmica, en estilo Vox (modo tablero, sin mapa).
Voz: la del reel original (Vihan, con 1,8 s de pausa después de la frase 7). Cada beat es una frase.
  python3 timing.py tiempos.json && python3 sheet_tablero.py ... / ESCENA=pastascene python3 render.py"""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, cv2
from lib import *
import figures as fg
import ilustraciones as il
import scene as base
from scene import E, P, draw_el, add_sfx_for, circle, arrow, cue, STARTS, DUR

from raiz import RAIZ
FOTOS = os.environ.get("FOTOS", os.path.join(RAIZ, "TECNOFIX_R05/09_Publicaciones/REEL_limpieza_ps3/fotos"))
FIXIE_DIR = os.environ.get("FIXIE_DIR", os.path.join(HERE, "fixie"))
SFX = base.SFX
BEATS = []
WIPE = {1: "wipe", 5: "wipe", 6: "wipe", 7: "wipe"}
WIPE_STROKES = [spline([(-100, 80 + i * 260), (300, 30 + i * 260 + 90), (700, 140 + i * 260), (1180, 60 + i * 260)], 14) for i in range(8)]


def card(b, lines, fig=None, size=78, until=None):
    s = STARTS[b]; h = 70 + len(lines) * (size + 14)
    els = [E("sheet", s, x=540, y=200 + h / 2, w=900, h=h, seed=80 + b, ang=-1.0, silent=True),
           E("fig", s + 2, x=200, y=208, text=fig or f"FIG. {b + 1:02d}", silent=True)]
    for i, (text, at) in enumerate(lines):
        els.append(E("title", at, x=130, y=245 + i * (size + 14), text=text, size=size, font="serifb"))
    if until:
        for e in els: e["until"] = until
    return els


# ------------------------------------------------------------------ lupa: las dos superficies de cerca
ZX0, ZX1 = 150, 930
ZTOP, ZBOT = 640, 1480
XS = np.arange(ZX0, ZX1 + 1, 4)


def _rugosa(seed, base_y, amp):
    r = np.random.default_rng(seed); y = np.full(XS.shape, float(base_y))
    for per, a in ((140, 1.0), (63, 0.7), (29, 0.45), (13, 0.25)):
        y += amp * a * np.sin(XS * 2 * math.pi / per + r.uniform(0, 6.28)) * r.uniform(0.6, 1.0)
    return y


YT = _rugosa(5, 1030, 16)            # borde de abajo del disipador
YB = _rugosa(9, 1112, 16)            # borde de arriba del chip
YT = np.minimum(YT, YB - 2)          # donde se tocan
GAP = YB - YT


def _huecos(n=3):
    """Centros de los huecos más grandes, bien separados."""
    idx = np.argsort(-GAP); out = []
    for i in idx:
        if all(abs(XS[i] - XS[j]) > 190 for j in out) and 230 < XS[i] < 850: out.append(i)
        if len(out) == n: break
    return [(int(XS[i]), int((YT[i] + YB[i]) / 2)) for i in sorted(out, key=lambda i: XS[i])]


HUECOS = _huecos()
GRIETAS = [260, 470, 640, 820]       # x de las grietas cuando la pasta se seca


def _poly(top, bot):
    return np.array(list(zip(XS, top)) + list(zip(XS[::-1], bot[::-1])), np.int32)


def _hatch(cv, mask, color, step=18, ang=1, w=2):
    lay = np.zeros(mask.shape, np.uint8)
    for k in range(-H, W + H, step): cv2.line(lay, (k, 0), (k + ang * H, H), 255, w, cv2.LINE_AA)
    m = (lay.astype(np.float32) / 255) * mask
    cv[:] = cv * (1 - m[..., None]) + color * m[..., None]


def zoom(cv, f, t, pasta=None, grietas=None):
    """Corte ampliado: disipador arriba, chip abajo, aire o pasta en el medio. pasta=(inicio, dur), grietas=inicio."""
    mt = np.zeros((H, W), np.uint8); mb = np.zeros((H, W), np.uint8)
    cv2.fillPoly(mt, [_poly(np.full(XS.shape, ZTOP), YT)], 255)
    cv2.fillPoly(mb, [_poly(YB, np.full(XS.shape, ZBOT))], 255)
    mt = mt.astype(np.float32) / 255; mb = mb.astype(np.float32) / 255
    metal = np.array([214, 218, 220], np.float32); chipc = np.array([62, 84, 98], np.float32)
    cv[:] = cv * (1 - mt[..., None]) + metal * mt[..., None]; _hatch(cv, mt, INK * 0.9 + metal * 0.1, 22, 1, 2)
    cv[:] = cv * (1 - mb[..., None]) + chipc * mb[..., None]; _hatch(cv, mb, INK, 16, -1, 2)
    if pasta and f >= pasta[0]:
        reach = ZX0 + (ZX1 - ZX0) * min(1, (f - pasta[0] + 2) / pasta[1])
        mp = np.zeros((H, W), np.uint8)
        cv2.fillPoly(mp, [_poly(YT, YB)], 255)
        mp[:, int(reach):] = 0
        if grietas and f >= grietas:
            k = min(1, (f - grietas + 2) / 12)
            for i, gx in enumerate(GRIETAS):
                r = np.random.default_rng(40 + i)
                pts = [(gx + int(r.normal(0, 9)), int(y)) for y in np.linspace(ZTOP + 330, ZBOT - 300, 8)]
                cv2.polylines(mp, [np.array(pts, np.int32)], False, 0, int(4 + 26 * k), cv2.LINE_AA)
        mp = cv2.GaussianBlur(mp.astype(np.float32) / 255, (0, 0), 1.2)
        cv[:] = cv * (1 - mp[..., None]) + YEL * mp[..., None]
    for y in (YT, YB):
        cv2.polylines(cv, [np.array(list(zip(XS, y)), np.int32)], False, tuple(float(c) for c in INK), 5, cv2.LINE_AA)


def subida(x, y0, y1):
    return arrow([(x, y0), (x + 8, (y0 + y1) / 2), (x - 4, y1)], head=24)


# ------------------------------------------------------------------ beats
def b0():   # ¿Tu compu o tu consola se calienta y se apaga sola? ... la pasta térmica.
    s = STARTS[0]
    els = card(0, [("¿Se calienta y", s + 3), ("se apaga sola?", cue(0, "calienta", -2))])
    els += [
        E("block", 2, x=540, y=1080, w=980, h=1060, seed=11, ang=-2),
        E("piece", 3, name="notebook", x=330, y=820, ang=-4, boil=1.0),
        E("piece", cue(0, "consola", -4), name="consola", x=720, y=1250, ang=3, boil=1.0),
        E("ink", cue(0, "calienta", -2), strokes=[spline([(x, 590), (x + 18, 560), (x - 14, 530), (x + 10, 490)], 12) for x in (250, 330, 410)],
          w=7, dur=8, until=STARTS[1]),
        E("ink", cue(0, "calienta", 4), strokes=[spline([(x, 1080), (x + 18, 1050), (x - 14, 1020), (x + 10, 980)], 12) for x in (660, 730, 800)],
          w=7, dur=8, until=STARTS[1]),
        E("note", cue(0, "apaga", -2), text="¡se apagó!", x=130, y=1180, size=70, ang=-5),
        E("note", cue(0, "chiquito", -6), text="algo muy chiquito...", x=150, y=1440, size=56, ang=-3),
        E("sheet", cue(0, "pasta", -10), x=540, y=1660, w=960, h=210, seed=31, ang=1.0),
        E("ransom", cue(0, "pasta", -10), text="PASTA TÉRMICA", x=540, y=1660, size=110, seed=5, every=1),
    ]
    return els


def b1():   # Adentro, el procesador genera mucho calor. Arriba lleva un disipador de metal, que se encarga de sacarlo.
    s = STARTS[1]
    els = card(1, [("Adentro:", s + 4), ("chip y disipador.", cue(1, "disipador", -6))])
    els += [
        E("grid", s + 2, x=540, y=1150, w=940, h=1120, seed=12, ang=-1),
        E("piece", cue(1, "procesador", -4), name="chip", x=540, y=CHIP_Y, ang=0, boil=0.6, until=cue(1, "disipador", -4)),
        E("fig", cue(1, "procesador", 4), x=250, y=1690, text="PROCESADOR", size=34, ang=-3),
        E("ink", cue(1, "calor", -4), strokes=[spline([(x, 1450), (x + 22, 1380), (x - 18, 1300), (x + 20, 1220), (x - 14, 1140), (x + 10, 1060)], 16) for x in (400, 540, 680)],
          w=12, color=YEL, dur=10, until=cue(1, "disipador", -4)),
        E("note", cue(1, "mucho", 0), text="¡mucho calor!", x=250, y=880, size=86, ang=-4, until=cue(1, "disipador", -4)),
        E("piece", cue(1, "disipador", -4), name="disipador", x=540, y=DISIP_Y, ang=0, boil=0.6),
        E("fig", cue(1, "disipador", 4), x=830, y=700, text="DISIPADOR", size=34, ang=3),
        E("ink", cue(1, "sacarlo", -6), strokes=subida(430, 1480, 820) + subida(540, 1480, 800) + subida(650, 1480, 820), w=10, color=YEL, dur=10),
    ]
    return els


def _zoom_el(b, **k):
    return E("func", STARTS[b], fn=lambda cv, f, t: zoom(cv, f, t, **k), silent=True)


def b2():   # Pero si los mirás de muy cerca, ninguna de las dos superficies es lisa: huequitos llenos de aire...
    s = STARTS[2]
    cerca = cue(2, "cerca", -4)
    els = card(2, [("De muy cerca:", s + 4), ("no son lisas.", cue(2, "lisa", -6))])
    els += [
        E("grid", s + 2, x=540, y=1150, w=940, h=1120, seed=12, ang=-1, slap=False, silent=True, until=cerca),
        E("piece", s + 2, name="disipador", x=540, y=DISIP_Y, ang=0, boil=0.6, slap=False, until=cerca),
        E("piece", cue(2, "miras", -4), name="lupa", x=600, y=1540, ang=-8, until=cerca),
        E("sheet", cerca, x=540, y=1060, w=940, h=900, seed=33, ang=-0.6, color="paper"),
        dict(_zoom_el(2), at=cerca + 2),
        E("fig", cerca + 6, x=250, y=690, text="DISIPADOR", size=34, ang=-2),
        E("fig", cerca + 10, x=200, y=1430, text="CHIP", size=34, ang=2),
    ]
    for i, (hx, hy) in enumerate(HUECOS):
        els += [E("ink", cue(2, "huequitos", -2 + 4 * i), strokes=circle(hx, hy, 70, 52, seed=10 + i), w=6, dur=8)]
        els += [E("fig", cue(2, "aire", 2 + 4 * i), x=hx, y=hy + (110 if i % 2 else -110), text="AIRE", size=32, ang=(-1) ** i * 3)]
    els += [E("note", cue(2, "casi", -4), text="el aire casi no\ndeja pasar el calor", x=150, y=1560, size=52, ang=-3)]
    return els


def b3():   # La pasta térmica rellena esos huecos, para que el calor pase del chip al disipador sin trabas.
    s = STARTS[3]
    rel = cue(3, "rellena", -4)
    els = card(3, [("Pasta térmica:", s + 4), ("rellena los huecos.", cue(3, "huecos", -6))])
    els += [
        E("sheet", s, x=540, y=1060, w=940, h=900, seed=33, ang=-0.6, color="paper", slap=False, silent=True),
        dict(_zoom_el(3, pasta=(rel, 26)), at=s),
        E("fig", s, x=250, y=690, text="DISIPADOR", size=34, ang=-2, slap=False, silent=True),
        E("fig", s, x=200, y=1430, text="CHIP", size=34, ang=2, slap=False, silent=True),
        E("fig", cue(3, "huecos", 6), x=720, y=1200, text="PASTA TÉRMICA", size=34, ang=-2),
        E("ink", cue(3, "pase", -6), strokes=subida(330, 1420, 720) + subida(540, 1420, 700) + subida(750, 1420, 720), w=11, dur=12),
        E("note", cue(3, "trabas", -4), text="¡sin trabas!", x=560, y=1580, size=66, ang=-4),
    ]
    return els


def b4():   # Con los años, se seca y se cuartea. Vuelven los huecos... el ventilador grita... lento o se apaga.
    s = STARTS[4]
    fin_zoom = cue(4, "ventilador", -6)
    els = card(4, [("Con los años:", s + 4), ("se seca y se cuartea.", cue(4, "cuartea", -8))])
    els += [
        E("sheet", s, x=540, y=1060, w=940, h=900, seed=33, ang=-0.6, color="paper", slap=False, silent=True, until=fin_zoom),
        dict(_zoom_el(4, pasta=(s - 400, 1), grietas=cue(4, "cuartea", -2)), at=s, until=fin_zoom),
        E("fig", cue(4, "huecos", -4), x=GRIETAS[1], y=820, text="HUECOS", size=32, ang=-3, until=fin_zoom),
        E("ink", cue(4, "huecos", 0), strokes=circle(GRIETAS[1], 1070, 60, 140, seed=4) + circle(GRIETAS[2], 1070, 60, 140, seed=5), w=6, dur=10, until=fin_zoom),
        E("note", cue(4, "queda", -4), text="el calor se queda\nen el chip", x=150, y=1560, size=52, ang=-3, until=fin_zoom),
        # segunda mitad: ventilador a fondo, termómetro arriba, se apaga
        E("block", fin_zoom, x=540, y=1100, w=960, h=860, seed=44, shape="disc", silent=True),
        E("piece", cue(4, "ventilador", -2), name="cooler", x=FAN_X, y=FAN_Y, ang=0, boil=0),
        E("piece", cue(4, "ventilador", -2), name="aspas", x=FAN_X + ASPAS_OFF[0], y=FAN_Y + ASPAS_OFF[1], ang=0, spin=-9, boil=0),
        E("note", cue(4, "grita", -2), text="¡FIUUUU!", x=110, y=640, size=84, ang=-6),
        dict(E("piece", cue(4, "ventilador", 2), name="termo_0", x=790, y=1040, ang=0, boil=0.6), seq=TERMO_SEQ),
        E("note", cue(4, "lento", -4), text="lento...", x=330, y=1400, size=72, ang=-4),
        E("sheet", cue(4, "apaga", -10), x=540, y=1640, w=900, h=200, seed=36, ang=-1),
        E("ransom", cue(4, "apaga", -6), text="SE APAGA", x=540, y=1640, size=120, seed=8, every=2),
    ]
    return els


def columna_termo(cv, f, t):
    """Columna naranja del termómetro que sube hasta el tope."""
    x, ybase, ytop = 790, 1040 + 200, 1040 - 230
    lvl = min(1, (t + 2) / 50) ** 0.8
    y = int(ybase - (ybase - ytop) * lvl)
    c = tuple(float(v) for v in YEL)
    cv2.rectangle(cv, (x - 20, y), (x + 20, ybase), c, -1, cv2.LINE_AA)
    cv2.circle(cv, (x, ybase), 54, c, -1, cv2.LINE_AA)


def b5():   # Así estaba la pasta de esta Play 3: reseca. Se apagaba a los veinte minutos de juego.
    s = STARTS[5]; fx, fy = 540, 960
    els = card(5, [("Esta Play 3:", s + 4), ("reseca.", cue(5, "reseca", -6))])
    els += [
        E("block", s + 2, x=560, y=980, w=900, h=1020, seed=11, ang=-2),
        E("piece", s + 4, name="antes", x=fx, y=fy + 20, ang=-2, boil=1.0),
        E("ink", cue(5, "reseca", 0), strokes=circle(fx - 110, fy + 140, 190, 150, seed=3), w=11, color=YEL, dur=12),
        E("ink", cue(5, "reseca", -2), strokes=[spline([(125, 425), (330, 419), (420, 427)], 20)], w=34, color=YEL, style="highlight", dur=8),
        E("grid", s + 6, x=270, y=1640, w=400, h=280, seed=12, ang=-3),
        E("note", cue(5, "reseca", 8), text="¡seca y\ncuarteada!", x=255, y=1640, size=48, ang=-5),
        E("clip", cue(5, "apagaba", -4), x=760, y=1660, ang=3, seed=13, w=520, head="Se apagaba sola",
          dek="Una Play 3 que llegó al taller", body="La consola se apagaba a los veinte minutos de juego. Adentro, la pasta térmica "
          "del procesador estaba reseca y ya no pasaba el calor al disipador."),
    ]
    return els


def b6():   # La solución: limpiar bien y poner pasta nueva. (+1,8 s de foto)
    s = STARTS[6]; fx, fy = 540, 960
    els = card(6, [("La solución:", s + 4), ("limpiar y pasta nueva.", cue(6, "pasta", -8))])
    els += [
        E("block", s, x=520, y=1000, w=900, h=1040, seed=21, shape="disc", silent=True),
        E("piece", cue(6, "limpiar", -4), name="despues", x=fx, y=fy + 20, ang=2, boil=1.0),
        E("ink", cue(6, "nueva", 2), strokes=circle(fx + 30, fy + 60, 260, 150, seed=7), w=11, color=YEL, dur=12),
        E("sheet", cue(6, "nueva", -4), x=540, y=1600, w=900, h=200, seed=34, ang=-1),
        E("ransom", cue(6, "nueva", 0), text="PASTA NUEVA", x=540, y=1600, size=108, seed=5, every=2),
        E("note", cue(6, "nueva", 34), text="¡fresquita!", x=600, y=1745, size=62, ang=-4),
    ]
    return els


def b7():   # Si tu equipo calienta de más, escribinos y lo revisamos.
    s = STARTS[7]
    els = card(7, [("¿Tu equipo", s + 4), ("calienta de más?", cue(7, "calienta", -4))], fig="TECNOFIX")
    fx = E("piece", s + 2, name="fixie", x=544, y=931, ang=-2, boil=0.8)
    if FIXIE_SEQ: fx["seq"] = FIXIE_SEQ
    els += [
        E("block", s, x=540, y=1000, w=820, h=820, seed=71, shape="disc", silent=True),
        fx,
        E("sheet", cue(7, "escribinos", -8), x=540, y=1440, w=900, h=200, seed=90, ang=0.8),
        E("ransom", cue(7, "escribinos", -4), text="ESCRIBINOS", x=540, y=1440, size=104, seed=6, every=2),
        E("fig", cue(7, "revisamos", -2), x=540, y=1572, text="@TECNO_FIXVA · WHATSAPP", size=30),
        E("ink", cue(7, "revisamos", 8), strokes=[spline([(200, 1520), (540, 1513), (880, 1522)], 12)], w=22, color=YEL, style="highlight", dur=10),
        E("note", cue(7, "revisamos", 0), text="y lo revisamos", x=560, y=1660, size=56, ang=-3),
    ]
    return els


FIXIE_SEQ = []
# ilustraciones: chip y disipador comparten placa (misma escala, misma base en y=1640)
ESC_PLACA = 880 / 1843
DISIP_Y = 1640 - 1866 * ESC_PLACA / 2
CHIP_Y = 1640 - 321 * ESC_PLACA / 2
ESC_FAN, FAN_X, FAN_Y = 0.27, 330, 1050
ESC_TERMO = 600 / 1844
ASPAS_OFF = [0.0, 0.0]
TERMO_SEQ = []


def build():
    global BEATS
    P["notebook"] = base.piece_from(fg.notebook(), 0.9)
    P["consola"] = base.piece_from(fg.console(), 0.72)
    # ilustraciones a color (ilustraciones.py, carpeta ILUS)
    P["chip"] = base.color_piece(il.recortar(il.leer("chip.png")), ESC_PLACA)
    P["disipador"] = base.color_piece(il.recortar(il.leer("disipador.png")), ESC_PLACA)
    marco, aspas, off = il.ventilador_partes()
    P["cooler"] = base.color_piece(marco, ESC_FAN)
    P["aspas"] = base.color_piece(aspas, ESC_FAN, edge=3)
    ASPAS_OFF[:] = [off[0] * ESC_FAN, off[1] * ESC_FAN]
    niveles, _ = il.termo_niveles(26)
    TERMO_SEQ[:] = []
    for k, im in enumerate(niveles):
        P[f"termo_{k}"] = base.color_piece(im, ESC_TERMO, edge=7, seed=4)
        TERMO_SEQ.append(f"termo_{k}")
    P["lupa"] = base.piece_from(fg.magnifier(), 1.0)
    P["antes"] = base.foto_piece(os.path.join(FOTOS, "antes25.jpg"), 720, seed=2, color=True)
    P["despues"] = base.foto_piece(os.path.join(FOTOS, "pasta_nueva.jpg"), 720, seed=3, color=True)
    P["fixie"] = base.color_piece(os.environ.get("FIXIE_PNG", os.path.join(HERE, "fixie_pulgar.png")), 0.78)
    FIXIE_SEQ[:] = base.fixie_seq(FIXIE_DIR, vaivenes=5)
    BEATS = [b0(), b1(), b2(), b3(), b4(), b5(), b6(), b7()]
    base.SFX.clear()
    for i, els in enumerate(BEATS):
        for j, el in enumerate(els): el["id"] = j
        add_sfx_for(els)
        if WIPE.get(i): base.sfx("whoosh", STARTS[i] - 8, 0.8)


def setup():
    build()


PAPER = SPECKS = None


def frame(f):
    global PAPER, SPECKS
    if PAPER is None:
        PAPER = make_paper(); SPECKS = [make_specks(s) for s in (1, 2, 3)]
    sf = (f // 2) * 2
    cv = np.empty((H, W, 3), np.float32); cv[:] = BOARD
    bi = max(i for i in range(len(BEATS)) if STARTS[i] <= sf)
    for el in BEATS[bi]: draw_el(el, cv, sf, bi)
    nxt = bi + 1
    if nxt < len(BEATS) and WIPE.get(nxt) and sf >= STARTS[nxt] - 10:
        ink(cv, WIPE_STROKES, min(1, (sf - (STARTS[nxt] - 10) + 2) / 9), sf, weight=300, key=("wipe", nxt), color=YEL, solid=True)
    if WIPE.get(bi) and sf < STARTS[bi] + 4:
        ink(cv, WIPE_STROKES, 1.0, sf, weight=300, key=("wipe", bi), color=YEL, solid=True)
    cv *= PAPER[..., None]
    cv *= SPECKS[(f // 8) % 3][..., None] * 0.35 + 0.65
    return np.clip(cv, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    import sys
    setup()
    tiles = [cv2.resize(cv2.cvtColor(frame(int(x)), cv2.COLOR_RGB2BGR), (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[1].split(",")]
    for t, x in zip(tiles, sys.argv[1].split(",")): cv2.putText(t, x, (8, 630), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    while len(tiles) % 3: tiles.append(np.full_like(tiles[0], 255))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]))
