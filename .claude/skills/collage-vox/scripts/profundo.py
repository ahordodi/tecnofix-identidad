"""Piezas de profundidad para el collage: paralaje por capas, transición que atraviesa la imagen, maqueta de papel y pizarra de corcho.
Código propio de TECNOFIX; las medidas (3 a 5 capas, paralaje de 1,5 a 3 veces, transición de 15 a 21 cuadros) salen de estudiar guías del estilo Vox.
Uso en una escena:  from profundo import *
Prueba: python3 profundo.py carpeta_salida"""
import functools, math, os, sys
import numpy as np, cv2
from lib import *

ROJO = (196, 52, 40)
CORCHO = np.array([201, 160, 112], np.float32)


def en_doses(f): return (int(f) // 2) * 2


# ------------------------------------------------------------------ cámara con profundidad
def paralaje(cv, capas, x=0.0, y=0.0, zoom=1.0):
    """capas = [(rgba, profundidad), ...] de atrás hacia adelante; cada rgba va centrada en el cuadro y conviene más grande que él.
    profundidad 1 = plano de la acción; 0.4 = fondo lejano; 2.2 = primer plano. (x, y) = cuánto se corre la cámara, en px del plano 1."""
    for im, d in capas:
        h, w = im.shape[:2]; s = 1 + (zoom - 1) * d
        M = np.float32([[s, 0, W / 2 - s * w / 2 - x * d], [0, s, H / 2 - s * h / 2 - y * d]])
        o = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        a = o[..., 3:4]; cv[:] = cv * (1 - a) + o[..., :3] * a
    return cv


def _escala(im, s, cx, cy):
    M = np.float32([[s, 0, cx - s * cx], [0, s, cy - s * cy]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def atravesar(a, b, t, dur=18, foco=(W / 2, H / 2), fuerza=5.0):
    """Transición: la cámara entra por `foco` de la escena A y sale en la B. t = cuadros desde que empieza; dur entre 15 y 21."""
    q = min(1.0, max(0.0, en_doses(t) / dur))
    if q <= 0: return a
    if q >= 1: return b
    cx, cy = foco
    sa = fuerza ** (q ** 1.6); sb = 0.72 + 0.28 * (1 - (1 - q) ** 3)
    A = _escala(a.astype(np.float32), sa, cx, cy); B = _escala(b.astype(np.float32), sb, W / 2, H / 2)
    # B aparece por un agujero de papel roto que crece desde el foco
    R = 1.25 * math.hypot(W, H) * q ** 1.9
    m = np.zeros((H, W), np.uint8); th = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    r = R * (1 + 0.05 * np.random.default_rng(5).normal(0, 1, 120))
    cv2.fillPoly(m, [np.stack([cx + r * np.cos(th), cy + r * np.sin(th)], 1).astype(np.int32)], 1)
    borde = cv2.dilate(m, np.ones((15, 15), np.uint8)).astype(np.float32)[..., None]; m = m.astype(np.float32)[..., None]
    if R < 4: return A
    return (A * (1 - borde) + PAPERW * (borde - m) + B * m)


# ------------------------------------------------------------------ maqueta de papel
@functools.lru_cache(None)
def marco_papel(ancho, alto, seed, color, w=W + 400, h=H + 400):
    """Hoja con un hueco irregular de ancho x alto en el medio y sombra hacia adentro: varias apiladas arman la maqueta."""
    r = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 160, endpoint=False)
    ond = sum(r.uniform(.012, .035) * np.sin(k * th + r.uniform(0, 6)) for k in (2, 3, 5, 7))
    e = 3.2; c, s = np.cos(th), np.sin(th); sup = (np.abs(c) ** e + np.abs(s) ** e) ** (-1 / e)   # rectángulo de puntas redondas
    pts = np.stack([w / 2 + ancho / 2 * sup * c * (1 + ond), h / 2 + alto / 2 * sup * s * (1 + ond)], 1)
    m = np.ones((h, w), np.uint8); cv2.fillPoly(m, [pts.astype(np.int32)], 0)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .9)
    tex = 1 + .03 * cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 2) * 3
    canto = np.clip(cv2.GaussianBlur(1 - m, (0, 0), 3) * 2.2, 0, 1) * m                         # filo claro del corte
    rgb = np.asarray(color, np.float32) * tex[..., None]; rgb = rgb + (255 - rgb) * .55 * canto[..., None]
    sh = cv2.GaussianBlur(np.roll(m, (22, 10), (0, 1)), (0, 0), 20) * .5
    a = m + sh * (1 - m)
    return to_rgba((rgb * m[..., None] + np.float32([10, 24, 32]) * (sh * (1 - m))[..., None]) / np.maximum(a, 1e-4)[..., None], a)


