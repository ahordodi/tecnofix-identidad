"""Ilustraciones a color del usuario (PNG 2048x2048 con transparencia) preparadas para el collage.
Carpeta: ILUS (por defecto ./ilus): chip.png, disipador.png, cooler.png, termo.png.
  - chip / disipador comparten la misma placa: mismo ancho y misma base -> se reemplazan uno por otro en su lugar.
  - cooler: se separa en marco fijo + aspas (que giran alrededor del centro del ventilador).
  - termo: se arma la columna roja subiendo en N cuadros (para una pieza con `seq`)."""
import os
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
ILUS = os.environ.get("ILUS", os.path.join(HERE, "ilus"))


def leer(nombre):
    """Siempre en lienzo de 2048 px (las coordenadas de abajo están medidas ahí); el repo guarda copias de 1024."""
    im = cv2.imread(os.path.join(ILUS, nombre), cv2.IMREAD_UNCHANGED)
    if im.shape[1] != 2048: im = cv2.resize(im, (2048, 2048), interpolation=cv2.INTER_CUBIC)
    return im


def bbox(im, th=8):
    ys, xs = np.where(im[..., 3] > th)
    return xs.min(), xs.max() + 1, ys.min(), ys.max() + 1


def recortar(im, caja=None):
    x0, x1, y0, y1 = caja or bbox(im)
    return np.ascontiguousarray(im[y0:y1, x0:x1])


# ------------------------------------------------------------------ ventilador
HUB = (1021, 913)        # centro del ventilador en cooler.png (HoughCircles)
R_ASPAS = 644            # radio interior del aro beige (las aspas terminan en ~640)


def cooler_partes():
    """-> (marco BGRA recortado, aspas BGRA cuadradas centradas en el eje, desplazamiento eje - centro del marco)."""
    im = leer("cooler.png")
    b, g, r = [im[..., i].astype(np.int32) for i in range(3)]
    yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]
    d = np.hypot(xx - HUB[0], yy - HUB[1])
    disco = d < R_ASPAS
    rojo = ((r - g > 45) & (r - b > 45) & disco).astype(np.uint8)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    aspas_m = cv2.morphologyEx(rojo, cv2.MORPH_CLOSE, k)
    aspas_m = cv2.dilate(aspas_m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) & disco
    aspas = im.copy(); aspas[..., 3] = np.minimum(im[..., 3], aspas_m * 255)

    # marco: el interior del aro pasa a ser aletas de metal dibujadas (lo que se ve detrás de las aspas al girar)
    fondo = np.zeros(im.shape[:2] + (3,), np.uint8); fondo[:] = (114, 102, 91)           # gris pizarra (BGR)
    for y in range(0, im.shape[0], 42):
        cv2.rectangle(fondo, (0, y + 8), (im.shape[1], y + 26), (214, 207, 200), -1)
        cv2.line(fondo, (0, y + 8), (im.shape[1], y + 8), (54, 43, 29), 3)
        cv2.line(fondo, (0, y + 26), (im.shape[1], y + 26), (54, 43, 29), 3)
    for x in (HUB[0] - 330, HUB[0] - 110, HUB[0] + 110, HUB[0] + 330):
        cv2.rectangle(fondo, (x - 9, 0), (x + 9, im.shape[0]), (66, 56, 44), -1)
    marco = im.copy()
    m3 = disco[..., None]
    marco[..., :3] = np.where(m3, fondo, im[..., :3])
    marco[..., 3] = np.where(disco, 255, im[..., 3])
    cv2.circle(marco, HUB, R_ASPAS, (54, 43, 29, 255), 8, cv2.LINE_AA)

    caja = bbox(im)
    marco_c = recortar(marco, caja)
    cmx, cmy = (caja[0] + caja[1]) / 2, (caja[2] + caja[3]) / 2
    h = R_ASPAS + 4
    aspas_c = np.ascontiguousarray(aspas[HUB[1] - h:HUB[1] + h, HUB[0] - h:HUB[0] + h])
    return marco_c, aspas_c, (HUB[0] - cmx, HUB[1] - cmy)


