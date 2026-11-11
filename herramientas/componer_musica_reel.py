"""Pista de fondo original para reels de TECNOFIX: 120 BPM, Am–F–C–G, sintetizada con numpy."""
import numpy as np, wave, sys
SR = 44100; BPM = 120; BEAT = 60 / BPM
dur = float(sys.argv[2]) if len(sys.argv) > 2 else 30
n = int(SR * dur); L = np.zeros(n); R = np.zeros(n)
rng = np.random.default_rng(7)
def f(m): return 440 * 2 ** ((m - 69) / 12)
def env(N, a, r):
    e = np.ones(N); a = min(int(a * SR), N); r = min(int(r * SR), N)
    e[:a] = np.linspace(0, 1, a); e[N - r:] *= np.linspace(1, 0, r); return e
def add(sig, t, pan=0.0):
    i = int(t * SR); j = min(n, i + len(sig))
    if i >= n: return
    L[i:j] += sig[:j - i] * (1 - pan) / 2 * 2 ** 0.5 / 2 * 2
    R[i:j] += sig[:j - i] * (1 + pan) / 2 * 2 ** 0.5 / 2 * 2
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]   # Am F C G
bass = [45, 41, 36, 43]
bar = 4 * BEAT; t = 0.0; k = 0
while t < dur:
    c = chords[k % 4]
    N = int(bar * SR); tt = np.arange(N) / SR
    pad = sum(np.sin(2 * np.pi * f(m) * tt + 0.3 * np.sin(2 * np.pi * 0.5 * tt)) + 0.3 * np.sin(4 * np.pi * f(m) * tt) for m in c)
    add(0.05 * pad * env(N, 0.4, 0.5), t)
    for b in range(4):  # bajo
        Nb = int(BEAT * 0.9 * SR); tb = np.arange(Nb) / SR
        add(0.16 * np.sin(2 * np.pi * f(bass[k % 4]) * tb) * env(Nb, 0.01, 0.2), t + b * BEAT)
    arp = c + [c[0] + 12, c[1] + 12, c[2] + 12, c[1] + 12, c[0] + 12]
    for s in range(8):  # arpegio en corcheas
        Na = int(BEAT / 2 * SR); ta = np.arange(Na) / SR
        m = arp[s % len(arp)] + 12
        tone = np.sin(2 * np.pi * f(m) * ta) * np.exp(-ta * 9)
        add(0.07 * tone, t + s * BEAT / 2, pan=0.4 if s % 2 else -0.4)
    for b in range(4):  # bombo, caja suave y hats
        Nk = int(0.25 * SR); tk = np.arange(Nk) / SR
        kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-tk * 30)) * tk) * np.exp(-tk * 14)
        add(0.35 * kick, t + b * BEAT)
        if b in (1, 3):
            Ns = int(0.18 * SR); ts = np.arange(Ns) / SR
            add(0.06 * rng.standard_normal(Ns) * np.exp(-ts * 22), t + b * BEAT)
        for h in (0.5,):
            Nh = int(0.05 * SR); th = np.arange(Nh) / SR
            hat = np.diff(np.r_[0, rng.standard_normal(Nh)]) * np.exp(-th * 80)
            add(0.03 * hat, t + (b + h) * BEAT, pan=0.3)
    t += bar; k += 1
fade = int(1.5 * SR); L[-fade:] *= np.linspace(1, 0, fade); R[-fade:] *= np.linspace(1, 0, fade)
fi = int(0.3 * SR); L[:fi] *= np.linspace(0, 1, fi); R[:fi] *= np.linspace(0, 1, fi)
st = np.stack([L, R], 1); st /= np.abs(st).max() / 0.8
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