def maqueta(colores=((20, 44, 58), (46, 84, 104), (240, 138, 37), (247, 244, 237)), seed=1, hueco=(760, 1300), paso=130):
    """Capas para `paralaje`, de atrás hacia adelante. Meté las piezas de la historia entre las capas."""
    n = len(colores)
    return [(marco_papel(hueco[0] + i * paso, hueco[1] + i * paso, seed + i, tuple(colores[i])), .7 + 1.5 * i / max(1, n - 1)) for i in range(n)]


# ------------------------------------------------------------------ pizarra de corcho
@functools.lru_cache(None)
def corcho(seed=3, vineta=True):
    r = np.random.default_rng(seed); g = np.zeros((H, W), np.float32)
    for s, k in ((1.1, .55), (3.5, .6), (11, .35)):
        n = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), s); g += k * n / n.std()
    im = CORCHO * (1 + .06 * g[..., None])
    motas = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 2.4); motas = (motas > 2.1 * motas.std()).astype(np.float32)
    im = im * (1 - .38 * cv2.GaussianBlur(motas, (0, 0), .8)[..., None])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); v = (((xx - W / 2) / W) ** 2 + ((yy - H * .45) / H) ** 2) if vineta else np.zeros((H, W), np.float32)
    return np.clip(im * (1.05 - .55 * v[..., None]), 0, 255).astype(np.float32)


def hilo(cv, a, b, frac=1.0, color=ROJO, grosor=7, panza=.06):
    """Hilo tenso de `a` a `b` que se estira según frac (0 a 1), con sombra y torsión."""
    if frac <= 0: return
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = max(2, int(L / 3))
    q = np.linspace(0, 1, n)[:max(2, int(n * min(1, frac)))]
    p = a + (b - a) * q[:, None]; p[:, 1] += panza * L * 4 * q * (1 - q)
    x0, y0 = (p.min(0) - 30).astype(int); x1, y1 = (p.max(0) + 40).astype(int)
    m = np.zeros((y1 - y0, x1 - x0), np.float32); luz = m.copy(); pi = (p - [x0, y0]).astype(np.int32)
    cv2.polylines(m, [pi], False, 1.0, grosor, cv2.LINE_AA)
    for i in range(0, len(pi) - 2, 4): cv2.line(luz, tuple(int(v) for v in pi[i] + [-2, -2]), tuple(int(v) for v in pi[i + 1] + [2, 1]), 1.0, 2, cv2.LINE_AA)
    sh = cv2.GaussianBlur(np.roll(m, (11, 7), (0, 1)), (0, 0), 4) * .4
    blend(cv, solid(*m.shape, (10, 24, 32), sh), x0, y0)
    rgb = np.float32(color) * np.ones(m.shape + (1,), np.float32); rgb = rgb + (255 - rgb) * .35 * luz[..., None]
    blend(cv, to_rgba(rgb, np.clip(m, 0, 1)), x0, y0)


