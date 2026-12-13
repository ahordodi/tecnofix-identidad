# Reel · El cerebro de la Play 3

Primer reel con la skill **collage-vox** (`.claude/skills/collage-vox`), en **modo mapa**: edición estilo Vox
(papel, recortes con trama, marcador, letras recortadas) sobre un mapa grabado que viaja Tokio → Austin → Japón → Villa Ángela.
Versión 2: el gancho aclara que la Play 3 es japonesa (Sony, Tokio) y el cierre nombra Play 3, 4, 5 y otras consolas.
Fixie entra animado en el cierre (salta y levanta el pulgar: clips P25 y P27 del esqueleto maestro).

- **Video:** `TECNOFIX_REEL_cerebro_ps3.mp4`: 46 s, 1080×1920, 30 fps, −14 LUFS, audio a 48 kHz.
- **Portada:** `TECNOFIX_REEL_cerebro_ps3_portada.png` (cuadro del gancho: «La Play 3 es japonesa.», Japón pintado, la consola y «¡TEXAS!»).
- **Voz:** Vihan (ElevenLabs, eleven_v4), texto en `proyecto/voz_texto.txt` (con «Play tres» e «I B M» escritos para la voz).
  Alineada con `alinear.py` de becario-reels (`--motor asr --cola 1.5`): `proyecto/tiempos.json`.
- **Música:** *Electro Hip Hop Beat*, de Seth_Makes_Sounds (Freesound 719540, CC0), en `13_Sonidos/musica/hiphop/`,
  desde el segundo 17 (la parte estable), con fade in 0,3 s y fade out 2,7 s. Distinta del lofi del reel de la pasta.
- **Efectos:** `13_Sonidos/efectos/papel`, `marcador`, `teclado`, `whoosh` (CC0).
- **Mapa:** Natural Earth 1:50m (dominio público). Fixie solo en el cierre, como recorte a color.

## Datos y fuentes

| Dato | Fuente |
|---|---|
| Centro de diseño STI en Austin, abierto en marzo de 2001 | HPCwire 16/03/2001; Wikipedia «Cell (processor)» |
| Unos US$ 400 millones en 5 años | HPCwire 2001; Computerworld |
| Cell: 1 PPE + 8 SPE; en PS3, 1 SPE desactivado (rendimiento de fabricación) y 1 reservado al sistema → 6 para juegos | Wikipedia «Cell»; copetti.org (arquitectura PS3) |
| PS3 desarrollada por Sony Computer Entertainment (Tokio) | Wikipedia «PlayStation 3» |
| Lanzamiento en Japón: 11/11/2006 | Wikipedia «PlayStation 3»; historia oficial de PlayStation |
| Más de 87,4 millones de unidades (al 31/03/2017, unidades enviadas) | Sony / Wikipedia «PlayStation 3» |
| Tokio–Austin 10.540 km (círculo máximo, calculado) | cálculo propio |

## Texto para la publicación

La Play 3 es japonesa… pero su cerebro se diseñó en Texas 🤯

En 2001, Sony, Toshiba e IBM armaron un equipo en Austin, Texas, para crear un solo chip: el Cell. Invirtieron unos 400 millones de dólares.

Tenía 8 núcleos especiales… pero en la PS3 uno venía apagado de fábrica y otro lo usaba el sistema. Para los juegos quedaban 6.

Casi 20 años después, todavía llegan a nuestro taller 🛠️
Play 3, Play 4, Play 5 y otras consolas: si la tuya anda mal, escribinos 📲

📍 Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #Chaco #PS3 #PlayStation3 #PlayStation #Retro #ServicioTecnico #ReparacionDeConsolas #Gaming

Al publicar, activar la etiqueta de contenido generado con IA (voz de ElevenLabs).

## Cómo regenerarlo

1. `bash .claude/skills/collage-vox/scripts/preparar.sh ~/reel_ps3 && cd ~/reel_ps3`
   (los scripts de la skill son exactamente los de este reel).
2. Pasá `proyecto/voz.mp3` por `alinear.py` (o usá `proyecto/tiempos.json` y la voz recortada que genera),
   copiá `voz.wav` y `tiempos.json` a la carpeta y corré `python3 timing.py tiempos.json`.
3. Para Fixie animado: `node fixie.cjs png P25 fixie` y `node fixie.cjs png P27 fixie` (en `FIXIE_F13/12_Esqueleto_maestro`), con la carpeta `fixie/` junto a los scripts (o `FIXIE_DIR=`). Sin ella usa el recorte fijo.
4. `python3 render.py` → `out/mapa.mp4` (≈2 min con 4 procesos).
5. Música: `ffmpeg -ss 17 -t 46.03 -i 13_Sonidos/musica/hiphop/electro_hip_hop_beat_fs719540.mp3 -af "afade=t=in:d=0.3,afade=t=out:st=43.3:d=2.7" -ar 48000 musica.wav`
   y `herramientas/mezclar_reel.sh out/mapa.mp4 musica.wav final.mp4 0.24`.
6. Reencodear el video a crf 22 (el grano del papel infla el peso).
