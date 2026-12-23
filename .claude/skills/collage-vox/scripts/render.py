"""Renderiza en paralelo, mezcla voz + efectos reales de la biblioteca y une todo en out/mapa.mp4 (1080x1920, 30 fps, 48 kHz).
La música va después, con herramientas/mezclar_reel.sh (baja sola bajo la voz y deja −14 LUFS).
Uso: python3 render.py [--audio]   (--audio rehace solo el sonido)
Variables: SONIDOS=carpeta de efectos (por defecto la biblioteca 13_Sonidos del repo), VOZ=voz.wav"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys, subprocess, json
import numpy as np
from multiprocessing import Process

sys.path.insert(0, HERE)
from lib import W, H, FPS
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
SR = 48000
NPROC = max(1, min(4, os.cpu_count() or 2))
from raiz import RAIZ
SON = os.environ.get("SONIDOS", os.path.join(RAIZ, "TECNOFIX_R05/13_Sonidos/efectos"))
VOZ = os.environ.get("VOZ", os.path.join(HERE, "voz.wav"))
# nombre del evento -> archivo de la biblioteca (CC0, ver 13_Sonidos/manifiesto.json)
MAPA_SFX = {"ding": "ding/soft_notifications_bell_highding_fs571512.mp3", "slap": "papel/rolled_paper_slapping_8_fs131359.mp3", "marker": "marcador/sharpie_marker_drawing_circle_01_fs321137.mp3",
            "scribble": "marcador/underlining_stroke_on_paper_fs428338.mp3", "type": "teclado/keyboard5_fs194799.mp3",
            "whoosh": "whoosh/swoosh_fs169867.mp3", "slide": "papel/paperslide_fs464302.mp3",
            "glitch": "glitch/tv_glitch_fs534695.mp3", "click": "click/mouse_click_fs256455.mp3", "pop": "pop/pop_sound_fs401542.mp3",
            "hiss": "glitch/electric_static_interference_sound_fs347698.mp3"}


ESCENA = os.environ.get("ESCENA", "mapscene")   # mapscene (mapa) o el módulo de una escena de tablero


def worker(i, a, b):
    import importlib; scene = importlib.import_module(ESCENA)
    scene.setup()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", f"{OUT}/seg{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(a, b):
        p.stdin.write(scene.frame(f).tobytes())
        if f % 100 == 0: print(f"w{i} {f}/{b}", flush=True)
    p.stdin.close(); p.wait()


def leer(path, maxs=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path] + (["-t", str(maxs)] if maxs else []) + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def mix(events, dur_frames, vo_start):
    vo = leer(VOZ) if os.path.exists(VOZ) else np.zeros(SR, np.float32)
    N = int(dur_frames / FPS * SR) + SR; bus = np.zeros(N, np.float32)
    off = int(vo_start / FPS * SR); bus[off:off + len(vo)] += vo[:N - off]
    ref = max(0.05, float(np.percentile(np.abs(vo), 99.5))) if vo.any() else 0.3
    S = {}
    for k, rel in MAPA_SFX.items():
        x = leer(os.path.join(SON, rel), 1.2)
        fade = np.minimum(1, (len(x) - np.arange(len(x))) / (0.08 * SR)); x = x * fade
        S[k] = x / (np.abs(x).max() + 1e-9)
    last = {}
    for name, f, vol in sorted(events, key=lambda e: e[1]):
        if f - last.get(name, -99) < 4: continue          # junta golpes casi simultáneos
        last[name] = f
        s0 = int(f / FPS * SR); clip = S[name] * vol * ref * 0.5
        bus[s0:s0 + len(clip)] += clip[:max(0, N - s0)]
    bus = bus[:int(dur_frames / FPS * SR)]
    bus /= max(1.0, np.abs(bus).max() / 0.97)
    import wave
    with wave.open(f"{OUT}/mix.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bus * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    import importlib, scene as base; scene = importlib.import_module(ESCENA)
    scene.setup(); D = scene.DUR
    if "--audio" not in sys.argv:
        cortes = [round(D * k / NPROC / 2) * 2 for k in range(NPROC)] + [D]
        ps = [Process(target=worker, args=(i, cortes[i], cortes[i + 1])) for i in range(NPROC)]
        [p.start() for p in ps]; [p.join() for p in ps]
        open(f"{OUT}/list.txt", "w").write("".join(f"file 'seg{i}.mp4'\n" for i in range(NPROC)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{OUT}/video.mp4"], check=True)
    mix(scene.SFX, D, base.VO_START)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/mix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", str(SR), "-shortest", "-movflags", "+faststart", f"{OUT}/mapa.mp4"], check=True)
    json.dump(scene.SFX, open(f"{OUT}/sfx_events.json", "w"))
    print("listo", D, "cuadros,", len(scene.SFX), "efectos ->", f"{OUT}/mapa.mp4")
