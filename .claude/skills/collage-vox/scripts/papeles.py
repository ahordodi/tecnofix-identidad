"""Papeles de la variante "árbol": fondos de diario, cartón y tiras rotas. Se generan una sola vez y quedan en papeles/.
Usa diario/newscollage.py (cloveric/claude-drawing-skill, licencia MIT, ver diario/LICENCIA_ORIGEN.txt).
El "texto" de los diarios son frases reales del guion, no palabras inventadas, y todo va en Space Grotesk."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); PAP = os.path.join(HERE, "papeles"); os.makedirs(PAP, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, "diario"))
for k, v in dict(news=500, news_bold=700, news_italic=400, slab=700, grotesk=700, serif_bold=700).items():
    os.environ["INKPAINT_FONT_" + k.upper()] = os.path.join(HERE, "fonts", f"SpaceGrotesk-{v}.ttf")
import numpy as np, cv2
import newscollage as nc
from multiprocessing import Pool

FRASES = ("la consola toma aire fresco y tira aire caliente. si está encerrada, vuelve a respirar su propio calor. entonces el ventilador "
          "se acelera, hace más ruido y junta más polvo. con el calor del Chaco en diciembre, peor. ponela en un lugar abierto, con diez "
          "centímetros libres atrás. nunca sobre la alfombra o la cama. si se apaga o hace ruido, no la tires. escribinos y la revisamos.").split()
TIT = "AIRE CALOR POLVO CONSOLA NAVIDAD CHACO VENTILADOR DICIEMBRE FRESCO RUIDO REGALO VERANO TALLER PLAY".split()


class Texto:
    def __init__(self, r): self.r = r; self.i = int(r.integers(len(FRASES))); self.cap = True
    def word(self, syl=None): return str(self.r.choice(TIT)).capitalize() if syl and syl > 1 else self.next().strip(".,").lower()
    def next(self):
        w = FRASES[self.i % len(FRASES)]; self.i += 1
        if self.cap: w = w[0].upper() + w[1:]
        self.cap = w.endswith("."); return w
    def title(self, n): return " ".join(str(self.r.choice(TIT)).capitalize() for _ in range(n))


nc._Gib = Texto
TINTA, MARFIL, NARANJA, PARED, AZUL = "#142C3A", "#F7F4ED", "#F08A25", "#D6E2E2", "#24485C"


def diario(C, w, h, tinta=nc.INK, papel=nc.NEWS, fuerza=1.0, size=19, cols=3, foto=True, ad=True, head=2):
    s = C.newsprint(w, h, columns=cols, size=size, headline=head, picture=foto, ad=ad, colour=papel, ink=tinta, margin=24, gutter=20, age=.5)
    if fuerza < 1: s.rgb = s.rgb * fuerza + nc._c(papel) * (1 - fuerza)
    return s


def guardar(n, img):
    img = np.asarray(img)
    if img.dtype == np.uint8 or img.max() > 4: img = img.astype(np.float32) / 255
    cv2.imwrite(os.path.join(PAP, n + ".png"), cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))


def pared(n="pared", papel=PARED, tinta="#5b7f8c", fu=.42, seed=3, W=1080, H=1920):
    """Pared empapelada con hojas de diario del color de la sala: textura tranquila para que el texto de arriba se lea."""
    C = nc.NewsCollage(W, H, seed=seed); C.board(papel, .5); r = np.random.default_rng(seed)
    for j in range(4):
        for i in range(3):
            w, h = 480, 640; s = diario(C, w, h, tinta, papel, fu, size=15, cols=2, head=int(r.integers(1, 3))); s.tear("trbl", 9, 6); s.wrinkle(.5)
            C.paste(s, 130 + i * 420 + r.uniform(-25, 25), 180 + j * 540 + r.uniform(-30, 30), r.uniform(-4, 4), lift=.35, shadow=.16)
    guardar(n, C.composite(.08, .015))


def carton():
    C = nc.NewsCollage(1080, 1920, seed=11); C.board("#C79A63", .8)
    for w, h, x, y, a in ((620, 900, 120, 420, -5), (640, 820, 960, 1530, 4), (520, 460, 180, 1700, 6), (560, 420, 930, 210, -6)):
        s = diario(C, w, h, fuerza=.75, size=17); s.tear("trbl", 12, 9); s.wrinkle(.7); C.paste(s, x, y, a, lift=.7)
    C.disc(540, 900, 505, AZUL)
    for x, y, a in ((95, 120, -38), (985, 1105, 40), (120, 1500, 25)): C.tape(x, y, 190, a, width=56)
    guardar("carton", C.composite(.1, .02))


def noche(n="noche", seed=21, disco=True):
    C = nc.NewsCollage(1080, 1920, seed=seed); C.board(TINTA, .25)
    for w, h, x, y, a in ((760, 860, 200, 300, -6), (760, 900, 930, 1500, 5), (620, 520, 170, 1660, 4), (600, 520, 950, 360, 7)):
        s = diario(C, w, h, "#5f8799", "#1d3c4d", .55, size=18); s.core = nc._c("#31586b"); s.tear("trbl", 11, 7); s.wrinkle(.5); C.paste(s, x, y, a, lift=.5, shadow=.3)
    guardar(n, C.composite(.1, .015))


def calor():
    """Naranja con trama de imprenta que se cierra hacia abajo."""
    H, W = 1920, 1080; C = nc.NewsCollage(W, H, seed=31); C.board(NARANJA, .15); Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot(X - 540, Y - 900); tono = np.clip(1.12 - (d - 430) / 1000, .42, 1); k = nc.halftone(tono, 26, 45, .02, 1, .8)[..., None] * .55
    img = np.asarray(C.composite(0, .015), np.float32) / 255 * (1 - k) + nc._c("#D9601F") * k; guardar("calor", img)


def tira(a):
    """Tira de diario rota (RGBA) para apoyar las letras recortadas."""
    w, h, seed = a; C = nc.NewsCollage(64, 64, seed=seed); L = C.newsprint(max(w, 700), h + 260, columns=3, size=17, headline=1, picture=False, ad=False, colour=nc.PAPER, ink="#3c3a36", margin=10, gutter=20, age=.3)
    s = C.sheet(w, h, nc.PAPER, nc.NEWS_CORE, "news"); s.rgb = L.rgb[200:200 + h, :w] * .30 + nc._c("#F1ECE0") * .70; s.tear("trbl", 13, 10); s.wrinkle(.6)
    m = np.pad(np.clip(s.mask, 0, 1), 26); rgb = np.pad(np.clip(s.rgb, 0, 1), ((26, 26), (26, 26), (0, 0))) * 255
    sh = cv2.GaussianBlur(np.roll(np.roll(m, 9, 0), 6, 1), (0, 0), 7) * .34; A = m + sh * (1 - m)
    o = (rgb * m[..., None] + np.array([10, 24, 32], np.float32) * (sh * (1 - m))[..., None]) / np.maximum(A, 1e-4)[..., None]
    np.save(os.path.join(PAP, f"tira_{w}_{h}_{seed}.npy"), np.dstack([o, A]).astype(np.float32))


# ---------------------------------------------------------------- mundo: árbol gigante (2 px por unidad, margen 130)
ESC, MAR = 2, 130
TARJ = {0: (258, 1168, -4), 1: (540, 1182, 2), 2: (822, 1168, 4), 3: (678, 915, 3), 4: (402, 915, -3), 5: (540, 668, 2)}   # centro y giro
AW, AH = 196, 246


def mundo():
    W, H = (1080 + 2 * MAR) * ESC, (1920 + 2 * MAR) * ESC; C = nc.NewsCollage(W, H, seed=41); C.board(TINTA, .2); r = np.random.default_rng(4)
    q = lambda x, y: ((x + MAR) * ESC, (y + MAR) * ESC)
    for j in range(7):
        for i in range(5):
            s = diario(C, 640, 700, "#5f8799", "#1a3747", .40, size=15, cols=3); s.core = nc._c("#2c5264"); s.tear("trbl", 11, 7)
            C.paste(s, 200 + i * 560 + r.uniform(-40, 40), 220 + j * 640 + r.uniform(-40, 40), r.uniform(-6, 6), lift=.4, shadow=.25)
    x, y = q(540, 1390); t = C.sheet(200, 330, "#8A5A3A"); t.tear("trbl", 9, 6); C.paste(t, x, y, 0)
    verdes = ("#1F5E4E", "#26705C", "#2F806A")
    for k, (top, base, an) in enumerate(((800, 1340, 1080), (590, 1070, 830), (440, 815, 560))):       # abajo primero
        w, h = int(an * ESC), int((base - top) * ESC); cx, cy = q(540, (top + base) / 2); cx, cy = int(cx), int(cy)
        for borde, col in ((0, "#EDE6D3"), (1, verdes[k])):
            s = C.sheet(w, h, col); n = 7; pts = []
            izq = [(w * .5, 6), (w * .30, h * .42), (w * .34, h * .44), (12, h * .90)]; aba = []
            for i in range(n): aba += [(12 + (w - 24) * (i + .5) / n, h - 12), (12 + (w - 24) * (i + 1) / n, h * .90)]
            der = [(w * .66, h * .44), (w * .70, h * .42)]; pol = izq + aba[:-1] + [(w - 12, h * .90)] + der
            rr = np.random.default_rng(9 + k)
            for i in range(len(pol)):
                a, b = np.array(pol[i]), np.array(pol[(i + 1) % len(pol)]); m = max(2, int(np.hypot(*(b - a)) / 26))
                for u in range(m): pts.append(a + (b - a) * u / m + rr.normal(0, 3.2, 2))
            pts = np.array(pts); c = pts.mean(0)
            if borde: 
                d = c - pts; pts = pts + d / np.linalg.norm(d, axis=1, keepdims=True) * rr.uniform(3, 15, len(pts))[:, None]
                N = diario(C, w, h, "#0f3a30", col, .5, size=17, cols=5, foto=False); s.rgb = N.rgb
            s.cut([tuple(p) for p in pts]); C.paste(s, cx, cy, 0, lift=1.4 if not borde else .1, shadow=.5 if not borde else .05)
    guardar("mundo", C.composite(.12, .012))


def correr(t):
    f, a = t; f(*a) if isinstance(a, tuple) and f is not tira else f(a); print(f.__name__, a, flush=True)


if __name__ == "__main__":
    tiras = [(940, 270, 31), (900, 230, 33), (960, 280, 35), (880, 290, 41), (640, 230, 42), (900, 210, 51), (700, 210, 52), (920, 210, 61), (940, 230, 62), (960, 310, 72), (860, 200, 81), (600, 190, 82), (600, 190, 83)]
    T = [(mundo, ()), (pared, ()), (carton, ()), (noche, ()), (calor, ()), (noche, ("noche2", 25))] + [(tira, t) for t in tiras]
    sel = sys.argv[1:]; T = [t for t in T if not sel or t[0].__name__ in sel or str(t[1][-1] if t[1] else "") in sel]
    with Pool(4) as p: p.map(correr, T, chunksize=1)
