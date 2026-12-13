"""Baja la vista previa HQ (mp3) de sonidos CC0 de Freesound y escribe el manifiesto.
Uso: python fs_bajar.py candidatos.json DESTINO  (la selección está abajo)."""
import json, re, subprocess, sys, time, unicodedata, urllib.request
from pathlib import Path
SEL = {
 "musica/alegre": [335361, 320089, 520192, 561190, 389758, 666720],
 "musica/electronica": [51278, 473996, 330830, 554256, 607304],
 "musica/funky": [520845, 614130, 168578],
 "musica/lofi": [670039, 691837, 659451, 264081, 561282, 629147],
 "musica/hiphop": [719540, 790942, 790954],
 "musica/tecnologia": [524308, 455855, 391438, 466445],
 "efectos/whoosh": [60013, 683096, 683101, 60007, 169867],
 "efectos/pop": [319107, 447910, 221091, 401542, 321163],
 "efectos/click": [678248, 171697, 342200, 256455, 467951],
 "efectos/ding": [571512, 571513, 717771, 635665, 349502],
 "efectos/error": [648462, 331912, 419023],
 "efectos/glitch": [534695, 237607, 434657, 349900, 347698],
 "efectos/teclado": [323432, 416777, 640365, 194799],
 "efectos/taller": [179725, 171306, 146950, 352805, 271096],
 "efectos/encendido": [351878, 320664, 415594, 250104, 564237],
 "efectos/impresora": [345053, 145265, 546605],
 "efectos/consola": [735803, 548371, 267883],
 "efectos/riser": [685256, 685255, 464250, 523088],
 "efectos/golpe": [177242, 222517, 271945],
}
cand, dest = json.load(open(sys.argv[1])), Path(sys.argv[2])
todos = {r["id"]: r for g in cand.values() for rs in g.values() for r in rs}
def slug(s):
    s = unicodedata.normalize("NFKD", Path(s).stem).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:40]
def medir(p):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
    e = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", e); pk = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", e)
    return round(dur, 2), float(lufs[-1]) if lufs else None, pk[-1] if pk else None
man = []
for carpeta, ids in SEL.items():
    (dest / carpeta).mkdir(parents=True, exist_ok=True)
    for i in ids:
        r = todos[i]
        assert "publicdomain/zero" in r["license"], (i, r["license"])
        nombre = f"{slug(r['name'])}_fs{i}.mp3"; p = dest / carpeta / nombre
        if not p.exists():
            urllib.request.urlretrieve(r["previews"]["preview-hq-mp3"], p); time.sleep(0.5)
        dur, lufs, pico = medir(str(p))
        man.append({"archivo": f"{carpeta}/{nombre}", "categoria": carpeta, "titulo": r["name"], "autor": r["username"],
                    "licencia": "CC0 1.0", "licencia_url": r["license"], "fuente": r["url"], "freesound_id": i,
                    "duracion_s": dur, "lufs": lufs, "pico_dbfs": pico, "valoracion": round(r["avg_rating"], 2), "descargas": r["num_downloads"],
                    "etiquetas": r["tags"][:12]})
        print(f"{carpeta:20} {dur:6.1f}s {str(lufs):>6} LUFS  {nombre}")
json.dump(man, open(dest / "manifiesto.json", "w"), ensure_ascii=False, indent=1)
print(len(man), "archivos")
