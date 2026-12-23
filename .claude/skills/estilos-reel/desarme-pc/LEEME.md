# Desarme 3D de una PC

Escena propia en three.js: la torre se abre, se ve la pelusa, se desarma pieza por pieza, se limpia, se cambia la pasta y se cierra.
La usó el reel de limpieza de dos PC (diciembre de 2026).

- `desarme.js`: modelo, animación, cámara y carteles. Los tiempos salen de las palabras de la voz (`datos.js`, generado desde `timing.json`: `window.T={w:[[palabra, cuadro, frase]], dur}`).
- `index.html`: página. Necesita al lado `three.min.js` (está en `../motor/kit/vendor/`), las tipografías `SpaceGrotesk-500.ttf` y `-700.ttf`, `datos.js`, `fotos/` (3:4) y `fx/` (cuadros de Fixie aprobado).
- `node hoja.mjs 0,60,300 carpeta`: cuadros sueltos para revisar.
- `node hoja.mjs portada x`: la portada, en `portada.png`.
- `node render.mjs desde hasta salida.mp4`: un tramo. Con cuatro tramos a la vez, unos 5 minutos en total sin placa de video.
- `render.mjs` y `hoja.mjs` importan `../motor/`: si copiás la carpeta para trabajar, copiá también `motor/` al lado.
- `python3 sonido.py`: voz y efectos (espera la carpeta del collage en `../vox`).
