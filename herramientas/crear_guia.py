from pathlib import Path
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from core import MODELS, INK, ORANGE, PAPER, GRAY
OUT = Path(__file__).resolve().parents[1] / 'TECNOFIX_R05'
from pathlib import Path
import json, math, textwrap, subprocess
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.utils import ImageReader
from PIL import Image
W, H = (842, 595)
COMMON = OUT / '00_Guia_y_fuentes'
COMMON.mkdir(exist_ok=True)
for weight in [400, 500, 700]:
    pdfmetrics.registerFont(TTFont('S' + str(weight), str(COMMON / f'SpaceGrotesk-{weight}.ttf')))
PALETTE = json.loads((COMMON / 'Paleta.json').read_text(encoding='utf-8'))

class Guide:

    def __init__(self, path, codes):
        self.path = Path(path)
        self.codes = codes
        self.page = 0
        self.c = canvas.Canvas(str(path), pagesize=(W, H), pageCompression=1)
        self.c.setTitle('TECNOFIX · R05 · Guía de identidad definitiva')
        self.c.setAuthor('TECNOFIX')
        self.c.setSubject('Identidad visual, usos y archivos de producción')

    def rect(self, x, y, w, h, color, rad=0, stroke=None):
        c = self.c
        c.setFillColor(HexColor(color))
        c.setStrokeColor(HexColor(stroke or color))
        c.setLineWidth(0.7)
        if rad:
            c.roundRect(x, H - y - h, w, h, rad, fill=1, stroke=bool(stroke))
        else:
            c.rect(x, H - y - h, w, h, fill=1, stroke=bool(stroke))

    def txt(self, s, x, y, size=12, weight=400, color=INK):
        self.c.setFillColor(HexColor(color))
        self.c.setFont('S' + str(weight), size)
        self.c.drawString(x, H - y - size * 0.8, s)

    def para(self, s, x, y, width=330, size=12, color=GRAY, weight=400, leading=None):
        leading = leading or size * 1.44
        for paragraph in s.split('\n'):
            words = paragraph.split()
            line = ''
            for word in words:
                candidate = (line + ' ' + word).strip()
                if pdfmetrics.stringWidth(candidate, 'S' + str(weight), size) > width and line:
                    self.txt(line, x, y, size, weight, color)
                    y += leading
                    line = word
                else:
                    line = candidate
            if line:
                self.txt(line, x, y, size, weight, color)
                y += leading
        return y

    def img(self, path, x, y, w, h):
        im = Image.open(path)
        iw, ih = im.size
        k = min(w / iw, h / ih)
        ww, hh = (iw * k, ih * k)
        self.c.drawImage(ImageReader(im), x + (w - ww) / 2, H - y - (h + hh) / 2, width=ww, height=hh, mask='auto')

    def asset(self, code, kind, theme='color', folder='01_Logos'):
        return OUT / folder / f'TECNOFIX_{code}_{kind}_{theme}.png'

    def new(self, title, kicker='SISTEMA DE IDENTIDAD', dark=False):
        if self.page:
            self.c.showPage()
        self.page += 1
        bg = INK if dark else PAPER
        fg = PAPER if dark else INK
        self.rect(0, 0, W, H, bg)
        self.txt('TECNOFIX  /  ' + ' + '.join(self.codes), 42, 24, 10, 700, fg)
        self.txt(kicker, 590, 24, 9, 500, ORANGE if dark else GRAY)
        self.txt(title, 42, 62, min(32, 758 / pdfmetrics.stringWidth(title, 'S700', 1)), 700, fg)
        self.rect(42, 111, 62, 4, ORANGE, 2)
        self.txt('SERVICIO TÉCNICO  ·  GUÍA GRÁFICA', 42, 563, 8, 500, fg)
        self.txt(f'{self.page:02d}', 775, 560, 11, 700, fg)

    def cover(self):
        self.new('Una marca que se reconoce.', 'R05 + C01' if len(self.codes) == 2 else self.codes[0], True)
        self.txt('TECNOFIX', 42, 141, 64, 700, PAPER)
        self.txt('Servicio técnico', 46, 212, 24, 500, PAPER)
        self.para('Un robot con carácter, una identidad clara y recursos listos para usar en el trabajo de todos los días.', 46, 265, 338, 15, PAPER)
        self.txt('GUÍA DE USO + ARCHIVOS EDITABLES', 46, 453, 10, 700, ORANGE)
        self.para('Logos · Perfiles · Eventos · Fotos\nPapelería · Redes · Producción', 46, 480, 360, 12, PAPER)
        for j, code in enumerate(self.codes):
            y = 145 + j * 195 if len(self.codes) == 2 else 170
            size = 180 if len(self.codes) == 2 else 280
            self.img(self.asset(code, 'simbolo', 'oscuro'), 470, y, 300, size)
            self.txt(code, 743, y + size - 18, 11, 700, ORANGE)

    def idea(self):
        self.new('Dos formas de decir TECNOFIX.' if len(self.codes) == 2 else 'Un robot con identidad propia.', 'CRITERIO DE MARCA')
        for j, code in enumerate(self.codes):
            x = 42 + j * 392 if len(self.codes) == 2 else 42
            cw = 366 if len(self.codes) == 2 else 750
            self.rect(x, 143, cw, 292, '#FFFFFF', 14)
            self.img(self.asset(code, 'simbolo'), x + 12, 150, 170, 225)
            tx = x + 192
            self.txt(code, tx, 167, 24, 700)
            self.txt(MODELS[code], tx, 203, 14, 500)
            desc = 'Un personaje industrial con visor con dos sensores, paneles curvos y busto de taller. Más presencia como mascota de marca.' if code == 'R05' else 'Una cabeza compacta, reconocible por su silueta, sus sensores y la aleta naranja. Fuerte en perfiles y etiquetas.'
            self.para(desc, tx, 240, cw - 210, 11)
        self.para('El nombre se escribe TECNOFIX. El descriptor es “Servicio técnico”, con tilde. Las aplicaciones usan el robot como identificador; los servicios se explican en el contenido de cada pieza.', 42, 468, 740, 13, INK)

    def palette(self):
        self.new('Tinta, marfil y una señal naranja.', 'COLOR')
        names = ['Tinta', 'Naranja', 'Marfil', 'Gris', 'Blanco']
        x = 42
        for name in names:
            co = PALETTE[name]
            self.rect(x, 145, 142, 106, co['hex'], 10, stroke='#DBDFDC' if name in ['Marfil', 'Blanco'] else None)
            self.txt(name, x, 268, 17, 700)
            self.txt(co['hex'], x, 297, 13, 500)
            self.txt('RGB ' + ' / '.join(map(str, co['rgb'])), x, 325, 9, 400, GRAY)
            self.txt('CMYK orientativo', x, 349, 9, 500, GRAY)
            self.txt(' / '.join(map(str, co['cmyk_orientativo'])), x, 369, 10, 400, GRAY)
            x += 154
        self.rect(42, 417, 488, 18, PAPER, 0, INK)
        self.rect(359, 417, 122, 18, INK)
        self.rect(481, 417, 49, 18, ORANGE)
        self.txt('Orientación para piezas: 65% claro / 25% tinta / 10% acento.', 42, 449, 11, 500)
        self.para('El naranja destaca información y la aleta del robot. Para textos pequeños usá tinta sobre blanco o marfil. Los CMYK son una conversión orientativa: ajustalos al papel y al perfil de la imprenta.', 42, 480, 742, 12)

    def typography(self):
        self.new('Tipografía firme, lectura sencilla.', 'TIPOGRAFÍA')
        self.txt('Space Grotesk', 42, 146, 45, 700)
        self.txt('TECNOFIX', 42, 220, 56, 700)
        self.txt('Servicio técnico', 46, 288, 27, 500)
        self.para('Reparación y mantenimiento de PC, notebooks, impresoras y equipos electrónicos.', 46, 340, 382, 17, INK)
        self.txt('700 / MARCA Y TITULARES', 490, 156, 12, 700)
        self.para('Nombre comercial y títulos breves. La marca final ya está convertida a curvas en los SVG.', 490, 183, 290, 12)
        self.txt('500 / DESCRIPTOR Y SUBTÍTULOS', 490, 269, 12, 700)
        self.para('“Servicio técnico”, datos destacados y encabezados de formularios.', 490, 297, 290, 12)
        self.txt('400 / TEXTO Y DATOS', 490, 371, 12, 700)
        self.para('Presupuestos, descripciones, contacto y condiciones. Conservá aire y contraste.', 490, 399, 290, 12)
        self.rect(42, 472, 758, 48, '#FFFFFF', 8)
        self.para('Se entregan las fuentes y su licencia SIL Open Font License 1.1. En las plantillas los textos quedan editables; en los logos, la tipografía está trazada.', 57, 485, 728, 10)

    def main(self, code):
        self.new(f'{code} / La firma principal.', 'LOGO Y COMPOSICIONES')
        self.rect(42, 145, 470, 337, '#FFFFFF', 14)
        self.rect(534, 145, 266, 337, '#FFFFFF', 14)
        self.img(self.asset(code, 'horizontal'), 61, 210, 432, 140)
        self.txt('Horizontal / uso habitual', 63, 438, 12, 500)
        self.img(self.asset(code, 'vertical'), 550, 163, 235, 274)
        self.txt('Vertical / espacios más cuadrados', 552, 450, 10, 500)
        self.para('Usá el logo completo en presupuestos, tarjetas y primeras presentaciones. El símbolo solo funciona cuando el nombre ya está presente o la marca ya es conocida.', 42, 504, 748, 12)

    def themes(self, code):
        self.new(f'{code} / El fondo define la versión.', 'COLOR Y MONOCROMÍA')
        panels = [(42, 144, 'color', PAPER, 'Color / fondo claro'), (430, 144, 'oscuro', INK, 'Invertido / fondo oscuro'), (42, 337, 'negro', '#FFFFFF', 'Una tinta / negro'), (430, 337, 'blanco', INK, 'Una tinta / blanco')]
        for x, y, theme, bg, label in panels:
            self.rect(x, y, 370, 172, bg, 12, stroke='#D9DFDC' if bg in [PAPER, '#FFFFFF'] else None)
            self.img(self.asset(code, 'horizontal', theme), x + 12, y + 19, 346, 104)
            self.txt(label, x + 17, y + 144, 11, 500, PAPER if bg == INK else INK)
        self.para('Las versiones negro y blanco tienen fondo transparente: la antena conserva solo el contorno y los ojos quedan calados. Para una tinta o grabado, verificá el tamaño de reproducción.', 42, 529, 748, 10)

    def profiles_seals(self, code):
        self.new(f'{code} / Foto de perfil.', 'INSTAGRAM Y REDES')
        for x, dark in [(42, True), (430, False)]:
            bg = INK if dark else '#FFFFFF'
            fg = PAPER if dark else INK
            self.rect(x, 145, 370, 356, bg, 12)
            self.c.saveState()
            clip = self.c.beginPath()
            clip.circle(x + 185, H - 281, 108)
            self.c.clipPath(clip, stroke=0, fill=0)
            self.img(self.asset(code, 'avatar_instagram', 'azul' if dark else 'claro', '02_Perfiles'), x + 77, 173, 216, 216)
            self.c.restoreState()
            self.txt('Perfil principal / azul' if dark else 'Alternativa / clara', x + 24, 420, 16, 700, fg)
            self.para('1080 × 1080 px. Primer plano de cabeza y cuello, con ojos visibles y margen para el recorte circular.', x + 24, 454, 322, 11, fg)
        self.para('En el perfil usá el retrato adaptado: el nombre de la cuenta ya identifica a TECNOFIX. En las publicaciones, conservá la firma completa y el descriptor “Servicio técnico”.', 42, 520, 748, 11)

    def applications(self, code):
        self.new(f'{code} / La marca en uso.', 'PLANTILLAS EDITABLES')
        folder = OUT / '05_Plantillas'
        self.rect(42, 143, 366, 342, '#FFFFFF', 12)
        self.rect(429, 143, 180, 342, '#E5EBE8', 12)
        self.rect(630, 143, 170, 342, '#FFFFFF', 12)
        self.img(folder / f'TECNOFIX_{code}_tarjeta_frente_90x50_sangrado3mm.png', 56, 154, 338, 166)
        self.img(folder / f'TECNOFIX_{code}_tarjeta_dorso_90x50_sangrado3mm.png', 56, 321, 338, 151)
        self.img(folder / f'TECNOFIX_{code}_post_1080x1080.png', 439, 155, 160, 160)
        self.img(folder / f'TECNOFIX_{code}_etiqueta_servicio_70x40.png', 439, 343, 160, 114)
        self.img(folder / f'TECNOFIX_{code}_presupuesto_A4.png', 638, 158, 154, 286)
        self.txt('Tarjeta 90 × 50 mm', 57, 497, 11, 700)
        self.txt('Redes y etiquetas', 437, 497, 11, 700)
        self.txt('Presupuesto A4', 634, 497, 11, 700)
        self.para('También se incluyen historia, portada y cartel de 120 × 60 cm. Completá los campos entre corchetes con tus datos antes de imprimir o publicar. El cuadro de QR es un espacio reservado, no un código utilizable.', 42, 524, 748, 10)

    def spacing(self):
        self.new('Aire y tamaño: dos reglas simples.', 'LEGIBILIDAD')
        code = self.codes[-1]
        self.rect(62, 156, 412, 164, '#FFFFFF', 8)
        self.img(self.asset(code, 'horizontal'), 97, 183, 342, 110)
        self.c.setStrokeColor(HexColor(ORANGE))
        self.c.setLineWidth(0.8)
        self.c.setDash(3, 3)
        self.c.rect(97, H - 293, 342, 110, fill=0, stroke=1)
        self.c.rect(73, H - 317, 390, 158, fill=0, stroke=1)
        self.c.setDash()
        self.txt('x', 81, 195, 13, 700, ORANGE)
        self.para('Reserva mínima: x alrededor de todo el dibujo. En el logo completo, x es la altura de las mayúsculas del descriptor. En el símbolo, dejá al menos 10% de su ancho.', 498, 160, 288, 12, INK)
        self.txt('MÍNIMOS RECOMENDADOS', 42, 358, 12, 700)
        rows = [('Aplicación', 'Medida recomendada'), ('Logo horizontal', '360 px / 85 mm'), ('Símbolo completo', '96 px / 22 mm'), ('Símbolo reducido', '64 px / 16 mm'), ('Perfil de Instagram', 'Archivo 1080 × 1080 px')]
        for idx, row in enumerate(rows):
            y = 391 + idx * 25
            if idx == 0:
                self.rect(42, y - 3, 758, 23, INK, 4)
            for val, x in zip(row, [54, 440]):
                self.txt(val, x, y, 10, 700 if idx == 0 else 400, PAPER if idx == 0 else INK)
        self.para('Los mínimos dependen del soporte: hacé una prueba real para estampado, bordado y papeles absorbentes. En R05 la versión reducida elimina tornillos y costuras secundarias.', 42, 529, 748, 10)

    def photos(self):
        self.new('Una firma que acompaña la foto.', 'FIRMAS PARA FOTOGRAFÍAS')
        self.img(OUT / '08_Mockups' / '04_Firmas_fotos.png', 42, 130, 758, 359)
        self.para('Firma horizontal: empezá con 30–38% del ancho de la foto y un margen del 4% del lado menor. Blanco sobre zonas oscuras; negro sobre fondos claros. Si hay mucho detalle, usá una placa de contraste.', 42, 508, 748, 11)

    def production(self):
        self.new('Listo para editar, compartir e imprimir.', 'ENTREGA Y PRODUCCIÓN')
        self.txt('QUÉ ARCHIVO ELEGIR', 42, 148, 12, 700)
        self.para('SVG · Archivo vectorial editable. Elegilo para cartelería, imprenta, recorte, escalado y nuevos diseños. Los logos no dependen de una fuente instalada.\n\nPNG · Archivo con transparencia. Elegilo para fotos, Canva, WhatsApp, redes y documentos. No lo agrandes por encima de su resolución.\n\nPDF · Guía para consulta y un logo horizontal vectorial por modelo para enviar al proveedor.', 42, 181, 355, 12, INK)
        self.txt('CARPETAS DE CADA MODELO', 444, 148, 12, 700)
        self.para('01_Logos / firmas, símbolo y reducciones\n02_Perfiles / claro y oscuro, 1080 px\n03_Firmas_para_fotos / firmas y placas\n04_Recursos / patrón de marca\n05_Plantillas / papelería y redes\n06_Instagram / posts e historia\n07_Eventos_y_merch / banderas y estampas', 444, 182, 356, 12, INK)
        self.txt('ANTES DE PRODUCIR', 444, 350, 12, 700)
        self.para('Tarjetas: medida final 90 × 50 mm, con 3 mm de sangrado por lado. Mantené los datos importantes a 4 mm del corte. Banderas: el arte vertical es una base rectangular que se adapta al molde del proveedor.\n\nUsá negro 100 K para texto pequeño a una tinta. Para color, pedí una prueba con el perfil y el soporte del proveedor.', 444, 379, 356, 10)
        self.rect(42, 471, 758, 65, INK, 10)
        self.para('Conservá proporciones, tipografía y colores. Evitá estirar, rotar, agregar expresiones, contornear el nombre o aplicar sombras. Usá esta identidad de forma consistente para sostener el reconocimiento.', 58, 486, 726, 11, PAPER)

    def build(self):
        self.cover()
        self.idea()
        self.palette()
        self.typography()
        for code in self.codes:
            self.main(code)
            self.themes(code)
            self.profiles_seals(code)
            self.applications(code)
        self.spacing()
        self.photos()
        self.production()
        self.c.save()
        print(self.path, self.page, 'páginas', flush=True)
if __name__ == '__main__':
    Guide(OUT / 'TECNOFIX_R05_Guia_de_identidad.pdf', ['R05']).build()
