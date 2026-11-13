"""Arma la biblioteca de objetos vectoriales de TECNOFIX a partir de colecciones abiertas de íconos.

Uso:
  npm i @iconify-json/tabler @iconify-json/fluent-emoji-flat      # en cualquier carpeta
  python herramientas/crear_biblioteca_objetos.py RUTA/node_modules/@iconify-json
Salida: TECNOFIX_R05/11_Objetos/ (SVG en la paleta de la marca + hoja de muestra PNG)

- linea_*: íconos de trazo de Tabler Icons (MIT) en tinta, marfil y naranja.
- ilustracion: Fluent Emoji Flat (Microsoft, MIT) con sus colores llevados a la paleta de la marca.
"""
import json, re, sys, colorsys
from pathlib import Path
SRC = Path(sys.argv[1]); OUT = Path(__file__).resolve().parents[1] / 'TECNOFIX_R05' / '11_Objetos'
INK, ORANGE, PAPER, GRAY = '#142C3A', '#F08A25', '#F7F4ED', '#5B6B73'
LINEA = {  # nombre en español: ícono de Tabler
 'consola_joystick': 'device-gamepad-2', 'joystick_clasico': 'device-gamepad', 'joystick_moderno': 'device-gamepad-3',
 'pc_escritorio': 'device-desktop', 'notebook': 'device-laptop', 'televisor': 'device-tv', 'celular': 'device-mobile',
 'tablet': 'device-tablet', 'impresora': 'printer', 'procesador': 'cpu', 'chip': 'cpu-2', 'ventilador': 'propeller',
 'aire': 'wind', 'temperatura': 'temperature', 'temperatura_alta': 'temperature-sun', 'temperatura_baja': 'temperature-snow',
 'fuego': 'flame', 'gota': 'droplet', 'frio': 'snowflake', 'llave': 'tool', 'herramientas': 'tools', 'martillo': 'hammer',
 'taladro': 'hammer-drill', 'pincel': 'brush', 'aerosol': 'spray', 'aspiradora': 'vacuum-cleaner', 'enchufe': 'plug',
 'conectado': 'plug-connected', 'bateria': 'battery-charging', 'energia': 'bolt', 'encendido': 'power', 'teclado': 'keyboard',
 'mouse': 'mouse', 'auriculares': 'headphones', 'usb': 'usb', 'tarjeta_sd': 'device-sd-card', 'wifi': 'wifi', 'router': 'router',
 'servidor': 'server', 'disco_datos': 'database', 'descarga': 'cloud-download', 'virus': 'virus', 'falla': 'bug',
 'alerta': 'alert-triangle', 'proteccion': 'shield-checkered', 'candado': 'lock', 'buscar': 'search', 'microscopio': 'microscope',
 'idea': 'bulb', 'ajustes': 'settings', 'actualizar': 'refresh', 'reloj': 'clock', 'calendario': 'calendar', 'mensaje': 'message-circle',
 'whatsapp': 'brand-whatsapp', 'instagram': 'brand-instagram', 'paquete': 'package', 'envio': 'truck-delivery', 'garantia': 'certificate',
 'presupuesto': 'file-text', 'pago': 'cash', 'foto': 'photo', 'papelera': 'trash', 'estrella': 'star', 'favorito': 'heart',
}
ILUS = {
 'consola_joystick': 'video-game', 'joystick_arcade': 'joystick', 'notebook': 'laptop', 'pc_escritorio': 'desktop-computer',
 'impresora': 'printer', 'disquete': 'floppy-disk', 'disco': 'optical-disk',
 'celular': 'mobile-phone', 'televisor': 'television', 'bateria': 'battery', 'bateria_baja': 'low-battery', 'enchufe': 'electric-plug',
 'llave': 'wrench', 'destornillador': 'screwdriver', 'martillo': 'hammer', 'martillo_y_llave': 'hammer-and-wrench',
 'caja_herramientas': 'toolbox', 'engranaje': 'gear', 'lupa': 'magnifying-glass-tilted-left', 'termometro': 'thermometer',
 'fuego': 'fire', 'gota': 'droplet', 'gotas': 'sweat-droplets', 'soplido': 'dashing-away', 'escoba': 'broom', 'esponja': 'sponge',
 'jabon': 'soap', 'idea': 'light-bulb', 'iman': 'magnet', 'paquete': 'package', 'cronometro': 'stopwatch', 'listo': 'check-mark-button',
 'alerta': 'warning', 'brillos': 'sparkles', 'antena': 'satellite-antenna',
}

