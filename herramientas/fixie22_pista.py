"""Arma public/fixie/NNNN.png (cuadros globales del reel) con movimientos del motor Fixie 2.2 y escribe src/datos/fixie.json.
Uso: python fixie22_pista.py PROYECTO pista.json   (MOTOR = carpeta 12_Esqueleto_maestro en la variable FIXIE_MOTOR)
pista.json: {"cuadros": N, "tramos": [{"desde","hasta","x","y","esc","lado","clips": ["P02","P11"] o [["P01", 26]]}]}"""
import json, os, shutil, subprocess, sys
from pathlib import Path
proy, pista = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8"))
motor = Path(os.environ["FIXIE_MOTOR"]); cache = Path(os.environ.get("FIXIE_CACHE", "/tmp/fixie22_cache"))
def clip(cod):
    d = cache / cod
    if not d.exists() or not any(d.iterdir()):
        d.mkdir(parents=True, exist_ok=True)
        subprocess.run(["node", "fixie.cjs", "png", cod, str(d)], cwd=motor, check=True, capture_output=True)
    return sorted(d.glob("*.png"))
dest = proy / "public" / "fixie"; shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True)
for t in pista["tramos"]:
    cuadros = []
    for c in t.pop("clips"):
        cod, n = (c, None) if isinstance(c, str) else c
        fs = clip(cod); cuadros += fs[:n] if n else fs
    for k, f in enumerate(range(t["desde"], t["hasta"])):
        shutil.copyfile(cuadros[min(k, len(cuadros) - 1)], dest / f"{f:04d}.png")
json.dump({"cuadros": pista["cuadros"], "w": 1080, "h": 1350, "tramos": pista["tramos"]}, open(proy / "src/datos/fixie.json", "w"), indent=1)
print(len(list(dest.iterdir())), "cuadros de Fixie")
