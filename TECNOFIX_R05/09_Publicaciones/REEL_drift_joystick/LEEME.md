# Reel: drift del joystick (estilo Vox)

Explica por qué el personaje camina solo aunque no toques la palanca: los potenciómetros del joystick, la pista de carbón que se gasta, el polvo, y las soluciones (limpiar, cambiar el módulo soldado, módulos de efecto Hall). Cierra con el cambio de switches de teclados y mouse.

- **Video:** `TECNOFIX_REEL_drift_vox.mp4`: 57,8 s, 1080×1920, 30 fps, audio estéreo a 48 kHz, −14,2 LUFS, pico −1,7 dBTP.
- **Portada:** `TECNOFIX_REEL_drift_vox_portada.png` (cuadro 96: la tele con Fixie caminando, "¿CAMINA SOLO?" y el joystick). Entra entera en el recorte 4:5 de la grilla.
- **Guion:** `guion.txt` (con las etiquetas de ElevenLabs).
- **Publicación:** como reel de prueba (Trial Reel de Instagram: primero lo ven solo los que no siguen la cuenta), domingo 13/12/2026 a las 19:48.

## Cómo se hizo

- **Motor:** skill `collage-vox` en modo tablero, sobre fondo tinta. La escena es `scripts/driftscene.py` (`ESCENA=driftscene python3 render.py`). Transiciones con barrido (whip) y golpe (punch), empuje de cámara por bloque.
- **Voz:** Vihan (ElevenLabs, eleven_v4), 1034 caracteres, alineada con `becario-reels` (`alinear.py --motor asr --cola 1.5`): 170 de 171 palabras reconocidas, 56,33 s.
- **Música:** *Arcade Aroma*, de Touda (Freesound 614130, CC0), 0–57,77 s, fade in 0,3 s y fade out desde 55,0 s; mezcla con `herramientas/mezclar_reel.sh ... 0.32`.
- **Efectos:** whoosh y papel de siempre, más glitch de tele, click de mouse, pop y estática (todos de `13_Sonidos`).
- **Ilustraciones:** generadas en Gemini por el usuario: tele, control, carcasas, capuchones, motores, placa realista, módulo, pistas nueva y gastada, patita, soldador, módulo Hall, teclado, switch (entero y explotado), mouse gamer (entero y abierto). Se recortaron en 2048×2048 con fondo transparente. **No están en el repo** (pesan 82 MB); las anclas de `driftscene.py` están en coordenadas de esas imágenes de 2048.
- **Fixie:** caminata `P21` de `fixie.cjs` (72 cuadros) dentro de la pantalla de la tele, y el pulgar arriba del cierre.

## Revisión de audio (earshot)

`earshot critique`: **launch-grade**, 0 problemas críticos o importantes.

- La voz se escucha en el 92 % del reel; la música queda unos 14,6 dB debajo de la voz, antes del sidechain.
- El 91 % de los cortes tiene su efecto.
- p_real 0,96.
- Quedan dos avisos menores:
  - **Ancho estéreo:** poco ancho (−34,5 dB), porque manda la voz al centro.
  - **Graves:** pocos graves profundos, porque la música casi no tiene.
- Para este reel se corrigió `mezclar_reel.sh`: antes dejaba todo en mono.

## Texto para la publicación

¿Tu personaje camina solo aunque no toques nada? 🎮👻
No es un fantasma: se llama drift.

Adentro de cada palanca hay dos sensores (potenciómetros): una pista de carbón y una patita de metal que se desliza encima. Con el uso la pista se gasta y se mete polvo… y la consola cree que estás moviendo el joystick.

Limpiarlo a veces ayuda, pero dura poco. Lo que lo soluciona es cambiar el módulo de la palanca, que va soldado a la placa. Y si querés ir un paso más allá, te ponemos módulos de efecto Hall: miden con imanes, sin rozar. 🧲

También cambiamos switches de teclados y mouse 🖱️⌨️

¿Tu joystick se mueve solo? Escribinos y lo revisamos 📲

📍 Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #Chaco #Drift #Joystick #PlayStation #ServicioTecnico #EfectoHall #Gaming #TecnofixExplica