def hexrgb(h):
    h = h.lstrip('#'); h = ''.join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def marca(h):
    """Lleva un color cualquiera al tono más cercano de la paleta de TECNOFIX."""
    r, g, b = hexrgb(h); hh, l, s = colorsys.rgb_to_hls(r, g, b); deg = hh * 360
    if l > .86: return PAPER if s < .5 or l > .93 else '#FBD9B0'
    if s < .18: return INK if l < .28 else GRAY if l < .55 else '#B7C3C9' if l < .78 else '#DDE3E4'
    if deg < 70 or deg > 330:                                   # rojos, naranjas y amarillos -> naranja de marca
        return '#B85F0E' if l < .38 else ORANGE if l < .68 else '#F8B46A'
    return INK if l < .33 else '#2E4D5F' if l < .52 else '#6F93A6' if l < .72 else '#B7C3C9'   # azules, verdes, violetas

def svg_linea(body, color, w=24):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 {w} {w}" color="{color}">'
            f'{body}</svg>')

def main():
    tab = json.load(open(SRC / 'tabler' / 'icons.json')); flu = json.load(open(SRC / 'fluent-emoji-flat' / 'icons.json'))
    for carpeta, color in [('linea_tinta', INK), ('linea_marfil', PAPER), ('linea_naranja', ORANGE)]:
        d = OUT / carpeta; d.mkdir(parents=True, exist_ok=True)
        for nombre, ic in LINEA.items():
            (d / f'{nombre}.svg').write_text(svg_linea(tab['icons'][ic]['body'], color, tab.get('width', 24)), encoding='utf-8')
    d = OUT / 'ilustracion'; d.mkdir(parents=True, exist_ok=True); w = flu.get('width', 32)
    for nombre, ic in ILUS.items():
        body = re.sub(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', lambda m: marca(m[0]), flu['icons'][ic]['body'])
        (d / f'{nombre}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 {w} {w}">{body}</svg>', encoding='utf-8')
    hoja()
    print(len(LINEA), 'objetos de línea x 3 colores y', len(ILUS), 'ilustraciones en', OUT)

def hoja():
    import cairosvg, io
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(str(OUT.parent / '00_Guia_y_fuentes' / 'SpaceGrotesk-500.ttf'), 15)
    def grid(carpeta, nombres, fondo, texto, cols, tam):
        cw, ch = tam + 44, tam + 46; rows = -(-len(nombres) // cols)
        im = Image.new('RGB', (cols * cw + 20, rows * ch + 20), fondo); dr = ImageDraw.Draw(im)
        for i, n in enumerate(nombres):
            png = cairosvg.svg2png(url=str(OUT / carpeta / f'{n}.svg'), output_width=tam, output_height=tam)
            ic = Image.open(io.BytesIO(png)).convert('RGBA'); x = 10 + (i % cols) * cw; y = 10 + (i // cols) * ch
            im.paste(ic, (x + 22, y + 6), ic)
            dr.text((x + cw / 2, y + tam + 14), n.replace('_', ' '), font=font, fill=texto, anchor='ma')
        return im
    a = grid('linea_tinta', list(LINEA), PAPER, INK, 9, 96); b = grid('linea_marfil', list(LINEA)[:18], INK, PAPER, 9, 96)
    c = grid('linea_naranja', list(LINEA)[18:27], INK, PAPER, 9, 96); e = grid('ilustracion', list(ILUS), PAPER, INK, 8, 116)
    wmax = max(x.width for x in (a, b, c, e)); h = sum(x.height for x in (a, b, c, e))
    sheet = Image.new('RGB', (wmax, h), PAPER); y = 0
    for x in (a, b, c, e): sheet.paste(x, (0, y)); y += x.height
    sheet.save(OUT / 'MUESTRA_objetos.png')

if __name__ == '__main__':
    main()
