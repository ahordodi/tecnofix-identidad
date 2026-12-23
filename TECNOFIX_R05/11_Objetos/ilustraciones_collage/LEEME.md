# Ilustraciones del usuario para los reels en collage

22 dibujos hechos por el usuario con IA, sin fondo, 2048x2048 (WebP). Salieron en los reels de drift y de Navidad.
Las otras seis (chip, cooler, disipador, ventilador, aspas, termo) están en `.claude/skills/collage-vox/assets/ilus/`.

- **Joystick por partes** (misma vista, se arman una sobre otra): `carcasa_arriba`, `placa`, `placa_realista`, `motores`, `capuchones`, `carcasa_abajo_interior`, `carcasa_abajo_exterior`, `control` (armado).
- **Por qué se mueve solo:** `modulo`, `pista_nueva`, `pista_gastada`, `patita_v2`, `hall`, `soldador`, `soldador_generico`.
- **Teclado y mouse:** `teclado`, `switch`, `switch_explotado`, `mouse_gamer`, `mouse_abierto`.
- **Consola y tele:** `ps5`, `tele`.

Para usarlas con `driftscene.py`, `navidadscene.py` o `arbolscene.py`, convertirlas a PNG con el mismo nombre en la carpeta `ilus/` del trabajo:
`for f in *.webp; do ffmpeg -v error -i "$f" "CARPETA/ilus/${f%.webp}.png"; done`
