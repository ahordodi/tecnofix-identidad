#!/usr/bin/env bash
# Prepara una carpeta de trabajo para collage-vox: copia los scripts, fuentes de marca, Permanent Marker y mapas Natural Earth.
# Uso: bash preparar.sh ~/reel_collage
set -euo pipefail
DEST="${1:?carpeta de trabajo}"
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
REPO="$(cd "$SKILL/../../.." && pwd)"
mkdir -p "$DEST/fonts" "$DEST/geo"
(cd "$REPO" && { pwd -W 2>/dev/null || pwd; }) > "$DEST/repo.txt"   # pwd -W: ruta de Windows en Git Bash
cp "$SKILL"/scripts/*.py "$SKILL"/scripts/guion.txt "$DEST/"
mkdir -p "$DEST/diario" && cp "$SKILL"/scripts/diario/* "$DEST/diario/"
cp "$SKILL/assets/fixie_pulgar.png" "$DEST/"
mkdir -p "$DEST/ilus" && cp "$SKILL"/assets/ilus/*.png "$DEST/ilus/"
for w in 400 500 700; do cp "$REPO/TECNOFIX_R05/00_Guia_y_fuentes/SpaceGrotesk-$w.ttf" "$DEST/fonts/"; done
B=https://raw.githubusercontent.com/google/fonts/main
[ -s "$DEST/fonts/marker.ttf" ] || curl -sfL -o "$DEST/fonts/marker.ttf" "$B/apache/permanentmarker/PermanentMarker-Regular.ttf"
B=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson
for f in ne_50m_land ne_50m_admin_0_countries ne_50m_admin_0_boundary_lines_land ne_50m_admin_1_states_provinces; do
  [ -s "$DEST/geo/$f.geojson" ] || curl -sfL -o "$DEST/geo/$f.geojson" "$B/$f.geojson"
done
PY=python3; python3 -c "" 2>/dev/null || PY=python   # en Windows, python3 suele ser el acceso directo de la Store
"$PY" -c "import numpy, cv2, PIL" 2>/dev/null || "$PY" -m pip install --break-system-packages -q numpy opencv-python-headless Pillow
command -v ffmpeg >/dev/null || echo "Falta ffmpeg"
echo "Listo: $DEST"
