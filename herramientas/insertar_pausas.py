"""Inserta silencios tras frases ya alineadas: python pausas.py PROYECTO '{"3":0.5,"6":1.3}' (frases desde 1)."""
import json, sys
import numpy as np, soundfile as sf
proy, pausas = sys.argv[1], {int(k): float(v) for k, v in json.loads(sys.argv[2]).items()}
tp = f"{proy}/src/datos/tiempos.json"
t = json.load(open(tp, encoding="utf-8"))
audio, sr = sf.read(f"{proy}/public/voz.wav", always_2d=True)
fr = t["frases"]
for n in sorted(pausas, reverse=True):  # de atrás hacia adelante: los cortes previos no se mueven
    i = n - 1
    corte = (fr[i]["fin"] + fr[i + 1]["inicio"]) / 2
    s = int(round(corte * sr)); d = pausas[n]
    audio = np.concatenate([audio[:s], np.zeros((int(round(d * sr)), audio.shape[1])), audio[s:]])
    for f in fr[i + 1:]:
        f["inicio"] = round(f["inicio"] + d, 3); f["fin"] = round(f["fin"] + d, 3)
        for p in f["palabras"]: p["t"] = round(p["t"] + d, 3)
    t["duracion"] = round(t["duracion"] + d, 3)
sf.write(f"{proy}/public/voz.wav", audio, sr)
json.dump(t, open(tp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("duración", t["duracion"])
