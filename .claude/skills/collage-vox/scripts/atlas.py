"""Mapa grabado grande, centrado en el Pacífico: Japón a la izquierda, Estados Unidos arriba a la derecha, Argentina abajo a la derecha.
Costas de Natural Earth 1:50m (dominio público): son aproximadas a esta escala.
Para otra historia cambiá: ventana (LON0..LAT1), REGIONES, CITIES y ETIQUETAS. Borrá atlas_cache/ cada vez que cambies el mapa."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import math, json
import numpy as np, cv2
from PIL import Image, ImageDraw
from lib import font

LON0, LON1, LAT0, LAT1 = 95.0, 335.0, -58.0, 72.0     # lon 0..360 (este positivo, pasando el 180)
COS = math.cos(math.radians(20))
K = 40.0                                              # px por grado de latitud
MW = int(round((LON1 - LON0) * COS * K)); MH = int(round((LAT1 - LAT0) * K))
SEAM = (180 - LON0) * COS * K


def wrap(lon):
    return lon + 360 if lon < -30 else lon


def M(lon, lat):
    return ((wrap(lon) - LON0) * COS * K, (LAT1 - lat) * K)


CITIES = {"tokio": (139.69, 35.69), "austin": (-97.74, 30.27), "villa_angela": (-60.71, -27.57)}

# regiones que se pintan de naranja (capa propia cada una): nombre -> (archivo, campo, valor)
REGIONES = {"japon": ("ne_50m_admin_0_countries", "ADMIN", "Japan"),
            "texas": ("ne_50m_admin_1_states_provinces", "name", "Texas"),
            "argentina": ("ne_50m_admin_0_countries", "ADMIN", "Argentina")}

# (texto, lon, lat, fuente, tamaño, espaciado)
ETIQUETAS = [("OCÉANO  PACÍFICO", -150, 12, "italic", 150, 30), ("OCÉANO  ATLÁNTICO", -42, 30, "italic", 62, 10),
             ("JAPÓN", 151.5, 37.5, "serifb", 52, 10), ("CHINA", 105, 38, "serifb", 80, 20), ("AUSTRALIA", 134, -26, "serifb", 80, 20),
             ("ESTADOS  UNIDOS", -100, 41, "serifb", 80, 18), ("CANADÁ", -105, 60, "serifb", 90, 22), ("MÉXICO", -103, 24, "serifb", 60, 14),
             ("BRASIL", -52, -10, "serifb", 80, 20), ("ARGENTINA", -66, -38, "serifb", 64, 14), ("TEXAS", -99.5, 32.6, "serif", 40, 8)]


def _xy(ring):
    return np.stack([(ring[:, 0] - LON0) * COS * K, (LAT1 - ring[:, 1]) * K], 1)


def _rings(holes=False):
    """Anillos de tierra en px. Los polígonos solo del hemisferio oeste se corren +360."""
    land = json.load(open(os.path.join(HERE, "geo/ne_50m_land.geojson")))
    out = []
    for ft in land["features"]:
        g = ft["geometry"]; polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            r0 = np.array(poly[0]); west = r0[:, 0].max() < 0 and r0[:, 0].min() < -30
            for ring in (poly[1:] if holes else poly[:1]):
                ring = np.array(ring, np.float64)
                if ring[:, 1].max() < LAT0 - 5 or ring[:, 1].min() < -62: continue      # sin Antártida
                if west: ring[:, 0] += 360
                p = _xy(ring)
                if p[:, 0].max() < -50 or p[:, 0].min() > MW + 50: continue
                out.append(p)
    return out


def _region(archivo, campo, valor):
    c = json.load(open(os.path.join(HERE, f"geo/{archivo}.geojson")))
    out = []
    for f in c["features"]:
        if f["properties"].get(campo) != valor: continue
        g = f["geometry"]; polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            ring = np.array(poly[0], np.float64)
            ring[:, 0] = np.where(ring[:, 0] < -30, ring[:, 0] + 360, ring[:, 0])
            out.append(_xy(ring))
    return out


def _borders():
    """Fronteras actuales (la historia pasa entre 2001 y hoy)."""
    b = json.load(open(os.path.join(HERE, "geo/ne_50m_admin_0_boundary_lines_land.geojson")))
    out = []
    for ft in b["features"]:
        g = ft["geometry"]; lines = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        for ln in lines:
            a = np.array(ln, np.float64)
            a[:, 0] = np.where(a[:, 0] < -30, a[:, 0] + 360, a[:, 0])
            p = _xy(a)
            if p[:, 0].max() < 0 or p[:, 0].min() > MW or p[:, 1].max() < 0 or p[:, 1].min() > MH: continue
            out.append(p)
    return out


def _paint_layer(mask, seed):
    """Capa de pintura (media resolución) que se multiplica sobre el mapa: borde roto, pinceladas."""
    cm = cv2.resize(mask.astype(np.uint8) * 255, (mask.shape[1] // 2, mask.shape[0] // 2), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    r = np.random.default_rng(seed)
    st = cv2.blur(r.normal(0, 1, cm.shape).astype(np.float32), (61, 3)); st /= st.std()
    rough = cv2.GaussianBlur(r.normal(0, 1, cm.shape).astype(np.float32), (0, 0), 4)
    am = np.clip(cv2.GaussianBlur(cm, (0, 0), 1.5) * 1.2 + rough * 0.25 - 0.1, 0, 1)
    am *= 1 - 0.35 * (cv2.GaussianBlur(r.normal(0, 1, cm.shape).astype(np.float32), (0, 0), 1.0) > 0.7)
    shade = np.clip(1 + 0.05 * st, 0.85, 1.1)
    return am.astype(np.float16), shade.astype(np.float16)


def build(cache=None):
    cache = cache or os.path.join(HERE, "atlas_cache")
    os.makedirs(cache, exist_ok=True)
    f0 = f"{cache}/map0.png"
    if os.path.exists(f0):
        return load(cache)
    w, h = MW, MH
    rings = _rings()
    land = Image.new("L", (w, h), 0); d = ImageDraw.Draw(land)
    for r in rings: d.polygon([tuple(p) for p in r], fill=255)
    hl = _rings(True)
    for r in hl: d.polygon([tuple(p) for p in r], fill=0)
    land = np.asarray(land) > 127
    masks = {}
    for i, (nombre, src) in enumerate(REGIONES.items()):
        im = Image.new("L", (w, h), 0); dd = ImageDraw.Draw(im)
        for r in _region(*src): dd.polygon([tuple(p) for p in r], fill=255)
        masks[nombre] = (np.asarray(im) > 127) & land
    col = np.zeros((h, w), bool)
    for m in masks.values(): col |= m
    inkm = np.zeros((h, w), np.float32)
    dist = cv2.distanceTransform((~land).astype(np.uint8), cv2.DIST_L2, 5)
    for d0, wd in [(8, 2.2), (19, 1.8), (32, 1.5), (48, 1.3)]:
        inkm = np.maximum(inkm, np.clip(1 - np.abs(dist - d0) / wd, 0, 1) * 0.85)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    wav = np.abs(((yy + 4 * np.sin(xx / 46)) % 22) - 11) < 1.1
    inkm = np.maximum(inkm, wav * (dist > 64) * 0.42); del wav, dist
    h1 = np.abs(((xx + yy) % 13) - 6.5) < 1.2
    inkm = np.maximum(inkm, col * h1 * 0.7); del h1
    h2 = np.abs(((xx - yy) % 13) - 6.5) < 1.1
    inkm = np.maximum(inkm, col * h2 * 0.45); del h2
    inkm = np.maximum(inkm, (land & ~col) * (np.abs(((xx + yy * 0.3) % 22) - 11) < 1.0) * 0.38)
    del xx, yy
    im = Image.fromarray((inkm * 255).astype(np.uint8)); del inkm
    d = ImageDraw.Draw(im)

    def dash(q, wd, on_len=22, period=40):
        res = np.asarray(q, np.float64); seg = np.hypot(*np.diff(res, axis=0).T); L = np.concatenate([[0], np.cumsum(seg)])
        s = np.arange(0, L[-1], 2.0); px, py = np.interp(s, L, res[:, 0]), np.interp(s, L, res[:, 1]); on = (s % period) < on_len
        for i in range(1, len(s)):
            if on[i]: d.line([(px[i - 1], py[i - 1]), (px[i], py[i])], fill=255, width=wd)
    # retícula cada 10 grados, punteada
    for lon in range(100, 331, 10): dash([M(lon if lon <= 180 else lon - 360, LAT0), M(lon if lon <= 180 else lon - 360, LAT1)], 2)
    for lat in range(-50, 71, 10): dash([(0, M(0, lat)[1]), (w, M(0, lat)[1])], 2)
    # costas
    for r in rings + hl:
        if len(r) < 4: continue
        q = np.vstack([r, r[:1]]); wd = 6 if np.ptp(r[:, 0]) > 60 else 4
        seam = np.abs(q[:, 0] - SEAM) < 1.0
        cut = seam[:-1] & seam[1:]
        run = [tuple(q[0])]
        for i in range(len(q) - 1):
            if cut[i]:
                if len(run) > 1: d.line(run, fill=255, width=wd, joint="curve")
                run = [tuple(q[i + 1])]
            else: run.append(tuple(q[i + 1]))
        if len(run) > 1: d.line(run, fill=255, width=wd, joint="curve")
    for b in _borders(): dash([tuple(p) for p in b], 4)
    for c in CITIES.values():
        x, y = M(*c); d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=255)
    # rosa de los vientos en el Pacífico sur
    cx, cy = M(-128, -32); R = 170
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=255, width=4); d.ellipse([cx - R * .8, cy - R * .8, cx + R * .8, cy + R * .8], outline=255, width=2)
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2; rr = R * (1.3 if k % 2 == 0 else 0.8)
        tip = (cx + math.cos(a) * rr, cy + math.sin(a) * rr)
        l = (cx + math.cos(a + 0.35) * R * .2, cy + math.sin(a + 0.35) * R * .2); r_ = (cx + math.cos(a - 0.35) * R * .2, cy + math.sin(a - 0.35) * R * .2)
        d.polygon([tip, l, (cx, cy)], fill=255); d.line([tip, r_, (cx, cy)], fill=255, width=3)
    for text, lon, lat, fname, size, sp in ETIQUETAS:
        f = font(fname, size); x, y = M(lon, lat)
        tw = sum(f.getlength(c) for c in text) + sp * (len(text) - 1); x -= tw / 2
        for c in text:
            d.text((x, y), c, font=f, fill=235); x += f.getlength(c) + sp
    a = np.asarray(im, np.float32) / 255
    gray = (255 - a * 230).astype(np.uint8)
    cv2.imwrite(f0, gray)
    for i, (nombre, m) in enumerate(masks.items()):
        am, sh = _paint_layer(m, 5 + i)
        np.save(f"{cache}/pint_{nombre}_a.npy", am); np.save(f"{cache}/pint_{nombre}_s.npy", sh)
    return load(cache)


def load(cache=None):
    cache = cache or os.path.join(HERE, "atlas_cache")
    g0 = cv2.imread(f"{cache}/map0.png", cv2.IMREAD_GRAYSCALE)
    mips = [g0]
    for _ in range(3): mips.append(cv2.resize(mips[-1], (mips[-1].shape[1] // 2, mips[-1].shape[0] // 2), interpolation=cv2.INTER_AREA))
    capas = {n: (np.load(f"{cache}/pint_{n}_a.npy").astype(np.float32), np.load(f"{cache}/pint_{n}_s.npy").astype(np.float32)) for n in REGIONES}
    return mips, capas


if __name__ == "__main__":
    import time; t = time.time()
    mips, _ = build(); print(MW, MH, time.time() - t)
    cv2.imwrite(os.path.join(HERE, "out_atlas_preview.png"), mips[3])
