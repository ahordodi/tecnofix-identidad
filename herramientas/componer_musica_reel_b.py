"""Pista B para reels de TECNOFIX: 96 BPM, Dm–Bb–F–C, piano eléctrico con swing, bajo sincopado y secciones.
Uso: python componer_musica_reel_b.py salida.wav DURACION [t_intro t_cierre]
  t_intro: segundos de introducción con poca instrumentación (por defecto 6)
  t_cierre: segundo en que entra el cierre con melodía (por defecto, los últimos 7 s)
Original, sintetizada con numpy; sin samples de terceros."""
import numpy as np, wave, sys
SR = 44100; BPM = 96; BEAT = 60 / BPM; BAR = 4 * BEAT
dur = float(sys.argv[2]); t_in = float(sys.argv[3]) if len(sys.argv) > 3 else 6.0
t_out = float(sys.argv[4]) if len(sys.argv) > 4 else dur - 7.0
n = int(SR * dur); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(11)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= n or i < 0: return
    j = min(n, i + len(sig)); a = (pan + 1) * np.pi / 4
    L[i:j] += sig[:j - i] * np.cos(a) * g; R[i:j] += sig[:j - i] * np.sin(a) * g
def ep(m, d, vel=1.0):                                   # piano eléctrico: FM suave con trémolo
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    s = np.sin(w * t + 1.6 * np.exp(-t * 5) * np.sin(2 * w * t)) + .25 * np.sin(2 * w * t) * np.exp(-t * 8)
    return vel * s * np.exp(-t * 2.2) * (1 - np.exp(-t * 400)) * (1 + .08 * np.sin(2 * np.pi * 5 * t))
def bass(m, d):
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    return (np.sin(w * t) + .35 * np.sin(2 * w * t) * np.exp(-t * 9)) * np.exp(-t * 3.5) * (1 - np.exp(-t * 300))
def kick():
    t = np.arange(int(.28 * SR)) / SR; return np.sin(2 * np.pi * (44 + 80 * np.exp(-t * 26)) * t) * np.exp(-t * 11)
def snare():
    t = np.arange(int(.2 * SR)) / SR
    return (.7 * rng.standard_normal(len(t)) * np.exp(-t * 24) + .5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30))
def hat(d=.05):
    t = np.arange(int(d * SR)) / SR; x = rng.standard_normal(len(t)); return np.diff(np.r_[0, x]) * np.exp(-t * 90)
def pluck(m, d=.5):
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    return (np.sin(w * t) + .5 * np.sin(2 * w * t) + .2 * np.sin(3 * w * t)) * np.exp(-t * 7) * (1 - np.exp(-t * 500))
CH = [[62, 65, 69, 72], [58, 62, 65, 69], [53, 57, 60, 64], [60, 64, 67, 70]]      # Dm7 Bbmaj7 Fmaj7 C7
BS = [38, 34, 41, 36]
MEL = [[77, 76, 74, 72], [74, 72, 70, 69], [72, 74, 76, 77], [76, 74, 72, 79]]     # melodía del cierre
SW = .58                                                    # swing de las corcheas
k = 0; t = 0.0
while t < dur:
    sec = 'intro' if t < t_in - .01 else 'cierre' if t >= t_out - .01 else 'cuerpo'
    c = CH[k % 4]; br = (sec == 'cuerpo' and k % 8 == 7)   # cada 8 compases, medio compás de respiro
    for b, (off, vel) in enumerate([(0, 1), (1 + SW, .7), (2.5, .85), (3 + SW, .6)]):     # acordes sincopados
        if sec == 'intro' and b in (1, 3): continue
        for q, m in enumerate(c): add(ep(m, 1.6, vel), t + off * BEAT + q * .012, pan=-.5 + q * .33, g=.055)
    if sec != 'intro':
        for off, d in [(0, .9), (1.5, .4), (2, .9), (3 + SW, .35)]:
            if br and off >= 2: continue
            add(bass(BS[k % 4] + (12 if off == 1.5 else 0), d * BEAT), t + off * BEAT, g=.22)
        for b in range(4):
            if br and b >= 2: continue
            if b in (0, 2): add(kick(), t + b * BEAT, g=.42)
            if b == 2 and k % 2: add(kick(), t + (b + SW) * BEAT, g=.25)
            if b in (1, 3): add(snare(), t + b * BEAT, pan=.1, g=.11)
            add(hat(), t + b * BEAT, pan=.45, g=.035); add(hat(.035), t + (b + SW) * BEAT, pan=-.45, g=.025)
    else:
        for b in (1, 3): add(hat(.08), t + b * BEAT, pan=.4, g=.03)
    if sec == 'cierre':
        for b, m in enumerate(MEL[k % 4]): add(pluck(m, .7), t + b * BEAT, pan=.25 if b % 2 else -.25, g=.085)
    elif sec == 'cuerpo' and k % 4 == 3:
        for j, m in enumerate([c[3] + 12, c[2] + 12, c[1] + 12]): add(pluck(m, .4), t + (2.5 + j * .5) * BEAT, pan=.6 - j * .6, g=.05)
    t += BAR; k += 1
fo = int(2.0 * SR); env = np.linspace(1, 0, fo) ** 1.5; L[-fo:] *= env; R[-fo:] *= env
fi = int(.15 * SR); L[:fi] *= np.linspace(0, 1, fi); R[:fi] *= np.linspace(0, 1, fi)
st = np.tanh(np.stack([L, R], 1) * 1.6); st /= np.abs(st).max() / .85
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
