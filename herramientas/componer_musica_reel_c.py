"""Pista C para reels de TECNOFIX: 104 BPM, Em9–Cmaj7–G–D, pulso de sintetizador en semicorcheas, marimba y bombo suave.
Uso: python componer_musica_reel_c.py salida.wav DURACION [t_intro t_cierre]
Más «tech» y curiosa que las pistas A y B. Original, sintetizada con numpy; sin samples de terceros."""
import numpy as np, wave, sys
SR = 44100; BPM = 104; BEAT = 60 / BPM; BAR = 4 * BEAT
dur = float(sys.argv[2]); t_in = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
t_out = float(sys.argv[4]) if len(sys.argv) > 4 else dur - 8.0
n = int(SR * dur); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(23)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= n or i < 0: return
    j = min(n, i + len(sig)); a = (pan + 1) * np.pi / 4
    L[i:j] += sig[:j - i] * np.cos(a) * g; R[i:j] += sig[:j - i] * np.sin(a) * g
def pulso(m, d, brillo):                     # sintetizador de pulso filtrado, corto
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    s = sum(np.sin(k * w * t) / k for k in (1, 2, 3, 5, 7) if k <= 1 + 6 * brillo)
    return s * np.exp(-t * 14) * (1 - np.exp(-t * 600))
def marimba(m, d=.6):
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    return (np.sin(w * t) + .4 * np.sin(4 * w * t) * np.exp(-t * 30)) * np.exp(-t * 6) * (1 - np.exp(-t * 800))
def pad(ms, d):
    t = np.arange(int(d * SR)) / SR
    s = sum(np.sin(2 * np.pi * f(m) * t * (1 + .002 * k)) for k, m in enumerate(ms))
    e = np.minimum(1, t / .6) * np.minimum(1, (d - t) / .6)
    return s * e
def bass(m, d):
    t = np.arange(int(d * SR)) / SR; w = 2 * np.pi * f(m)
    return (np.sin(w * t) + .3 * np.sin(2 * w * t)) * np.exp(-t * 4) * (1 - np.exp(-t * 300))
def kick():
    t = np.arange(int(.3 * SR)) / SR; return np.sin(2 * np.pi * (46 + 70 * np.exp(-t * 28)) * t) * np.exp(-t * 10)
def clap():
    t = np.arange(int(.18 * SR)) / SR; x = rng.standard_normal(len(t))
    return x * (np.exp(-t * 30) + .5 * np.exp(-np.maximum(0, t - .012) * 40)) * .6
def hat(d=.04):
    t = np.arange(int(d * SR)) / SR; return np.diff(np.r_[0, rng.standard_normal(len(t))]) * np.exp(-t * 110)
CH = [[52, 55, 59, 62, 66], [48, 52, 55, 59, 64], [43, 47, 50, 55, 59], [50, 54, 57, 62, 66]]   # Em9 Cmaj7 G D
BS = [40, 36, 43, 38]
ARP = [0, 2, 4, 3, 1, 3, 4, 2]
k = 0; t = 0.0
while t < dur:
    sec = 'intro' if t < t_in - .01 else 'cierre' if t >= t_out - .01 else 'cuerpo'
    c = CH[k % 4]
    add(pad([m + 12 for m in c[1:4]], BAR + .3), t, g=.022)
    br = sec == 'intro' or (k % 8 == 7)
    for s in range(16):                              # pulso en semicorcheas
        m = c[ARP[s % 8]] + 12; acc = 1.0 if s % 4 == 0 else .55
        if sec == 'intro' and s % 2: continue
        add(pulso(m, .18, .3 + .5 * (k % 4) / 3), t + s * BEAT / 4, pan=.35 if s % 2 else -.35, g=.045 * acc)
    if sec != 'intro':
        for off, d in [(0, .8), (.75 * 4 / 4 + .75, .3), (2, .8), (3.5, .4)]:
            add(bass(BS[k % 4], d * BEAT), t + off * BEAT, g=.24)
        for b in range(4):
            if br and b >= 2: continue
            if b in (0, 2) or (b == 3 and k % 2): add(kick(), t + b * BEAT + (BEAT / 2 if b == 3 else 0), g=.38)
            if b in (1, 3): add(clap(), t + b * BEAT, pan=.05, g=.08)
            for h in range(2): add(hat(), t + (b + h / 2 + .25) * BEAT, pan=.5 if h else -.5, g=.03)
    if sec == 'cierre' or (sec == 'cuerpo' and k % 4 == 3):
        mel = [c[4] + 12, c[3] + 12, c[2] + 12, c[4] + 14] if sec == 'cierre' else [c[3] + 12, c[4] + 12]
        for i, m in enumerate(mel): add(marimba(m), t + (i * (1 if sec == 'cierre' else .75) + (0 if sec == 'cierre' else 2.5)) * BEAT, pan=-.3 + .2 * i, g=.09)
    t += BAR; k += 1
fo = int(2.0 * SR); env = np.linspace(1, 0, fo) ** 1.5; L[-fo:] *= env; R[-fo:] *= env
fi = int(.12 * SR); L[:fi] *= np.linspace(0, 1, fi); R[:fi] *= np.linspace(0, 1, fi)
st = np.tanh(np.stack([L, R], 1) * 1.5); st /= np.abs(st).max() / .85
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
