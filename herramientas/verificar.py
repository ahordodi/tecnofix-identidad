from pathlib import Path
import re, xml.etree.ElementTree as ET
from PIL import Image
from validar_plantillas import validar_plantillas
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'TECNOFIX_R05'
NS = '{http://www.w3.org/2000/svg}'
for p in ASSETS.rglob('*.svg'):
    root = ET.parse(p).getroot()
    assert not list(root.iter(NS + 'image')), f'Raster incrustado: {p}'
    assert 'viewBox' in root.attrib, f'Falta viewBox: {p}'
for th in ['blanco', 'negro']:
    im = Image.open(ASSETS / '01_Logos' / f'TECNOFIX_R05_simbolo_reducido_{th}.png').convert('RGBA')
    for x, y in [(64, 11), (39, 44.7), (61, 44.7)]:
        assert im.getpixel((int(im.width * x / 100), int(im.height * y / 100)))[3] == 0, f'Calado incorrecto: {th}'
for p in [ROOT / 'README.md', ASSETS / 'TECNOFIX_Manual_de_marca_y_contenidos.md']:
    for link in re.findall('\\[[^\\]]+\\]\\(([^)]+)\\)', p.read_text(encoding='utf-8')):
        if not link.startswith(('https://', 'http://', '#')):
            assert (p.parent / link).exists(), f'Enlace local inválido: {link}'
print(f'Proyecto verificado. {validar_plantillas()} logos incrustados vigentes; antenas y ojos calados.')
