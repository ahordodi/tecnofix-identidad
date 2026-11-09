from core import *
import os, tempfile
from xml.sax.saxutils import escape as xml_escape
CACHE = Path(tempfile.gettempdir()) / 'tecnofix-identidad'
CACHE.mkdir(parents=True, exist_ok=True)
ENV = os.environ.copy()
ENV['INKSCAPE_PROFILE_DIR'] = str(CACHE / 'inkscape')
ENV['XDG_CACHE_HOME'] = str(CACHE / 'cache')
Path(ENV['INKSCAPE_PROFILE_DIR']).mkdir(exist_ok=True)
Path(ENV['XDG_CACHE_HOME']).mkdir(exist_ok=True)
if os.name != 'nt':
    config = CACHE / 'fonts.conf'
    config.write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><include ignore_missing="yes">/etc/fonts/fonts.conf</include><dir>' + xml_escape(str(OUT / '00_Guia_y_fuentes')) + '</dir><cachedir>' + xml_escape(str(CACHE / 'font-cache')) + '</cachedir></fontconfig>', encoding='utf-8')
    ENV['FONTCONFIG_FILE'] = str(config)

def templates(model):
    folder = OUT / '05_Plantillas'
    folder.mkdir(parents=True, exist_ok=True)

    def live(s, x, y, size=10, weight=500, color=INK):
        return f'<text x="{x}" y="{y}" font-family="Space Grotesk,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>'

    def embed_logo(x, y, w, theme='color'):
        raw = horizontal(model, theme)
        dims = re.search('viewBox="0 0 ([\\d.]+) ([\\d.]+)"', raw)
        ww, hh = map(float, dims.groups())
        inner = re.sub('^.*?<title>.*?</title>', '', raw, flags=re.S).removesuffix('</svg>')
        return f'<g transform="translate({x} {y}) scale({w / ww})">{inner}</g>'

    def save(name, body, w, h, mm):
        (folder / f'TECNOFIX_{model}_{name}.svg').write_text(svg(body, w, h, f'TECNOFIX {model} · Plantilla editable {name}', mm), encoding='utf-8')
    body = rr(0, 0, 960, 560, 0, PAPER) + embed_logo(82, 116, 790)
    body += rr(70, 455, 150, 8, 4, ORANGE) + live('REPARACIÓN · MANTENIMIENTO · ASESORAMIENTO', 70, 500, 22, 500)
    save('tarjeta_frente_90x50_sangrado3mm', body, 960, 560, (96, 56))
    body = rr(0, 0, 960, 560, 0, INK)
    body += live('Nombre y apellido', 75, 126, 43, 700, PAPER) + live('Servicio técnico', 75, 171, 26, 500, PAPER)
    body += rr(75, 213, 113, 7, 3, ORANGE)
    for label, y in [('[Teléfono / WhatsApp]', 287), ('[Usuario de redes]', 344), ('[Zona de atención]', 401)]:
        body += live(label, 75, y, 27, 500, PAPER)
    body += rr(738, 260, 145, 145, 10, None, PAPER, 3) + live('QR DE', 772, 322, 15, 700, PAPER) + live('CONTACTO', 758, 349, 15, 700, PAPER)
    save('tarjeta_dorso_90x50_sangrado3mm', body, 960, 560, (96, 56))
    body = rr(0, 0, 700, 400, 0, '#FFFFFF') + embed_logo(28, 16, 430, 'negro')
    for label, y in [('Equipo / cliente:', 172), ('Orden / fecha:', 236), ('Trabajo realizado:', 300)]:
        body += live(label, 30, y, 20, 500, '#000000') + line(f'M220 {y + 4}H667', '#000000', 1.5)
    body += live('[Contacto del servicio técnico]', 30, 367, 18, 500, '#000000')
    save('etiqueta_servicio_70x40', body, 700, 400, (70, 40))
    body = rr(0, 0, 794, 1123, 0, '#FFFFFF') + embed_logo(48, 35, 455)
    body += live('PRESUPUESTO', 48, 230, 32, 700) + live('N.º [0000] · [Fecha]', 48, 265, 16)
    fields = [('Cliente: [Nombre / razón social]', 316), ('Equipo: [Marca, modelo y número de serie]', 352), ('Contacto: [Teléfono / correo]', 388)]
    for label, y in fields:
        body += live(label, 48, y, 17)
    body += rr(48, 438, 698, 39, 4, INK)
    for txt_, x in [('Detalle del trabajo', 64), ('Cant.', 485), ('Importe', 640)]:
        body += live(txt_, x, 465, 15, 700, PAPER)
    for idx, y in enumerate([516, 579, 642, 705]):
        body += live('[Descripción]', 64, y, 16) + live('[1]', 496, y, 16) + live('[$ 0]', 637, y, 16) + line(f'M48 {y + 20}H746', '#D3DAD9', 1)
    body += live('TOTAL: [$ 0]', 522, 796, 24, 700)
    for label, y in [('Diagnóstico: [Detalle]', 873), ('Plazo estimado: [A completar]', 911), ('Condiciones y vigencia: [A completar]', 949), ('Contacto / datos fiscales: [A completar]', 1044)]:
        body += live(label, 48, y, 16)
    save('presupuesto_A4', body, 794, 1123, (210, 297))
    body = rr(0, 0, 2400, 1200, 0, INK) + embed_logo(160, 90, 2050, 'oscuro')
    body += rr(160, 732, 220, 12, 6, ORANGE)
    body += live('PC · NOTEBOOKS · IMPRESORAS', 160, 865, 83, 700, PAPER)
    body += live('Reparación y mantenimiento de equipos electrónicos', 160, 968, 48, 400, PAPER)
    body += live('[WhatsApp / teléfono]  ·  [Zona de atención]', 160, 1111, 43, 500, PAPER)
    save('cartel_120x60cm', body, 2400, 1200, (1200, 600))
    for name, w, h in [('post_1080x1080', 1080, 1080), ('historia_1080x1920', 1080, 1920), ('portada_1640x624', 1640, 624)]:
        body = rr(0, 0, w, h, 0, PAPER) + rr(w - 160, 0, 160, h, 0, INK)
        lw = 640 if w == 1080 else 760
        body += embed_logo(72, 70, lw)
        ty = 440 if h > 1000 else 350
        body += live('[Título principal]', 72, ty, 62 if h > 1000 else 49, 700)
        body += live('[Mensaje o servicio destacado]', 72, ty + 84, 30)
        if h > 1000:
            body += rr(72, ty + 140, w - 305, h - ty - 360, 24, None, GRAY, 3) + live('ESPACIO PARA FOTO / CONTENIDO', 97, ty + 210, 20, 500, GRAY)
        body += live('[WhatsApp / usuario de redes]', 72, h - 105, 27, 500)
        save(name, body, w, h, None)