@functools.lru_cache(None)
def _chinche(r, color):
    n = r * 6; k = 4; im = np.zeros((n * k, n * k, 3), np.float32); m = np.zeros((n * k, n * k), np.float32); c = n * k // 2
    cv2.circle(m, (c, c), r * k, 1.0, -1); im[:] = np.float32(color) * .78
    cv2.circle(im, (c - r * k // 7, c - r * k // 7), int(r * k * .8), tuple(float(v) for v in color), -1)
    cv2.circle(im, (c - r * k // 3, c - r * k // 3), int(r * k * .2), (255., 236., 226.), -1); im = cv2.GaussianBlur(im, (0, 0), 3 * k / 2)
    im, m = (cv2.resize(v, (n, n), interpolation=cv2.INTER_AREA) for v in (im, m))
    sh = cv2.GaussianBlur(np.roll(m, (r // 2 + 3, r // 3 + 2), (0, 1)), (0, 0), r / 4) * .45; a = m + sh * (1 - m)
    return to_rgba((im * m[..., None] + np.float32([10, 24, 32]) * (sh * (1 - m))[..., None]) / np.maximum(a, 1e-4)[..., None], a)


def chinche(cv, x, y, r=17, color=ROJO, t=99):
    """Chinche clavada en (x, y); t = cuadros desde que aparece (entra en dos posiciones, sin rebote)."""
    if t < 0: return
    place(cv, _chinche(r, tuple(color)), x, y, 0, 1.35 if t < 2 else 1.0)


@functools.lru_cache(None)
def sello(texto, size=92, color=ROJO, seed=2):
    """Sello de goma: doble marco y tinta gastada. Se coloca con place(cv, sello('REPARADA'), x, y, 8, sc, mode='multiply')."""
    t = text_img(texto, "anton", size, color, 4, False); h, w = t.shape[:2]; pad = 34
    a = np.zeros((h + 2 * pad, w + 2 * pad), np.float32); a[pad:pad + h, pad:pad + w] = t[..., 3]
    H2, W2 = a.shape; cv2.rectangle(a, (8, 8), (W2 - 9, H2 - 9), 1.0, 8, cv2.LINE_AA); cv2.rectangle(a, (20, 20), (W2 - 21, H2 - 21), 1.0, 3, cv2.LINE_AA)
    r = np.random.default_rng(seed); g = cv2.GaussianBlur(r.normal(0, 1, a.shape).astype(np.float32), (0, 0), 1.3); g /= g.std()
    z = cv2.GaussianBlur(r.normal(0, 1, a.shape).astype(np.float32), (0, 0), 22); z /= z.std()
    a *= np.clip(1.0 - .75 * (g > 1.25) - .16 * np.clip(z, 0, 2), .1, 1)
    return to_rgba(np.broadcast_to(np.float32(color), a.shape + (3,)), a * .92)


# ------------------------------------------------------------------ prueba
def _demo(sal):
    os.makedirs(sal, exist_ok=True); g = lambda n, im: cv2.imwrite(f"{sal}/{n}.jpg", np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], [1, 90])
    A = corcho().copy(); P = [(300, 560), (780, 760), (330, 1180)]
    for i, (x, y) in enumerate(P):
        place(A, sheet(400, 300, PAPERW, 20 + i), x, y, (-4, 3, 2)[i]); tx = ("FALLA", "PRUEBA", "ARREGLO")[i]
        draw_text(A, tx, x - text_w(tx, "anton", 64) / 2, y - 40, "anton", 64)
    pin = [(x, y - 125) for x, y in P]
    hilo(A, pin[0], pin[1]); hilo(A, pin[1], pin[2], .7)
    for x, y in pin: chinche(A, x, y)
    place(A, sello("REPARADA"), 700, 1400, 9, 1, mode="multiply"); g("corcho", A)
    for n, (x, z) in (("maqueta_a", (0, 1.0)), ("maqueta_b", (70, 1.12))):
        B = np.empty((H, W, 3), np.float32); B[:] = BOARD; paralaje(B, maqueta(), x, 0, z); g(n, B)
    for t in (6, 10, 14): g(f"atravesar_{t:02d}", atravesar(A, B, t, 18, P[1]))


if __name__ == "__main__": _demo(sys.argv[1] if len(sys.argv) > 1 else "out/profundo")
