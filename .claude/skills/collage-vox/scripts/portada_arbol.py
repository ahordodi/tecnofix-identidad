"""Portada de la variante: árbol armado con las tarjetas, título grande. Todo lo importante entra en el recorte 4:5 (y 285-1634)."""
import arbolscene as a, numpy as np, cv2
from lib import *
a.setup(); f = 1060; z, x, y = 1.0, 540, 806
cv = a.arbol(f, z, x, y); a.estrella(cv, f, z, x, y); a.regalos(cv, z, x, y)
im = a.nv.FX6[20 % len(a.nv.FX6)]; place(cv, im, 540, 1382, 0, 470 / 860)
np.random.seed(1)
place(cv, a.tira(940, 270, 31), 540, 432, -1)
ransom(cv, "¿PLAY NUEVA?", 540, 374, 112, 99, 0, seed=5, every=0); ransom(cv, "CUIDALA ASÍ", 540, 492, 112, 99, 0, seed=8, every=0)
cv *= make_paper()[..., None] * .5 + .5
cv2.imwrite("portada.png", cv2.cvtColor(np.clip(cv, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)); cv2.imwrite("portada_chk.png", cv2.resize(cv2.imread("portada.png")[285:1635], (540, 675), interpolation=cv2.INTER_AREA))
