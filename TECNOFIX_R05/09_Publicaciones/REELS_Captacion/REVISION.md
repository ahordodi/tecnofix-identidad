# Control de entrega

Se mantuvo el diseño de Fixie F13 y se usaron las locuciones y música de los casos de PS3 y Epson del repositorio. Se trabajó con copias. Los clips cortos tienen el mismo audio en las dos variantes de PS3. La diferencia es el titular en los primeros 3,10 s.

| Control | Play A | Play B | Epson |
| --- | --- | --- | --- |
| Duración | 27 s | 27 s | 21 s |
| Fotogramas | 810 | 810 | 630 |
| Nivel integrado | −15,8 LUFS | −15,8 LUFS | −15,2 LUFS |
| Pico verdadero | −1,8 dBFS | −1,8 dBFS | −1,7 dBFS |
| Permanencia final estimada | 1,27 s | 1,27 s | 1,03 s |
| Tramos sin movimiento de más de 0,6 s según ritmo.py | 0 | 0 | 0 |

Revisión de hojas de fotogramas, recortes de perfil y canales alfa de los seis MOV. Las pistas están en 1080 × 1920 a 30 fps. La entrega MP4 usa H.264 y AAC a 48 kHz. Se verificó que el ZIP editable permite volver a generar las tres portadas.

Estos controles técnicos permiten detectar cuadros vacíos, cortes y pausas. La retención y las consultas reales se miden después de publicar.

Para volver a revisar un MP4 desde la raíz del proyecto de Reels, con Python, NumPy y FFmpeg instalados, cambiá la ruta del archivo y los segundos esperados.

```sh
python .claude/skills/becario-reels/scripts/ritmo.py ps3A.mp4
python .claude/skills/motionmaxxing/scripts/look.py ps3A.mp4 --out control/ps3A --expect 27 --expect-audio
```
