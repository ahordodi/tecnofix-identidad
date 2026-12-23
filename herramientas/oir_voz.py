"""Escribe lo que se ENTIENDE en un audio o video, palabra por palabra, para comparar con el guion ANTES de armar el reel.

Uso: python3 herramientas/oir_voz.py voz.mp3 [reel.mp4 ...]
Usa el mismo reconocedor local que alinear.py (Parakeet). Nada sale de esta máquina.
Caso real: en el reel de Navidad, "Ojo:" salió sonando "ocho" y el reconocedor escribió "8.".
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / ".claude/skills/becario-reels/scripts"))
import alinear  # noqa: E402

modelo = alinear.ruta_modelo()
if not modelo:
    raise SystemExit("Falta el modelo de voz: corré antes alinear.py con --motor asr.")
if len(sys.argv) < 2:
    raise SystemExit(__doc__)
for archivo in sys.argv[1:]:
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", archivo, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(crudo, np.float32)
    print(f"{archivo} ({len(x) / 16000:.1f} s)")
    print("  " + " ".join(p for p, _ in alinear.transcribir(x, modelo)))
