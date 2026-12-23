"""Mide en un video terminado dos reglas del estilo Vox: cada cuánto pasa algo nuevo en pantalla y cuánto naranja hay.
Uso: python3 herramientas/revisar_ritmo.py video.mp4 [--max 3.0]
Es una ayuda, no un veredicto: un movimiento lento y parejo no cuenta como "algo nuevo" aunque se vea bien."""
import argparse, subprocess
import numpy as np

w, h, fps = 108, 192, 10
p = argparse.ArgumentParser(); p.add_argument("video"); p.add_argument("--max", type=float, default=3.0); a = p.parse_args()
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps={fps},scale={w}:{h}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.int16)
if len(v) < fps: raise SystemExit("El video dura menos de un segundo")
camb = (np.abs(np.diff(v, axis=0)).max(-1) > 40).mean((1, 2))          # parte de la pantalla que cambió de golpe
hitos = [0.0]
for i, c in enumerate(camb):
    t = (i + 1) / fps
    if c > .02 and t - hitos[-1] >= .4: hitos.append(t)
dur = len(v) / fps; huecos = [(x, y) for x, y in zip(hitos, hitos[1:] + [dur]) if y - x > a.max]
r, g, b = v[..., 0], v[..., 1], v[..., 2]; nar = ((r > 190) & (g > 90) & (g < 175) & (b < 95)).mean((1, 2)) * 100
print(f"Duración {dur:.1f} s · {len(hitos)} cambios visuales · uno cada {dur / len(hitos):.1f} s")
print("Tramos quietos de más de %.1f s: %s" % (a.max, ", ".join(f"{x:.1f}–{y:.1f} s" for x, y in huecos) or "ninguno"))
print(f"Naranja en pantalla: {nar.mean():.1f} % de promedio, {np.percentile(nar, 95):.1f} % en los momentos con más (guía: 2 a 6 %)")
