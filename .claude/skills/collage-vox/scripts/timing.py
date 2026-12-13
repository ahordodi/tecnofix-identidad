"""Tiempos por palabra -> timing.json (palabras con frame y beat).
Con voz:      python3 timing.py tiempos.json      (salida de alinear.py de becario-reels: frases[].palabras[{w,t}])
Sin voz aún:  python3 timing.py --estimar guion.txt  (una línea por beat; reparte por sílabas a ~2,7 palabras/s, solo para previas)
Cada frase/línea es un beat."""
import os, sys, json, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ]", "", w)


def syl(w):
    return max(1, len(re.findall(r"[aeiouyáéíóú]+", w.lower())) + (3 if w.isdigit() else 0))


words, dur = [], 0.0
if sys.argv[1] == "--estimar":
    lineas = [l.strip() for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
    t = 0.1
    for b, l in enumerate(lineas):
        l = re.sub(r"\[[^\]]*\]", "", l).strip(); ws = l.split(); tot = sum(syl(w) for w in ws)
        span = len(ws) / 2.7
        for w in ws:
            words.append({"w": norm(w), "raw": w, "t": round(t, 3), "f": round(t * FPS), "span": b}); t += span * syl(w) / tot
        t += 0.35
    dur = t
else:
    T = json.load(open(sys.argv[1], encoding="utf-8"))
    for b, fr in enumerate(T["frases"]):
        for p in fr["palabras"]:
            words.append({"w": norm(p["w"]), "raw": p["w"], "t": p["t"], "f": round(p["t"] * FPS), "span": b})
    dur = T["duracion"]
beats = sorted(set(w["span"] for w in words))
json.dump({"words": words, "beats": beats, "duration": round(dur, 3)}, open(os.path.join(HERE, "timing.json"), "w"), ensure_ascii=False, indent=1)
print(len(words), "palabras,", len(beats), "beats,", round(dur, 2), "s")
