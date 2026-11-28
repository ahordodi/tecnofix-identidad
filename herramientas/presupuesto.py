"""Hoja de presupuesto con la marca TECNOFIX (R05), en PDF A4 (para imprimir) y PNG (para WhatsApp).

Uso:
  python3 herramientas/presupuesto.py datos.json carpeta_salida/

datos.json:
  {
    "numero": "0001",
    "fecha": "28/11/2026",
    "cliente": "",          # vacío = línea para completar a mano
    "equipo": "",
    "telefono": "",
    "items": [ {"concepto": "Pantalla", "detalle": "Repuesto", "importe": 86000}, ... ],
    "notas": ["Precios en pesos argentinos."],
    "firma": true,          # false = sin línea de firma
    "qr": {"url": "...", "titulo": "...", "texto": "...", "corto": "link visible"}   # opcional
  }

Usa los logos y la tipografía Space Grotesk del repo; renderiza con Playwright (Chromium).
"""
import base64, io, json, subprocess, sys, tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1] / "TECNOFIX_R05"
TINTA, NARANJA, MARFIL, ACERO = "#142C3A", "#F08A25", "#F7F4ED", "#B7C3C9"


def pesos(n):
    return "$" + f"{int(round(n)):,}".replace(",", ".")


def qr_data_uri(url):
    import qrcode  # pip install qrcode
    q = qrcode.QRCode(border=1, box_size=12, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url); q.make(fit=True)
    img = q.make_image(fill_color=TINTA, back_color="white")
    b = io.BytesIO(); img.save(b, format="PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def campo(etiqueta, valor):
    v = valor if valor else "&nbsp;"
    return f'<div class="campo"><span class="et">{etiqueta}</span><span class="val">{v}</span></div>'


def html(d):
    filas = ""
    for i in d["items"]:
        detalle = f'<br><small>{i["detalle"]}</small>' if i.get("detalle") else ""
        filas += f'<tr><td><b>{i["concepto"]}</b>{detalle}</td><td class="num">{pesos(i["importe"])}</td></tr>'
    total = sum(i["importe"] for i in d["items"])
    notas = "".join(f"<li>{n}</li>" for n in d.get("notas", []))
    firma = '<div class="firma">Firma y aclaración del cliente</div>' if d.get("firma", True) else ""
    qr = ""
    if d.get("qr"):
        q = d["qr"]
        qr = (f'<div class="qr"><img src="{qr_data_uri(q["url"])}"><div><b>{q.get("titulo", "Repuesto")}</b>'
              f'<span>{q.get("texto", "Escaneá el código para ver la publicación.")}</span><small>{q.get("corto", "")}</small></div></div>')
    fuente = (RAIZ / "00_Guia_y_fuentes").as_uri()
    logo = (RAIZ / "01_Logos" / "TECNOFIX_R05_horizontal_blanco.png").as_uri()
    simbolo = (RAIZ / "01_Logos" / "TECNOFIX_R05_simbolo_color.png").as_uri()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:SG;src:url({fuente}/SpaceGrotesk-400.ttf);font-weight:400}}
