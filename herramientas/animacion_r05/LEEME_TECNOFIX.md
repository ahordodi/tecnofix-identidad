# Animación del robot R05 (estilo pintado a mano)

Adaptación de [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) (MIT, John Heibel) para TECNOFIX.

- `src/r05.js`: el robot R05 con la geometría exacta del logo (`herramientas/robots_refinados.py`).
  Actúa con el cuerpo (saltos, rebotes, inclinación, cabeza, aleta), con la mirada y con globitos (!, ?, lamparita, chispas).
  Los dos ojos siguen iguales, verticales y redondeados: solo se desplazan juntos o parpadean. Sin boca, cejas ni pupilas.
- `src/scenes/consola.js`: intro de 6 s del reel de consolas (la consola se recalienta, R05 la enfría con la aleta).
- Cambios al kit: lienzo vertical 1080 × 1920, sin la fuente de Google Fonts y con más tiempo de carga en `render.mjs`.

## Renderizar

```bash
cd herramientas/animacion_r05 && npm ci
node render.mjs --sheet=1,2.5,4,5.5 --cols=4 --w=300 --soft-gl --out=out/check/sheet.jpg   # revisar
node render.mjs --clip --soft-gl --out=out/video.mp4                                        # video
```

Sin placa de video (`--soft-gl`) evitá los rellenos de acuarela (`fill`) en superficies grandes: usá `wash` y trazos `dry`.
Para otra escena, creá un archivo en `src/scenes/` y reemplazá su `<script>` en `studio.html`. Leé `ANIMATION_GUIDE.md`.
