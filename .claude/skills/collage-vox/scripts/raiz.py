"""Dónde está el repo. Los scripts se copian a una carpeta de trabajo, así que preparar.sh deja la ruta en repo.txt."""
import os
_t = os.path.join(os.path.dirname(os.path.abspath(__file__)), "repo.txt")
_arriba = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
RAIZ = os.environ.get("TECNOFIX_REPO") or (open(_t, encoding="utf-8").read().strip() if os.path.exists(_t) else
       _arriba if os.path.isdir(os.path.join(_arriba, "TECNOFIX_R05")) else "/home/user/tecnofix-identidad")
