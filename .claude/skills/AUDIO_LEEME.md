# Skills de sonido

- `becario-reels/`: reels animados (escenas, subtítulos, voz, efectos propios).
- `real-sfx/`: diseño de sonido con grabaciones reales. Trae 936 sonidos de interfaz CC0 (uisfx).
  Para sumar una biblioteca propia: `python scripts/setup.py add-library NOMBRE CARPETA --tier main --index`.
- `earshot/` y `real-sound/`: skills del proyecto [earshot](https://github.com/Leonxlnx/earshot) (MIT).
  Necesitan el paquete instalado en la sesión:

```bash
git clone --depth 1 https://github.com/Leonxlnx/earshot ~/.tools/earshot
pip install numpy scipy soundfile soxr librosa pyloudnorm scikit-learn pillow matplotlib
pip install --no-deps -e ~/.tools/earshot
earshot sfx list        # banco de 252 efectos hechos con código (no necesita modelos)
```

  Para «escuchar» (describe, match, critique) hacen falta además torch, transformers y ~1,1 GB de modelos:

```bash
pip install --no-cache-dir "torch>=2.6" "transformers>=4.40"   # ~3 GB desde PyPI
HF_HUB_DISABLE_XET=1 earshot doctor --fetch                     # modelos CLAP y AST
```

  La red del entorno tiene que permitir `huggingface.co` y `us.aws.cdn.hf.co` (ya agregados al entorno «Predeterminado»).
  Prueba: `earshot critique VIDEO.mp4` compara el sonido con 7 videos profesionales de lanzamiento.

## Fuentes de sonidos

Openverse (api.openverse.org) busca sonidos con licencia abierta, pero casi todos están en Freesound,
que no permite descargas automáticas desde servidores en la nube. Descargá los sonidos a mano
(filtrá por licencia CC0) y subilos a `TECNOFIX_R05/13_Sonidos/`; desde ahí se cargan como biblioteca de `real-sfx`.
Desde acá sí se puede buscar en la API de Freesound y bajar las vistas previas en alta calidad (mp3): ya hay 27 temas y 55 efectos CC0 en `TECNOFIX_R05/13_Sonidos/` (ver su LEEME).

## motionmaxxing

`motionmaxxing/`: skill de dirección y animación de piezas tipo lanzamiento o promo (Apache-2.0,
[Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing)). Renderiza HTML + GSAP con Chrome y ffmpeg
y revisa su propio resultado con `scripts/look.py` y `scripts/lint.mjs`. En la nube, usar `CHROME_PATH=/opt/pw-browsers/chromium`.
Se copió sin la carpeta `docs/` (videos de ejemplo). Voz y música propias requieren `ELEVENLABS_API_KEY`; sin clave, hace piezas sin voz.