# ------------------------------------------------------------------ termómetro
def termo_niveles(n=26, curva=0.8):
    """Lista de n imágenes BGRA: la columna roja sube desde el bulbo hasta el tope del dibujo."""
    im = recortar(leer("termo.png"))
    b, g, r = [im[..., i].astype(np.int32) for i in range(3)]
    rojo_todo = (r > 150) & (r - g > 70) & (r - b > 70)
    cs = rojo_todo.sum(0); banda = cs > cs.max() * 0.3                  # columnas del caño (no las rayitas)
    xs = np.where(banda)[0]; x0, x1 = xs.min() - 3, xs.max() + 4
    rojo = np.zeros_like(rojo_todo); rojo[:, x0:x1] = rojo_todo[:, x0:x1]
    ancho = rojo.sum(1)
    cano = np.median(ancho[ancho > 0])                                  # ancho típico de la columna del caño
    filas = np.where(ancho >= cano * 0.7)[0]
    tope = filas.min()                                                   # arriba de la columna (sin las rayitas)
    ancho_todo = rojo_todo.sum(1)
    bulbo = filas[np.argmax(ancho_todo[filas] > cano * 1.6)]            # donde empieza el bulbo
    lleno_hasta = bulbo - 10
    vacio = im.copy()
    plantilla = im[max(0, tope - 30), x0:x1, :3]                       # color del caño vacío, columna por columna
    suave = (r - g > 30) & (r - b > 30)                                  # incluye el borde suavizado del rojo
    for y in range(tope - 8, lleno_hasta):
        fila = suave[y, x0:x1]
        vacio[y, x0:x1, :3][fila] = plantilla[fila]
    # las rayitas de "alarma" solo en el último cuadro
    ping = np.zeros(suave.shape, np.uint8); ping[:tope - 8] = suave[:tope - 8]    # todo lo rojo arriba del caño
    ping = cv2.dilate(ping, np.ones((7, 7), np.uint8))
    vacio[..., :3] = cv2.inpaint(np.ascontiguousarray(vacio[..., :3]), ping, 6, cv2.INPAINT_TELEA)
    salida = []
    for i in range(n):
        lv = ((i + 1) / n) ** curva
        y = int(lleno_hasta - (lleno_hasta - tope) * lv)
        fr = im.copy() if i == n - 1 else vacio.copy()
        fr[y:, x0:x1, :3] = im[y:, x0:x1, :3]
        salida.append(fr)
    return salida, (tope, im.shape[0])


# ------------------------------------------------------------------ ventilador suelto (dos archivos: marco + aspas)
EJE_V = (1023, 1026)     # centro en ventilador.png y aspas.png (HoughCircles, coinciden)
R_ARO_V = 748            # borde interior del aro (las aspas llegan a ~717)


def aletas(shape, eje):
    """Aletas de metal dibujadas: lo que se ve detrás de las aspas cuando giran."""
    fondo = np.zeros(shape[:2] + (3,), np.uint8); fondo[:] = (114, 102, 91)
    for y in range(0, shape[0], 42):
        cv2.rectangle(fondo, (0, y + 8), (shape[1], y + 26), (214, 207, 200), -1)
        cv2.line(fondo, (0, y + 8), (shape[1], y + 8), (54, 43, 29), 3)
        cv2.line(fondo, (0, y + 26), (shape[1], y + 26), (54, 43, 29), 3)
    for x in (eje[0] - 380, eje[0] - 130, eje[0] + 130, eje[0] + 380):
        cv2.rectangle(fondo, (x - 10, 0), (x + 10, shape[0]), (66, 56, 44), -1)
    return fondo


def ventilador_partes():
    """-> (marco fijo BGRA recortado, aspas BGRA cuadradas centradas en el eje, desplazamiento eje - centro del marco)."""
    im = leer("ventilador.png"); asp = leer("aspas.png")
    yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]
    disco = np.hypot(xx - EJE_V[0], yy - EJE_V[1]) < R_ARO_V
    marco = im.copy()
    marco[..., :3] = np.where(disco[..., None], aletas(im.shape, EJE_V), im[..., :3])
    marco[..., 3] = np.where(disco, 255, im[..., 3])
    cv2.circle(marco, EJE_V, R_ARO_V, (54, 43, 29, 255), 9, cv2.LINE_AA)
    caja = bbox(im)
    cmx, cmy = (caja[0] + caja[1]) / 2, (caja[2] + caja[3]) / 2
    h = R_ARO_V - 10
    aspas = np.ascontiguousarray(asp[EJE_V[1] - h:EJE_V[1] + h, EJE_V[0] - h:EJE_V[0] + h])
    return recortar(marco, caja), aspas, (EJE_V[0] - cmx, EJE_V[1] - cmy)
