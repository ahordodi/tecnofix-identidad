from pathlib import Path
'Comprueba que las plantillas incluyan el robot vigente antes de empaquetar.'
from pathlib import Path
import sys, xml.etree.ElementTree as ET
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import OUT, robot, INK, PAPER
NS = '{http://www.w3.org/2000/svg}'

def validar_plantillas():
    themes = {INK: 'color', PAPER: 'oscuro', '#000000': 'negro', '#FFFFFF': 'blanco'}
    expected = {}
    for theme in themes.values():
        expected[theme] = ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">' + robot('R05', theme) + '</svg>')[0]
    count = 0
    for file in sorted((OUT / '05_Plantillas').glob('*.svg')):
        root = ET.parse(file).getroot()
        for group in root.iter(NS + 'g'):
            if group.get('id') != 'robot-R05':
                continue
            count += 1
            theme = themes.get(group[0].get('stroke'))
            if theme is None or ET.tostring(group) != ET.tostring(expected[theme]):
                raise RuntimeError('Logo incrustado desactualizado: ' + file.name + '. Regenerar la plantilla y su PNG antes de empaquetar.')
    return count
if __name__ == '__main__':
    print('Logos incrustados vigentes:', validar_plantillas())
