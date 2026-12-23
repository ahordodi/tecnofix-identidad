"""Portada del reel de limpieza: antes y después enteros en el corcho. Todo lo importante entra en el recorte 4:5 (y 285-1634)."""
import corchoscene as c, numpy as np, cv2
c.setup(); W, H = 1080, 1920; cam = (540, 960, 1.0)
cv = c.PAPEL["c"][0][:H, :W].astype(np.float32).copy()
c.pega(cv, cam, "amd_antes", 283, 1072, 2.2, .535); c.pega(cv, cam, "amd_despues", 797, 1098, -2.2, .535)
c.hilo(cv, (283, 748), (797, 774), 1, grosor=8, panza=.09)
for x, y in ((283, 748), (797, 774)): c.pega(cv, cam, "chinche", x, y)
c.pega(cv, cam, c.tira("¿TU COMPU\nRESPIRA?", 142, c.NARANJA), 540, 480, 1.2)
c.pega(cv, cam, c.tira("ANTES", 84), 268, 1430, 3); c.pega(cv, cam, c.tira("DESPUÉS", 84, c.NARANJA), 800, 1454, -2)
cv *= c.PAPEL["v"]; o = cv2.cvtColor(np.clip(cv, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR); cv2.imwrite("portada.png", o)
