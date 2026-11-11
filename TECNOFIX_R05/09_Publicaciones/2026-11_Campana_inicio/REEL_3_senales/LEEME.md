# Reel: 3 señales de que tu compu necesita una revisión

- `TECNOFIX_2026-11_REEL_3_senales_1080x1920.mp4`: el reel completo (35 s) con voz, subtítulos, efectos y música de fondo. Se sube tal cual; no hace falta agregar música en Instagram.
- `TECNOFIX_2026-11_REEL_3_senales_portada.png`: portada. En Instagram: «Editar portada» → «Agregar desde la galería».
- `proyecto/`: el plan (`plan.json`) y la imagen del robot con margen, para rehacerlo o cambiarlo con la skill `becario-reels`
  (copiá `plan.json` a `src/datos/` y `imagenes/` a `public/` en un proyecto creado con `preparar.py`,
  alineá `voz.mp3` con `alinear.py --motor asr --pausa 0.33`, renderizá y mezclá la música con ffmpeg).

## Voz y música

- **Voz:** masculina, generada con Kokoro (voz «em_alex», español; modelo con licencia Apache 2.0) sin servicios
  externos, a unas 150 palabras por minuto. Se verificó con reconocimiento de voz: se entienden las 83 palabras.
  Al publicar, activá la etiqueta de **contenido generado con IA** de Instagram. Para regenerarla o probar otra
  voz masculina (em_santa o es_MX ald) usá `herramientas/voz_reel.py`. Si preferís tu propia voz, grabá el texto
  de `voz_texto.txt` y se vuelve a alinear con la skill.
- **Música:** pista original de 120 BPM compuesta por código (`herramientas/componer_musica_reel.py`);
  no usa samples ni temas de terceros. Se mezcló bajando sola cuando habla la voz.
- `proyecto/voz.mp3`, `proyecto/musica.mp3` y `proyecto/voz_pronunciacion.txt` (texto con «pe cé» y
  «nóutbuks» escritos como se pronuncian) quedan para rehacer el reel.

## Texto para publicar

¿Tu compu te está pidiendo ayuda? Estas son 3 señales que no conviene ignorar.

1. Se calienta mucho y el ventilador no para.
2. Tarda cada vez más en arrancar o en abrir programas.
3. Se apaga sola o se reinicia sin aviso.

Un diagnóstico ayuda a saber qué pasa antes de cambiar piezas. Mandanos la marca, el modelo y lo que notás.

Contanos la falla por mensaje y vemos cómo seguir.

#TECNOFIX #ServicioTecnico #ReparacionDePC #Notebooks
