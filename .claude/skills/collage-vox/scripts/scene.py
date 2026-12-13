"""Utilidades compartidas: tiempos (cue), recortes, hojas, etiquetas, recortes de diario. La historia va en mapscene.py."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import json, math, sys, functools
import numpy as np, cv2
from PIL import Image, ImageDraw
from lib import *
import figures as fg

VO_START = 4
T = json.load(open(os.path.join(HERE, "timing.json")))
WORDS, SPANS_B = T["words"], T["beats"]
DUR = int(math.ceil((T["duration"] + 1.3) * FPS)) + VO_START


def beat_words(b):
    lo = SPANS_B[b]; hi = SPANS_B[b + 1] if b + 1 < len(SPANS_B) else 99
    return [w for w in WORDS if lo <= w["span"] < hi]


def cue(b, word, off=0, nth=0):
    ws = [w for w in beat_words(b) if w["w"].startswith(word.lower())]
    if not ws: raise SystemExit(f"cue word not found in beat {b}: {word}")
    return ws[nth]["f"] + VO_START + off


STARTS = [0] + [beat_words(b)[0]["f"] + VO_START - 6 for b in range(1, len(SPANS_B))]
ENDS = STARTS[1:] + [DUR]
SFX = []   # (name, frame, volume)


def sfx(name, at, vol=1.0):
    SFX.append((name, int(at), vol))


# ------------------------------------------------------------------ pieces (built once)
def piece_from(pic, scale, ht=True, tint=None, seed=1, edge=7):
    g, m, pts = pic
    c = cutout(g, m, edge=edge if ht else 0, ht=ht, tint=tint, seed=seed, shadow=True)
    pad = (edge if ht else 0) + 24
    if scale != 1: c = cv2.resize(c, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    return {"img": c, "pts": {k: ((x + pad) * scale, (y + pad) * scale) for k, (x, y) in pts.items()}}


P = {}


def build_pieces():
    """Piezas comunes; mapscene.build() agrega las de cada historia."""
    pass


def color_piece(path, scale, edge=9, seed=1):
    """Recorte A COLOR desde un PNG con transparencia (p. ej. Fixie): borde blanco de tijera + sombra, sin trama."""
    im = path if isinstance(path, np.ndarray) else cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if scale != 1: im = cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    rgb = im[..., 2::-1].astype(np.float32); m = im[..., 3].astype(np.float32) / 255
    pad = edge + 24
    rgb = np.pad(rgb, ((pad, pad), (pad, pad), (0, 0)), constant_values=255); m = np.pad(m, pad)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (edge * 2 + 1, edge * 2 + 1))
    dil = cv2.dilate((m > 0.5).astype(np.uint8), k).astype(np.float32)
    n = cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, m.shape).astype(np.float32), (0, 0), 6)
    dil = np.clip((cv2.GaussianBlur(dil, (0, 0), 2.2) + n * 0.6 - 0.5) * 6 + 0.5, 0, 1)
    out_rgb = PAPERW[None, None] * (1 - m[..., None]) + rgb * m[..., None]
    a = np.maximum(dil, m)
    sh = cv2.GaussianBlur(np.roll(np.roll(a, 9, 0), 6, 1), (0, 0), 7) * 0.32
    a2 = a + sh * (1 - a)
    rgb2 = (out_rgb * a[..., None] + np.array([10, 24, 32], np.float32) * (sh * (1 - a))[..., None]) / np.maximum(a2, 1e-4)[..., None]
    return {"img": to_rgba(rgb2, a2), "pts": {}}


def foto_piece(path, ancho, seed=1, trama=True, color=False):
    """Foto REAL como recorte de diario: entera (sin recortar), en trama de puntos, con borde blanco de tijera y sombra.
    `ancho` = ancho final en px. `color=True`: con sus colores reales (fotos de placas del taller), sin trama."""
    if color:
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        im = cv2.resize(im, None, fx=ancho / im.shape[1], fy=ancho / im.shape[1], interpolation=cv2.INTER_AREA)
        return color_piece(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]), 1, edge=10, seed=seed)
    im = cv2.imread(path, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
    sc = ancho / im.shape[1]
    im = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    im = cv2.createCLAHE(2.0, (8, 8)).apply((im * 255).astype(np.uint8)).astype(np.float32) / 255
    c = cutout(im, np.ones_like(im), edge=10, ht=trama, seed=seed, shadow=True)
    return {"img": c, "pts": {}}


def pt(name, cx, cy, ang, key):
    """Screen position of a named point on a placed piece."""
    pc = P[name]; h, w = pc["img"].shape[:2]; x, y = pc["pts"][key]
    vx, vy = x - w / 2, y - h / 2; a = math.radians(ang)
    return (cx + vx * math.cos(a) + vy * math.sin(a), cy - vx * math.sin(a) + vy * math.cos(a))


@functools.lru_cache(None)
def block(w, h, seed, shape="rect"):
    return paint_block(w, h, seed, shape=shape)


@functools.lru_cache(None)
def grid(w, h, seed):
    return grid_panel(w, h, seed)


@functools.lru_cache(None)
def plain_sheet(w, h, seed, color="beige"):
    return sheet(w, h, {"beige": BEIGE, "paper": PAPERW, "news": np.array([232, 227, 214], np.float32)}[color], seed)


def wrap(text, fnt, size, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, fnt, size) <= width: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines


@functools.lru_cache(None)
def clipping(headline, dek, body, w=400, seed=1):
    pad = 26; hsz, dsz, bsz = 27, 17, 13.5
    hl = wrap(headline.upper(), "serifb", hsz, w - 40); dl = wrap(dek, "italic", dsz, w - 40)
    colw = (w - 40 - 16) / 2
    bl = wrap(body, "serif", int(bsz), colw)
    half = (len(bl) + 1) // 2
    h = int(22 + len(hl) * hsz * 1.08 + 10 + len(dl) * dsz * 1.25 + 14 + half * bsz * 1.4 + 26)
    s = sheet(w, h, np.array([232, 226, 212], np.float32), seed)
    im = Image.new("L", s.shape[1::-1], 0); d = ImageDraw.Draw(im)
    y = pad + 18
    d.line([(pad + 20, pad + 10), (pad + w - 20, pad + 10)], fill=200, width=2)
    for l in hl: d.text((pad + 20, y), l, font=font("serifb", hsz), fill=255); y += hsz * 1.08
    y += 8
    for l in dl: d.text((pad + 20, y), l, font=font("italic", dsz), fill=230); y += dsz * 1.25
    y += 10; d.line([(pad + 20, y - 4), (pad + w - 20, y - 4)], fill=160, width=1)
    for ci in range(2):
        yy = y; x0 = pad + 20 + ci * (colw + 16)
        lines = bl[ci * half:(ci + 1) * half]
        for li, l in enumerate(lines):
            ws = l.split(); last = (li == len(lines) - 1 and ci == 1)
            if len(ws) > 1 and not last:   # justify
                tw = sum(font("serif", int(bsz)).getlength(x) for x in ws); gap = (colw - tw) / (len(ws) - 1); xx = x0
                for x in ws: d.text((xx, yy), x, font=font("serif", int(bsz)), fill=215); xx += font("serif", int(bsz)).getlength(x) + gap
            else:
                d.text((x0, yy), l, font=font("serif", int(bsz)), fill=215)
            yy += bsz * 1.4
    a = np.asarray(im, np.float32) / 255
    s[..., :3] = s[..., :3] * (1 - a[..., None]) + INK * a[..., None]
    return s


@functools.lru_cache(None)
def fig_tag(text, size=24):
    t = text_img(text, "elite", size, (29, 28, 32), 3, False)
    th, tw = t.shape[:2]
    s = sheet(tw + 10, th - 4, YEL, len(text) * 7, shadow=False, deckle=1.2)
    blend_local(s, t, 26 + 5 - 6, 26 - 2 - 6 + 2)
    return s


# ------------------------------------------------------------------ elements
# Every element: dict(kind, at, until?, ...). draw(el, canvas, f) handles appearance + boil.
def E(kind, at, **k):
    k.update(kind=kind, at=int(at)); return k


def draw_el(el, cv, f, b):
    at = el["at"]
    if f < at or f >= el.get("until", 10 ** 9): return
    t = f - at; key = (b, el.get("id", id(el)))
    bx, by, br = boil(key, f, el.get("boil", 1.5))
    k = el["kind"]
    if k in ("block", "grid", "sheet", "clip", "piece", "fig"):
        if k == "block": img = block(el["w"], el["h"], el.get("seed", 1), el.get("shape", "rect"))
        elif k == "grid": img = grid(el["w"], el["h"], el.get("seed", 2))
        elif k == "sheet": img = plain_sheet(el["w"], el["h"], el.get("seed", 3), el.get("color", "beige"))
        elif k == "clip": img = clipping(el["head"], el["dek"], el["body"], el.get("w", 400), el.get("seed", 4))
        elif k == "fig": img = fig_tag(el["text"], el.get("size", 24))
        elif el.get("seq"): img = P[el["seq"][min(t // 2, len(el["seq"]) - 1)]]["img"]
        else: img = P[el["name"]]["img"]
        sc = slap(t) if el.get("slap", True) else 1.0
        if el.get("spin"): br += el["spin"] * t
        dx = el.get("slide_from", 0) * (1 - ease_out(t / el.get("slide_len", 10))) if el.get("slide_from") else 0
        place(cv, img, el["x"] + bx + dx, el["y"] + by, el.get("ang", 0) + br, sc)
    elif k == "title":     # typed serif line(s)
        n = int(t * el.get("cps", 1.0)) + 1
        draw_text(cv, el["text"], el["x"] + bx * 0.4, el["y"] + by * 0.4, el.get("font", "serif"), el["size"], color=tuple(el.get("color", (20, 44, 58))), n=n, spacing=el.get("sp", 0), anchor=el.get("anchor", "lt"))
    elif k == "note":      # marker handwriting, written on fast
        lines = el["text"].split("\n"); n = int(t * 1.3) + 1
        for i, l in enumerate(lines):
            draw_text(cv, l, el["x"] + bx * 0.5, el["y"] + i * el["size"] * 1.05 + by * 0.5, "marker", el["size"], color=tuple(el.get("color", (20, 44, 58))), n=n, ang=el.get("ang", 0))
            n -= len(l)
            if n <= 0: break
    elif k == "ink":
        dur = el.get("dur", 12)
        frac = min(1.0, (t + 1) / dur)
        ink(cv, el["strokes"], frac, f, weight=el.get("w", 5), key=key, color=el.get("color", INK), kind=el.get("style", "marker"),
            dashed=el.get("dashed", False))
    elif k == "ransom":
        ransom(cv, el["text"], el["x"], el["y"], el["size"], f, at, seed=el.get("seed", 3), every=el.get("every", 3))
    elif k == "func":
        el["fn"](cv, f, t)


def add_sfx_for(els):
    for el in els:
        k, at = el["kind"], el["at"]
        if el.get("silent"): continue
        if k in ("block",): sfx("slap", at, 0.55)
        elif k in ("piece", "clip", "grid", "sheet", "fig") and el.get("slap", True): sfx("slap", at, 0.45)
        elif k == "title": sfx("type", at, 0.5)
        elif k == "note": sfx("marker", at, 0.6)
        elif k == "ink": sfx("marker" if el.get("style") != "highlight" else "scribble", at, 0.45 if el.get("style") != "highlight" else 0.35)
        elif k == "ransom":
            for i, c in enumerate(el["text"]):
                if c != " ": sfx("slap", at + i * el.get("every", 3), 0.4)


def fixie_seq(fixie_dir, scale=0.78, vaivenes=4):
    """Fixie animado para el CTA (nunca tieso): salta (P25) -> pulgar arriba (P27) -> vaivén del pulgar, en dos.
    Cuadros de `node fixie.cjs png P25 DIR` y `png P27 DIR` (1080x1350). Devuelve [] si no están."""
    if not os.path.exists(os.path.join(fixie_dir, "Fixie_P27_0036.png")): return []
    pasos = [("P25", i) for i in range(0, 57, 2)] + [("P27", i) for i in range(8, 37, 2)]
    pasos += [("P27", i) for i in (38, 40, 42, 44, 46, 44, 42, 40, 38, 36)] * vaivenes
    nombres = []
    for clip, i in pasos:
        n = f"fx_{clip}_{i}"
        if n not in P:
            im = cv2.imread(os.path.join(fixie_dir, f"Fixie_{clip}_{i:04d}.png"), cv2.IMREAD_UNCHANGED)[87:1212, 41:998]
            P[n] = color_piece(np.ascontiguousarray(im), scale)
        nombres.append(n)
    return nombres


def circle(cx, cy, rx, ry, seed=1, rot=-6):
    return [ellipse_pts(cx, cy, rx, ry, rot=rot, seed=seed)]


def arrow(ctrl, head=28):
    return arrow_strokes(spline(ctrl, 18), head)


