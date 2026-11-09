from pathlib import Path
from pathlib import Path
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
OUT = Path(__file__).resolve().parents[1] / 'TECNOFIX_R05'
pdfmetrics.registerFont(TTFont('PreviewSpace', str(OUT / '00_Guia_y_fuentes' / 'SpaceGrotesk-400.ttf')))
images = [OUT / 'Vista_perfil_Instagram.png'] + sorted((OUT / '08_Mockups').glob('*.png'))
c = canvas.Canvas(str(OUT / 'TECNOFIX_R05_Aplicaciones.pdf'), pageCompression=1)
c.setTitle('TECNOFIX · R05 definitivo · Aplicaciones de marca')
c.setAuthor('TECNOFIX')
for i, p in enumerate(images, 1):
    im = Image.open(p)
    iw, ih = im.size
    w = 1200
    h = w * ih / iw
    c.setPageSize((w, h + 28))
    c.setFillColor(HexColor('#F7F4ED'))
    c.rect(0, 0, w, h + 28, fill=1, stroke=0)
    c.drawImage(ImageReader(im), 0, 28, w, h)
    c.setFillColor(HexColor('#142C3A'))
    c.setFont('PreviewSpace', 9)
    c.drawString(16, 10, 'TECNOFIX · Servicio técnico | R05 definitivo. Las escenas y el usuario de Instagram son ilustrativos.')
    c.drawRightString(w - 16, 10, f'{i:02d} / {len(images):02d}')
    c.showPage()
c.save()
labels = ['Perfil de Instagram', 'Instagram', 'Merchandising', 'Banderas', 'Fotos']
nav = ''.join((f'<button data-page="{i}" aria-pressed="{str(i == 0).lower()}">{s}</button>' for i, s in enumerate(labels)))
figures = ''.join((f'<figure id="p{i}"' + (' class="active"' if i == 0 else '') + f'><a href="{p.relative_to(OUT)}" target="_blank" rel="noopener"><img src="{p.relative_to(OUT)}" alt="{labels[i]} · TECNOFIX R05"></a><figcaption>{labels[i]} · <a href="{p.relative_to(OUT)}" download>Descargar imagen PNG</a></figcaption></figure>' for i, p in enumerate(images)))
html = '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TECNOFIX · R05 definitivo</title><style>@font-face{font-family:Space;src:url(\'00_Guia_y_fuentes/SpaceGrotesk-Variable.ttf\');font-weight:300 700}*{box-sizing:border-box}body{margin:0;background:#F7F4ED;color:#142C3A;font-family:Space,Arial,sans-serif}header{padding:32px 5vw;background:#142C3A;color:#F7F4ED}header small{color:#F08A25;letter-spacing:.14em}h1{font-size:clamp(30px,4vw,48px);margin:14px 0}header a{color:#F08A25}nav{display:flex;flex-wrap:wrap;gap:10px;padding:24px 5vw 8px}button{font:inherit;padding:10px 20px;border-radius:30px;background:transparent;border:1px solid #142C3A;color:#142C3A;cursor:pointer}button[aria-pressed=true]{background:#142C3A;color:#F7F4ED}main{max-width:1800px;margin:auto;padding:15px 5vw 28px}figure{display:none;margin:0}figure.active{display:block}img{width:100%;height:auto;display:block;border-radius:14px}figcaption{font-size:13px;padding-top:12px}a{color:inherit}footer{padding:0 5vw 30px;font-size:12px;color:#5B6B73}</style></head><body><header><small>TECNOFIX · SERVICIO TÉCNICO</small><h1>R05, nuestra identidad.</h1><a href="TECNOFIX_R05_Aplicaciones.pdf">Ver presentación en PDF</a></header><nav>NAV</nav><main>FIGURES</main><footer>Identidad definitiva con dos sensores verticales en el visor. Las imágenes muestran maquetas de aplicación. Los archivos de producción están en las carpetas de logos y plantillas.</footer><script>document.querySelectorAll(\'button\').forEach(b=>b.onclick=()=>{document.querySelectorAll(\'button\').forEach(x=>x.setAttribute(\'aria-pressed\',x===b));document.querySelectorAll(\'figure\').forEach(f=>f.classList.toggle(\'active\',f.id===\'p\'+b.dataset.page));});</script></body></html>'.replace('NAV', nav).replace('FIGURES', figures)
(OUT / 'VER_APLICACIONES.html').write_text(html, encoding='utf-8')
print('Presentación y galería actualizadas.')
