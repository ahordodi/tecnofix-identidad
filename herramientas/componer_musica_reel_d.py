"""Pista D para reels de TECNOFIX: 112 BPM, D–A–Bm–G, punteo tipo guitarra (Karplus-Strong), palmas, bajo y glockenspiel.
Uso: python componer_musica_reel_d.py salida.wav DURACION [BPM] [TRANSPOSICION_SEMITONOS] [ORDEN]
  ORDEN "b" usa G–D–Bm–A en vez de D–A–Bm–G; con BPM, transposición y orden se sacan variantes para no repetir música.
Luminosa y de bienvenida (reel de presentación); distinta de las pistas A, B y C. Original, sintetizada con numpy; sin samples."""
import numpy as np, wave, sys
SR = 44100; BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 112; BEAT = 60 / BPM; BAR = 4 * BEAT
dur = float(sys.argv[2]); n = int(SR * dur); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(7)
f = lambda m: 440 * 2 ** ((m - 69) / 12)


def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= n or i < 0: return
    j = min(n, i + len(sig)); a = (pan + 1) * np.pi / 4
    L[i:j] += sig[:j - i] * np.cos(a) * g; R[i:j] += sig[:j - i] * np.sin(a) * g


def punteo(m, d=1.2):                       # cuerda pulsada (Karplus-Strong)
    p = int(SR / f(m)); buf = rng.uniform(-1, 1, p); out = np.zeros(int(d * SR))
    for i in range(len(out)):
        out[i] = buf[i % p]; buf[i % p] = .498 * (buf[i % p] + buf[(i + 1) % p])
    return out * (1 - np.exp(-np.arange(len(out)) / SR * 900))


def glock(m, d=.9):
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    return (np.sin(w * t) + .25 * np.sin(2.76 * w * t) * np.exp(-t * 12)) * np.exp(-t * 5)


def bajo(m, d):
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    return (np.sin(w * t) + .25 * np.sin(2 * w * t)) * np.exp(-t * 3) * (1 - np.exp(-t * 300))


def palma():
    t = np.arange(int(.18 * SR)) / SR; s = rng.normal(0, 1, len(t))
    s = np.convolve(s, [1, -1], 'same')                         # quita graves
    return s * (np.exp(-t * 40) + .5 * np.exp(-((t - .012) * 300) ** 2) + .4 * np.exp(-((t - .024) * 300) ** 2))


def bombo():
    t = np.arange(int(.35 * SR)) / SR
    return np.sin(2 * np.pi * (50 * t + 60 / 25 * (1 - np.exp(-t * 25)))) * np.exp(-t * 9)


def shaker():
    t = np.arange(int(.09 * SR)) / SR; s = np.diff(rng.normal(0, 1, len(t) + 1), 2, prepend=0)[:len(t)]
    return s * np.exp(-t * 60) * np.minimum(1, t / .01)


def pad(ms, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f(m) * t * (1 + .0015 * k)) for k, m in enumerate(ms)) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)


ACORDES = [(50, [62, 66, 69, 74]), (45, [61, 64, 69, 73]), (47, [62, 66, 71, 74]), (43, [62, 67, 71, 74])]  # D A Bm G
if len(sys.argv) > 5 and sys.argv[5] == 'b': ACORDES = [ACORDES[3], ACORDES[0], ACORDES[2], ACORDES[1]]
TR = int(sys.argv[4]) if len(sys.argv) > 4 else 0
ACORDES = [(r + TR, [m + TR for m in ns]) for r, ns in ACORDES]
cache = {}
nb = int(dur / BAR) + 1
for b in range(nb):
    t0 = b * BAR; raiz, notas = ACORDES[b % 4]; lleno = b >= 1
    add(pad([m - 12 for m in notas[:3]], BAR + .4), t0, -.4, .04); add(pad([m for m in notas[1:]], BAR + .4), t0, .4, .025)
    patron = [0, 2, 1, 3, 2, 1, 3, 2]                            # arpegio en corcheas
    for k, idx in enumerate(patron):
        m = notas[idx]; s = cache.setdefault(m, punteo(m))
        add(s, t0 + k * BEAT / 2, -.7 + 1.4 * (k % 2), .22 if k % 2 == 0 else .16)
    if lleno:
        add(bajo(raiz, BEAT * 1.5), t0, 0, .30); add(bajo(raiz, BEAT), t0 + 2.5 * BEAT, 0, .22)
        for k in range(4):
            if k in (0, 2): add(bombo(), t0 + k * BEAT, 0, .40)
            else: add(palma(), t0 + k * BEAT, .15, .10)
        for k in range(8):
            add(shaker(), t0 + k * BEAT / 2 + .01, .55 if k % 2 else -.55, .05 if k % 2 else .03)
    if b % 2 == 1 and b >= 2:                                  # respuesta de glockenspiel cada dos compases
        for k, m in enumerate([notas[3] + 12, notas[2] + 12, notas[3] + 14]):
            add(glock(m), t0 + 2 * BEAT + k * BEAT / 2, .35, .07)

env = np.ones(n); m = int(1.5 * SR); env[-m:] = np.linspace(1, 0, m)
mx = np.stack([L, R], 1) * env[:, None]; mx /= np.abs(mx).max() / .8
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print(sys.argv[1], dur, 's')
