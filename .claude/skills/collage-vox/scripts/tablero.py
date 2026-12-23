"""Modo TABLERO: collage estilo Vox SIN mapa. Cada beat es un tablero de papel con bloques de pintura naranja, paneles
cuadriculados, recortes de diario, fotos reales en trama, tinta de marcador y letras recortadas. Entre beats: barrido naranja.
Ejemplo de prueba (sin voz, tiempos en cuadros): antes/después de la pasta térmica de la Play 3.
  python3 tablero.py hoja 20,60,110,150 salida.png     (hoja de control)
  python3 tablero.py video salida.mp4                    (render sin audio)
Para una historia con voz, reemplazá los números de cuadro por base.cue(beat, "palabra", ±cuadros), como en mapscene.py."""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, cv2
from lib import *
import scene as base
from scene import E, P, draw_el, add_sfx_for, circle, arrow

from raiz import RAIZ
FOTOS = os.environ.get("FOTOS", os.path.join(RAIZ, "TECNOFIX_R05/09_Publicaciones/REEL_limpieza_ps3/fotos"))
STARTS = [0, 100]
DUR = 200


def beat_a():
    s = STARTS[0]; fx, fy = 540, 960
    return [
        E("block", s, x=560, y=980, w=900, h=1020, seed=11, ang=-2),
        E("grid", s + 2, x=270, y=1620, w=400, h=280, seed=12, ang=-3),
        E("piece", s + 4, name="antes", x=fx, y=fy, ang=-2, boil=1.0),
        E("fig", s + 8, text="FIG. 01", x=200, y=220),
        E("title", s + 10, text="Pasta térmica:", x=110, y=260, size=84),
        E("title", s + 24, text="reseca.", x=110, y=360, size=84),
        E("ink", s + 34, strokes=[spline([(105, 440), (330, 434), (420, 442)], 20)], w=34, color=YEL, style="highlight", dur=8),
        E("ink", s + 40, strokes=circle(fx - 110, fy + 120, 190, 150, seed=3), w=7, dur=12),
        E("note", s + 52, text="¡seca y\ncuarteada!", x=255, y=1625, size=48, ang=-5),
        E("ink", s + 60, strokes=arrow([(300, 1520), (330, 1400), (fx - 120, fy + 250)]), w=6, dur=10),
        E("clip", s + 20, x=760, y=1650, ang=3, seed=13, w=520, head="Se apagaba sola",
          dek="Una Play 3 que llegó al taller", body="La consola se apagaba a los veinte minutos de juego. Adentro, la pasta térmica "
          "del procesador estaba reseca y ya no pasaba el calor al disipador."),
    ]


def beat_b():
    s = STARTS[1]; fx, fy = 540, 960
    return [
        E("block", s, x=520, y=1000, w=900, h=1040, seed=21, shape="disc", silent=True),
        E("piece", s + 2, name="despues", x=fx, y=fy, ang=2, boil=1.0),
        E("fig", s + 6, text="FIG. 02", x=200, y=220),
        E("title", s + 8, text="Limpieza y", x=110, y=260, size=84),
        E("title", s + 20, text="pasta nueva.", x=110, y=360, size=84),
        E("ink", s + 30, strokes=circle(fx + 30, fy + 40, 260, 150, seed=7), w=7, dur=12),
        E("sheet", s + 40, x=540, y=1560, w=900, h=200, seed=31, ang=-1),
        E("ransom", s + 44, text="COMO NUEVA", x=540, y=1560, size=110, seed=5, every=2),
        E("note", s + 70, text="0 apagones", x=600, y=1700, size=64, ang=-4),
    ]


BEATS = []
WIPE = {1: "wipe"}
WIPE_STROKES = [spline([(-100, 80 + i * 260), (300, 30 + i * 260 + 90), (700, 140 + i * 260), (1180, 60 + i * 260)], 14) for i in range(8)]


def build():
    global BEATS
    P["antes"] = base.foto_piece(os.path.join(FOTOS, "antes25.jpg"), 720, seed=2)
    P["despues"] = base.foto_piece(os.path.join(FOTOS, "pasta_nueva.jpg"), 720, seed=3)
    BEATS = [beat_a(), beat_b()]
    for i, els in enumerate(BEATS):
        for j, el in enumerate(els): el["id"] = j
        add_sfx_for(els)


PAPER = SPECKS = None


def frame(f):
    global PAPER, SPECKS
    if PAPER is None:
        PAPER = make_paper(); SPECKS = [make_specks(s) for s in (1, 2, 3)]
    sf = (f // 2) * 2
    cv = np.empty((H, W, 3), np.float32); cv[:] = BOARD
    bi = max(i for i in range(len(BEATS)) if STARTS[i] <= sf)
    nxt = bi + 1
    for el in BEATS[bi]: draw_el(el, cv, sf, bi)
    if nxt < len(BEATS) and WIPE.get(nxt) == "wipe" and sf >= STARTS[nxt] - 10:
        ink(cv, WIPE_STROKES, min(1, (sf - (STARTS[nxt] - 10) + 2) / 9), sf, weight=300, key=("wipe", nxt), color=YEL, solid=True)
    if WIPE.get(bi) == "wipe" and sf < STARTS[bi] + 4:
        ink(cv, WIPE_STROKES, 1.0, sf, weight=300, key=("wipe", bi), color=YEL, solid=True)
    cv *= PAPER[..., None]
    cv *= SPECKS[(f // 8) % 3][..., None] * 0.35 + 0.65
    return np.clip(cv, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    build()
    if sys.argv[1] == "hoja":
        tiles = [cv2.resize(cv2.cvtColor(frame(int(x)), cv2.COLOR_RGB2BGR), (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(",")]
        while len(tiles) % 3: tiles.append(np.full_like(tiles[0], 255))
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]))
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "22", "-pix_fmt", "yuv420p", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(DUR): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait()
