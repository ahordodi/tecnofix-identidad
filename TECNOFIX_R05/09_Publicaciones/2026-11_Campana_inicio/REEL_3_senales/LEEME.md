# Reel: 3 señales de que tu compu necesita una revisión

- `TECNOFIX_2026-11_REEL_3_senales_1080x1920.mp4`: el reel completo (33 s) con voz, subtítulos, efectos y música de fondo. Se sube tal cual; no hace falta agregar música en Instagram.
- `TECNOFIX_2026-11_REEL_3_senales_portada.png`: portada. En Instagram: «Editar portada» → «Agregar desde la galería».
- `proyecto/`: el plan (`plan.json`) y la imagen del robot con margen, para rehacerlo o cambiarlo con la skill `becario-reels`
  (copiá `plan.json` a `src/datos/` y `imagenes/` a `public/` en un proyecto creado con `preparar.py`,
  alineá `voz.mp3` con `alinear.py --motor asr --pausa 0.33`, renderizá y mezclá la música con ffmpeg).

## Voz y música

- **Voz:** masculina, generada en ElevenLabs (voz «Vihan A – Lively Engaging Creator», modelo v4), a unas
  158 palabras por minuto. Se verificó con reconocimiento de voz que coincide con el guion. Al publicar, activá la
  etiqueta de **contenido generado con IA**. Para uso comercial, ElevenLabs exige un plan pago: con el plan gratuito
  hay que atribuir a ElevenLabs y no se permite el uso comercial (revisá tus condiciones).
  Alternativa sin servicios externos: `herramientas/voz_reel.py`.
- **Música:** pista original de 120 BPM compuesta por código (`herramientas/componer_musica_reel.py`);
  no usa samples ni temas de terceros. Se mezcló bajando sola cuando habla la voz.
- `proyecto/voz.mp3` (la voz de ElevenLabs) y `proyecto/musica.mp3` quedan para rehacer el reel.

## Texto para publicar

¿Tu compu te está pidiendo ayuda? Estas son 3 señales que no conviene ignorar.

1. Se calienta mucho y el ventilador no para.
2. Tarda cada vez más en arrancar o en abrir programas.
3. Se apaga sola o se reinicia sin aviso.

Un diagnóstico ayuda a saber qué pasa antes de cambiar piezas. Mandanos la marca, el modelo y lo que notás.

Contanos la falla por mensaje y vemos cómo seguir.

#TECNOFIX #ServicioTecnico #ReparacionDePC #Notebooks
