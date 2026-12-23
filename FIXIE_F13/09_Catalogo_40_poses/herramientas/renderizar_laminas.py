"""Exporta las cuatro páginas del catálogo a PNG; requiere Poppler (pdftoppm)."""
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    program = shutil.which('pdftoppm')
    if not program:
        raise SystemExit('Instalá Poppler y agregá pdftoppm al PATH para exportar las láminas.')
    output = ROOT / '02_Catalogo'
    pdf = output / 'FIXIE_F13_Catalogo_40_poses.pdf'
    with tempfile.TemporaryDirectory(prefix='fixie-catalogo-') as temp:
        prefix = str(Path(temp) / 'pagina')
        subprocess.run([program, '-png', '-scale-to', '2400', str(pdf), prefix], check=True)
        pages = sorted(Path(temp).glob('pagina-*.png'))
        if len(pages) != 4:
            raise ValueError(f'Se esperaban 4 páginas; se obtuvieron {len(pages)}')
        for index, file in enumerate(pages):
            first, last = 1 + index * 10, 10 + index * 10
            target = output / f'FIXIE_F13_Catalogo_P{first:02d}_P{last:02d}.png'
            shutil.copyfile(file, target)
            print(target.name)


if __name__ == '__main__':
    main()
