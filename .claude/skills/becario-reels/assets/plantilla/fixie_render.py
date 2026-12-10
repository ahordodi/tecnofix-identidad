"""Renderiza a Fixie animado (secuencia PNG en public/fixie) según fixie_linea.json.

Uso (desde la carpeta del proyecto del reel):
  python fixie_render.py
Variables de entorno:
  TECNOFIX_REPO  carpeta del repo tecnofix-identidad (para encontrar herramientas/fixie_anim.py)
  FIXIE_RIG      carpeta FIXIE_F13/herramientas (rama main del repo; ver fixie_anim.py)
"""
import json, os, sys
from pathlib import Path

repo = Path(os.environ.get("TECNOFIX_REPO", Path(__file__).resolve().parents[5]))
sys.path.insert(0, str(repo / "herramientas"))
from fixie_anim import render  # noqa: E402

c = json.load(open("fixie_linea.json", encoding="utf-8"))
n = render([tuple(x) for x in c["linea"]], c["duracion"], 30, "public/fixie",
           escala=c["escala"], lienzo=tuple(c["lienzo"]), origen=tuple(c["origen"]))
print(n, "cuadros")
