"""Comprueba los originales, el manifiesto, el PDF y las láminas del catálogo."""
from pathlib import Path
import hashlib
import json
import re
from PIL import Image
from pypdf import PdfReader
from pypdf.generic import ContentStream

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    data = json.loads((ROOT / '03_Datos/catalogo.json').read_text(encoding='utf-8'))
    expected = [f'P{index:02d}' for index in range(1, 41)]
    require([p['id'] for p in data['poses']] == expected, 'Deben estar P01 a P40, una vez y en orden')
    require(data['namespace'] == 'catalogo40_ilustrado', 'Espacio de nombres incorrecto')
    files = list((ROOT / '01_PNG').glob('*.png'))
    require(len(files) == 40, 'La carpeta debe contener 40 PNG')
    hashes = set()
    checks = []
    for index, pose in enumerate(data['poses']):
        path = ROOT / pose['src']
        require(path.resolve().is_relative_to(ROOT), f'{pose["id"]}: ruta fuera del catálogo')
        require(path.name == pose['filename'], f'{pose["id"]}: nombre y ruta no coinciden')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        require(digest == pose['sha256'], f'{pose["id"]}: SHA-256 desactualizado')
        require(digest not in hashes, f'{pose["id"]}: archivo idéntico a otra pose')
        hashes.add(digest)
        require(pose['page'] == index // 10 + 1, f'{pose["id"]}: página incorrecta')
        with Image.open(path) as image:
            require(image.format == 'PNG' and image.mode == 'RGBA', f'{pose["id"]}: debe ser PNG RGBA')
            require((image.width, image.height) == (pose['width'], pose['height']), f'{pose["id"]}: dimensiones desactualizadas')
            require(min(image.size) >= 800, f'{pose["id"]}: resolución insuficiente')
            alpha = image.getchannel('A')
            require(alpha.getextrema() == (0, 255), f'{pose["id"]}: falta transparencia real')
            box = alpha.point(lambda value: 255 if value >= 32 else 0).getbbox()
            require(box is not None, f'{pose["id"]}: PNG vacío')
            require(list(box) == pose['content_bbox'], f'{pose["id"]}: encuadre desactualizado')
            margins = [box[0], box[1], image.width - box[2], image.height - box[3]]
            checks.append(dict(id=pose['id'],size=list(image.size),rgba=True,alpha_range=[0,255],sha256=digest,edge_margins_px=margins))
    pdf = PdfReader(str(ROOT / '02_Catalogo/FIXIE_F13_Catalogo_40_poses.pdf'))
    require(len(pdf.pages) == 4, 'El PDF debe tener cuatro páginas')
    page_checks = []
    for index, page in enumerate(pdf.pages):
        codes = set(re.findall(r'\bP\d{2}\b', page.extract_text()))
        wanted = set(expected[index * 10:(index + 1) * 10])
        require(codes == wanted, f'Página {index + 1}: códigos incompletos o ajenos')
        objects = page['/Resources'].get('/XObject', {})
        # Contar las imágenes dibujadas con Do, no las máscaras alfa del PDF.
        stream = ContentStream(page.get_contents(),pdf)
        images = [objects[args[0]].get_object() for args,op in stream.operations
                  if op == b'Do' and objects[args[0]].get_object().get('/Subtype') == '/Image']
        require(len(images) == 10, f'Página {index + 1}: deben colocarse diez imágenes')
        first, last = 1 + index * 10, 10 + index * 10
        sheet = ROOT / '02_Catalogo' / f'FIXIE_F13_Catalogo_P{first:02d}_P{last:02d}.png'
        with Image.open(sheet) as image:
            require(image.size == (1800, 2400), f'{sheet.name}: tamaño incorrecto')
        page_checks.append(dict(page=index+1,poses=sorted(codes),image_count=len(images),sheet=sheet.name))
    html = (ROOT / 'VER_CATALOGO.html').read_text(encoding='utf-8')
    match = re.search(r'<script id="catalog-data" type="application/json">(.*?)</script>', html, re.S)
    require(match is not None, 'Faltan los datos del visor sin conexión')
    embedded = json.loads(match.group(1).replace('<\\/', '</'))
    require(embedded == data, 'Los datos del visor no coinciden con el manifiesto')
    result = dict(status='ok',version=data['version'],namespace=data['namespace'],png_count=40,unique_png_count=len(hashes),pdf_pages=4,sheet_count=4,offline_manifest_matches=True,poses=checks,pages=page_checks)
    output = ROOT / '03_Datos/VALIDACION.json'
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('OK: 40 PNG únicos RGBA, alfa real, rutas y SHA-256; 4 páginas y 4 láminas; datos del visor completos.')


if __name__ == '__main__':
    main()
