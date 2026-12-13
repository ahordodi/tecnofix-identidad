# Reel explicativo · La pasta térmica

Primer video de la serie **TECNOFIX EXPLICA**, hecho con **HyperFrames 0.10.40** (HTML + GSAP renderizado a video, Apache-2.0).

- **Video:** `TECNOFIX_REEL_pasta_termica.mp4`: 52,6 s, 1080×1920, 30 fps, −14 LUFS, audio a 48 kHz.
- **Portada:** `TECNOFIX_REEL_pasta_termica_portada.png` (antes y después; la fuente está en `proyecto/portada.html`).
- **Voz:** Vihan (ElevenLabs), texto en `proyecto/voz_texto.txt`.
- **Música:** *Chill Background Music*, de Seth_Makes_Sounds (Freesound 670039, CC0), en `13_Sonidos/musica/lofi/`. Es distinta de la pista B del reel de presentación.
- **Efectos:** de `13_Sonidos/efectos/` (whoosh, pop, ding, ventilador, apagado, crack).
- **Fotos reales:** en `REEL_limpieza_ps3/fotos/`, mostradas enteras: `antes25.jpg` (pasta reseca) y `pasta_nueva.jpg` (pasta nueva, que aparece después de "poner pasta nueva").
- **Pausa:** 1,8 s de silencio en la voz después de la frase 7, para que la foto de la pasta nueva quede en pantalla (`proyecto/pausas.json`, con `herramientas/insertar_pausas.py`).
- **Estilo:** diagrama técnico que crece (placa → procesador → disipador → lupa), con termómetro fijo a la izquierda. Fixie aparece solo en el cierre (Señala → Pulgar arriba).

## Texto para la publicación

¿Tu compu o tu consola se calienta y se apaga sola? 🔥
Muchas veces la culpa es de algo muy chiquito: la pasta térmica.

Con los años se seca, se cuartea y deja de pasar el calor del chip al disipador. Resultado: ventilador a fondo, equipo lento… o apagado para protegerse.

Así estaba la de esta Play 3: reseca. Se apagaba a los 20 minutos de juego.
La solución: limpiar bien y poner pasta nueva. ✅ (antes y después en el video)

¿Tu equipo calienta de más? Escribinos y lo revisamos 📲

📍 Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #Chaco #PastaTermica #ServicioTecnico #ReparacionDePC #PlayStation #PS3 #Notebook #Mantenimiento #TecnofixExplica

## Cómo regenerarlo

1. Hacé un proyecto con `npx hyperframes@0.10.40 init`. Copiá `proyecto/` encima.
2. Agregá a `assets/` lo que no está en el repo por tamaño:
   - `fonts/SpaceGrotesk-{400,500,700}.ttf`, de `00_Guia_y_fuentes/`.
   - `pasta_reseca.jpg` y `pasta_nueva.jpg`: copias de `antes25.jpg` y de `pasta_nueva.jpg`.
   - `voz.wav`: pasá `proyecto/voz.mp3` por `alinear.py` (becario-reels, `--motor asr --cola 1.5`). Eso da `voz.wav` y `tiempos.json`. Después aplicá `pausas.json` con `insertar_pausas.py`.
3. Generá el HTML con `python3 herramientas/construir_pasta.py proyecto/tiempos.json proyecto/index.html`.
4. Revisá y renderizá:
   - `hyperframes check`
   - `hyperframes render -o pasta.mp4` (con telemetría apagada: `HYPERFRAMES_NO_TELEMETRY=1`).
5. Mezclá la música con `herramientas/mezclar_reel.sh pasta.mp4 musica.wav salida.mp4 0.32`. La música se corta a 52,54 s, con fade in de 0,3 s y fade out de 2,7 s.

## Versión estilo Vox (la que se publica)

- **Video:** `TECNOFIX_REEL_pasta_termica_vox.mp4`: 54,1 s, 1080×1920, 30 fps, −14,7 LUFS, audio a 48 kHz.
- **Portada:** `TECNOFIX_REEL_pasta_termica_vox_portada.png` (cuadro 206: el gancho con "PASTA TÉRMICA").
- **Hecho con:** el skill `collage-vox` en modo tablero (`scripts/pastascene.py`, `ESCENA=pastascene python3 render.py`).
- **Voz:** la misma del original (Vihan, con la pausa de 1,8 s), sin generar de nuevo.
- **Música:** *Cute Happy Background Music*, de Seth_Makes_Sounds (Freesound 666720, CC0), desde el segundo 12, 54 s, fade in 0,3 s y fade out desde 51,3 s; mezcla con `mezclar_reel.sh ... 0.3`.
- **Ilustraciones:** dibujos del usuario (chip, disipador, ventilador en dos partes: marco y aspas, termómetro) en `.claude/skills/collage-vox/assets/ilus/`, preparados con `scripts/ilustraciones.py`: el disipador entra sobre el chip en la misma placa, las aspas giran y la columna del termómetro sube.
- **Fotos reales:** `antes25.jpg` y `pasta_nueva.jpg`, enteras y a color.
- **Texto para la publicación:** el mismo de arriba.
