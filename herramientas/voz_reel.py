"""Genera la voz de un reel a partir de texto.txt (una frase por línea), sin servicios externos.

Uso (desde una carpeta con los modelos descomprimidos de github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models):
  python voz_reel.py 29 voz.wav 0.9 0.4     # Kokoro em_alex (hombre), velocidad 0.9, 0.4 s entre frases
  python voz_reel.py 53 voz.wav 0.9 0.4     # Kokoro em_santa (hombre)
  python voz_reel.py piper:ald voz.wav 0.9   # Piper es_MX ald (hombre)
Requiere: pip install sherpa-onnx soundfile numpy
"""
import sherpa_onnx, numpy as np, soundfile as sf, sys
voz, salida, speed = sys.argv[1], sys.argv[2], float(sys.argv[3])
gap = float(sys.argv[4]) if len(sys.argv) > 4 else 0.35
lines = [l.strip() for l in open('texto.txt', encoding='utf-8') if l.strip()]
if voz.startswith('piper:'):
    d = 'vits-piper-es_MX-ald-medium'
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(
        model=f'{d}/es_MX-ald-medium.onnx', tokens=f'{d}/tokens.txt', data_dir=f'{d}/espeak-ng-data'), num_threads=4))
    sid = 0
else:
    d = 'kokoro-multi-lang-v1_0'
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
        model=f'{d}/model.onnx', voices=f'{d}/voices.bin', tokens=f'{d}/tokens.txt', data_dir=f'{d}/espeak-ng-data',
        lexicon=f'{d}/lexicon-us-en.txt', lang='es'), num_threads=4))
    sid = int(voz)
tts = sherpa_onnx.OfflineTts(cfg)
parts = []
n = int(sys.argv[5]) if len(sys.argv) > 5 else len(lines)
for i, l in enumerate(lines[:n]):
    a = tts.generate(l, sid=sid, speed=speed)
    parts.append(np.array(a.samples)); sr = a.sample_rate
    parts.append(np.zeros(int(sr * (0.6 if i == 0 else gap))))
sf.write(salida, np.concatenate(parts), sr)
