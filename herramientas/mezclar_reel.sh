#!/usr/bin/env bash
# Mezcla la música bajo la voz de un reel y deja el audio listo para Instagram.
# Uso: herramientas/mezclar_reel.sh reel.mp4 musica.wav salida.mp4 [volumen_musica=0.32]
# - La música baja sola cuando habla la voz (sidechain) y todo queda a −14 LUFS.
# - La voz (mono) se pasa a estéreo antes de mezclar: si no, amix deja todo el reel en mono y la música pierde el ancho.
# - El audio sale SIEMPRE a 48 kHz: loudnorm trabaja a 192 kHz y, si no se fija, el AAC queda a 96 kHz
#   e Instagram publica el reel sin sonido (pasó con el reel de consolas del 23/11/2026).
set -euo pipefail
v="${4:-0.32}"
ffmpeg -y -loglevel error -i "$1" -i "$2" -filter_complex \
  "[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc];[1:a]volume=$v[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[md];[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000:resampler=soxr[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$3"
sr=$(ffprobe -v error -select_streams a -show_entries stream=sample_rate -of csv=p=0 "$3")
[ "$sr" = "48000" ] || { echo "ERROR: el audio salió a $sr Hz" >&2; exit 1; }
echo "$3 · audio 48 kHz"