@font-face{{font-family:SG;src:url({fuente}/SpaceGrotesk-500.ttf);font-weight:500}}
@font-face{{font-family:SG;src:url({fuente}/SpaceGrotesk-700.ttf);font-weight:700}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;width:794px;height:1123px;font-family:SG;color:{TINTA};background:{MARFIL};position:relative;overflow:hidden}}
.cab{{background:{TINTA};color:{MARFIL};padding:38px 56px 34px;display:flex;justify-content:space-between;align-items:center}}
.cab img{{height:62px}}
.doc{{text-align:right}}
.doc h1{{margin:0;font-size:34px;letter-spacing:3px;font-weight:700}}
.doc div{{font-size:15px;opacity:.85;margin-top:6px}}
.franja{{height:10px;background:{NARANJA}}}
.cuerpo{{padding:36px 56px}}
.datos{{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px;margin-bottom:30px}}
.campo{{display:flex;flex-direction:column;gap:4px}}
.campo.ancho{{grid-column:1/3}}
.et{{font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#56707F;font-weight:500}}
.val{{font-size:18px;border-bottom:2px solid {ACERO};padding:4px 0 6px;min-height:34px}}
table{{width:100%;border-collapse:collapse;font-size:17px}}
th{{text-align:left;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:{MARFIL};background:{TINTA};padding:12px 16px;font-weight:500}}
th.num{{text-align:right}}
td{{padding:16px;border-bottom:1px solid #E3DCCD;background:#FFFFFF}}
td small{{color:#56707F;font-size:14px}}
td.num{{text-align:right;font-weight:700;white-space:nowrap}}
.total{{display:flex;justify-content:space-between;align-items:center;background:{NARANJA};color:{TINTA};padding:18px 16px;margin-top:0;border-radius:0 0 14px 14px}}
.total span{{font-size:15px;letter-spacing:3px;font-weight:700}}
.total b{{font-size:34px}}
.notas{{margin-top:30px;font-size:14px;color:#3E5563;line-height:1.6}}
.notas ul{{margin:6px 0 0;padding-left:18px}}
.pie{{position:absolute;left:0;right:0;bottom:0;background:{TINTA};color:{MARFIL};padding:20px 56px;display:flex;justify-content:space-between;align-items:center;font-size:15px}}
.pie b{{color:{NARANJA}}}
.fixie{{position:absolute;right:46px;bottom:86px;width:120px;opacity:.95}}
.qr{{margin-top:26px;display:flex;gap:24px;align-items:center;background:#FFFFFF;border:2px solid {TINTA};border-radius:18px;padding:18px 22px;width:560px}}
.qr img{{width:150px;height:150px}}
.qr div{{display:flex;flex-direction:column;gap:6px}}
.qr b{{font-size:19px}}
.qr span{{font-size:15px;color:#3E5563;line-height:1.4}}
.qr small{{font-size:12px;color:#56707F;word-break:break-all}}
.firma{{position:absolute;left:56px;bottom:110px;width:260px;border-top:2px solid {ACERO};padding-top:8px;font-size:12px;letter-spacing:2px;color:#56707F;text-transform:uppercase}}
</style></head><body>
<div class="cab"><img src="{logo}"><div class="doc"><h1>PRESUPUESTO</h1><div>N.º {d.get('numero','')} · {d.get('fecha','')}</div></div></div>
<div class="franja"></div>
<div class="cuerpo">
 <div class="datos">{campo('Cliente', d.get('cliente'))}{campo('Teléfono', d.get('telefono'))}<div class="campo ancho"><span class="et">Equipo</span><span class="val">{d.get('equipo') or '&nbsp;'}</span></div></div>
 <table><tr><th>Concepto</th><th class="num">Importe</th></tr>{filas}</table>
 <div class="total"><span>TOTAL</span><b>{pesos(total)}</b></div>
 <div class="notas"><b>Observaciones</b><ul>{notas}</ul></div>
 {qr}
</div>
{firma}
<img class="fixie" src="{simbolo}">
<div class="pie"><span>TECNOFIX · Servicio técnico · Villa Ángela, Chaco</span><span>Instagram <b>@tecno_fixva</b></span></div>
</body></html>"""


def main():
    datos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sal = Path(sys.argv[2]).resolve(); sal.mkdir(parents=True, exist_ok=True)
    base = f"TECNOFIX_presupuesto_{datos.get('numero', '0000')}"
    h = sal / f"{base}.html"; h.write_text(html(datos), encoding="utf-8")
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:794,height:1123}},deviceScaleFactor:2}});
await p.goto('{h.as_uri()}');await p.waitForTimeout(400);await p.pdf({{path:'{sal / (base + '.pdf')}',width:'794px',height:'1123px',printBackground:true}});
await p.screenshot({{path:'{sal / (base + '.png')}'}});await b.close()}})()"""
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js)
    subprocess.run(["node", f.name], check=True)
    print(sal / f"{base}.pdf", sal / f"{base}.png")


if __name__ == "__main__":
    main()
