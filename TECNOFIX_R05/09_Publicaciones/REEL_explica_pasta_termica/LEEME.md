# Reel explicativo · La pasta térmica

Primer video de la serie **TECNOFIX EXPLICA**, hecho con **HyperFrames 0.10.40** (HTML + GSAP renderizado a video, Apache-2.0).

- **Video:** `TECNOFIX_REEL_pasta_termica.mp4`: 50,8 s, 1080×1920, 30 fps, −14 LUFS, audio a 48 kHz.
- **Portada:** `TECNOFIX_REEL_pasta_termica_portada.png` (fuente en `proyecto/portada.html`).
- **Voz:** Vihan (ElevenLabs), texto en `proyecto/voz_texto.txt`.
- **Música:** *Chill Background Music*, de Seth_Makes_Sounds (Freesound 670039, CC0), en `13_Sonidos/musica/lofi/`. Es distinta de la pista B del reel de presentación.
- **Efectos:** de `13_Sonidos/efectos/` (whoosh, pop, ding, ventilador, apagado, crack).
- **Foto real:** `REEL_limpieza_ps3/fotos/antes25.jpg` (pasta reseca de la Play 3), mostrada entera.
- **Estilo:** diagrama técnico que crece (placa → procesador → disipador → lupa), con termómetro fijo a la izquierda. Fixie aparece solo en el cierre (Señala → Pulgar arriba).

## Texto para la publicación

¿Tu compu o tu consola se calienta y se apaga sola? 🔥
Muchas veces la culpa es de algo muy chiquito: la pasta térmica.

Con los años se seca, se cuartea y deja de pasar el calor del chip al disipador. Resultado: ventilador a fondo, equipo lento… o apagado para protegerse.

Así estaba la de esta Play 3: reseca. Se apagaba a los 20 minutos de juego.
La solución: limpiar bien y poner pasta nueva. ✅

¿Tu equipo calienta de más? Escribinos y lo revisamos 📲

📍 Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #Chaco #PastaTermica #ServicioTecnico #ReparacionDePC #PlayStation #PS3 #Notebook #Mantenimiento #TecnofixExplica

## Cómo regenerarlo

1. Hacé un proyecto con `npx hyperframes@0.10.40 init`. Copiá `proyecto/` encima.
2. Agregá a `assets/` lo que no está en el repo por tamaño:
   - `fonts/SpaceGrotesk-{400,500,700}.ttf`, de `00_Guia_y_fuentes/`.
   - `pasta_reseca.jpg`: copia de `antes25.jpg`.
   - `voz.wav`: pasá `proyecto/voz.mp3` por `alinear.py` (becario-reels, `--motor asr --cola 1.5`). Eso da `voz.wav` y `tiempos.json`.
3. Generá el HTML con `python3 herramientas/construir_pasta.py proyecto/tiempos.json proyecto/index.html`.
4. Revisá y renderizá:
   - `hyperframes check`
   - `hyperframes render -o pasta.mp4` (con telemetría apagada: `HYPERFRAMES_NO_TELEMETRY=1`).
5. Mezclá la música con `herramientas/mezclar_reel.sh pasta.mp4 musica.wav salida.mp4 0.32`. La música se corta a 50,74 s, con fade in de 0,3 s y fade out de 2,7 s.
