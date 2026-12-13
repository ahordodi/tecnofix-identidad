#!/usr/bin/env python3
"""
texto.py - revisa el texto de una publicación de Instagram de TECNOFIX y
muestra lo que se ve en el feed antes del "… más".

Adaptado de caption.py de instagram-agent-skill (c) 2026 Jake Schincariol,
licencia MIT (ver LICENCIA_ORIGEN.txt). Los pedidos en voseo, los hashtags de
relleno en español y los controles de marca (escribinos, Villa Ángela,
afirmaciones sin confirmar) son nuevos.

El corte de 125 caracteres es aproximado: cambia con el teléfono y los saltos
de línea. Conviene dejar margen y no calzarlo justo.

Uso
  python3 texto.py texto.txt
  python3 texto.py texto.txt --claves "joystick drift,arreglo de joystick"
  python3 texto.py - < texto.txt
  python3 texto.py texto.txt --json
"""

import argparse
import json
import re
import sys
import textwrap

LIMITE = 2200        # límite de Instagram
CORTE = 125          # donde el feed corta con "… más"
TOPE_HASHTAGS = 5    # Instagram limita a 5 hashtags por post o reel desde diciembre de 2025

HASHTAG_RE = re.compile(r"(?:^|\s)(#\w+)")
MENCION_RE = re.compile(r"(?:^|\s)(@[\w.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|ar|io|net|org|app)(?:/\S*)?\b",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿✅]")
CONCRETO_RE = re.compile(
    r"\$\s?\d|\b\d[\d.,]*\b|\b(?:PS\d|Play\s?\d|PlayStation|Xbox|Nintendo|Switch|Epson|HP|Canon|SSD|HDD|"
    r"joystick|palanca|drift|notebook|compu|impresora|consola|placa|pasta térmica|batería|disco|ventilador|cooler|teclado|mouse)\b", re.IGNORECASE)

PEDIDOS = [
    (re.compile(r"(?i)\bescrib(?:inos|ime|ínos)\b|\bmand(?:anos|ame|á(?:nos)?) (?:un )?(?:mensaje|whats?app|wpp|dm)\b|"
                r"\bpor whats?app\b"), "escribinos"),
    (re.compile(r"(?i)\bguard(?:á|alo|ala|a esto)\b"), "guardar"),
    (re.compile(r"(?i)\bcompart(?:ilo|ila|í)\b|\bmand(?:áselo|ale esto)\b|\bpas(?:áselo|ale esto)\b"), "compartir"),
    (re.compile(r"(?i)\bsegu(?:inos|ime)\b"), "seguir la cuenta"),
    (re.compile(r"(?i)\bcoment(?:á|anos)\b"), "comentar"),
    (re.compile(r"(?i)\blink en (?:la )?bio\b"), "link en la bio"),
    (re.compile(r"(?i)\bcont(?:anos|ame)\b|\bdecinos\b"), "contarnos algo"),
]
RELLENO = {"#viral", "#fyp", "#parati", "#paratí", "#foryou", "#foryoupage", "#explore",
           "#explorepage", "#explorar", "#trending", "#tendencia", "#instagood", "#reels",
           "#reelsinstagram", "#viralreels", "#instadaily", "#like4like", "#follow", "#seguidores"}
# Cosas que TECNOFIX no puede decir sin confirmarlas (regla de marca: nada sin confirmar).
AFIRMACIONES = [
    (re.compile(r"(?i)\bgarant(?:ía|ia|izad[oa]s?|izamos)\b"), "garantía"),
    (re.compile(r"(?i)\b100\s?%"), "100 %"),
    (re.compile(r"(?i)\b(?:el|la|los|las) mejor(?:es)?\b"), "'el mejor'"),
    (re.compile(r"(?i)\bm[aá]s barat[oa]s?\b|\bprecio[s]? m[aá]s baj"), "más barato"),
    (re.compile(r"(?i)\ben el d[ií]a\b|\ben \d+ ?(?:hs?|horas|minutos)\b|\bal instante\b|\bexpress\b"), "plazo"),
    (re.compile(r"(?i)\bgratis\b|\bsin (?:cargo|costo)\b"), "gratis / sin cargo"),
    (re.compile(r"\$\s?\d"), "precio"),
    (re.compile(r"(?i)\bpara siempre\b|\bnunca m[aá]s\b|\bdefinitiv[oa]\b"), "para siempre"),
    (re.compile(r"(?i)\boriginal(?:es)?\b"), "repuesto original"),
    (re.compile(r"(?i)\b\d+ de cada \d+\b|\b\d+\s?%"), "porcentaje o dato"),
]


def ventana(texto, corte):
    t = texto.strip()
    return t if len(t) <= corte else t[:corte]


def analizar(texto, corte=CORTE, claves=None):
    t = texto.strip()
    chars = len(t)
    primera = t.split("\n")[0].strip() if t else ""
    tags = HASHTAG_RE.findall(t)
    vis = ventana(t, corte)
    pedidos = [n for p, n in PEDIDOS if p.search(t)]
    relleno = [x for x in tags if x.lower() in RELLENO]
    claves = [k.strip() for k in (claves or []) if k.strip()]
    afirm = sorted({n for p, n in AFIRMACIONES if p.search(t)})
    emojis = EMOJI_RE.findall(t)
    links = LINK_RE.findall(t)
    controles = []

    def add(n, estado, detalle):
        controles.append({"control": n, "estado": estado, "detalle": detalle})

    add("LARGO", "MAL" if chars > LIMITE else "OK", f"{chars} / {LIMITE} caracteres")
    if not primera:
        add("PRIMERA LÍNEA", "MAL", "arranca con una línea vacía")
    elif primera[0] in "#@":
        add("PRIMERA LÍNEA", "MAL", "arranca con un hashtag o una mención: es el lugar más valioso")
    elif re.match(r"(?i)^\W*(?:hola|buenas|buen d[ií]a|qu[eé] tal)", primera):
        add("PRIMERA LÍNEA", "REVISAR", "arranca saludando; lo que se ve antes del corte es para el gancho o el pedido")
    elif len(primera) > corte:
        add("PRIMERA LÍNEA", "REVISAR", f"{len(primera)} caracteres: se corta a los {corte}. Bien si corta en suspenso, mal si corta a mitad de idea")
    else:
        add("PRIMERA LÍNEA", "OK", f"{len(primera)} caracteres, entra entera")
    n_conc = len(CONCRETO_RE.findall(vis))
    add("CONCRETO ARRIBA", "OK" if n_conc else "REVISAR",
        f"{n_conc} equipo(s), marca(s) o número(s) antes del corte" + ("" if n_conc else " - nada concreto antes del '… más'"))
    if len(tags) > TOPE_HASHTAGS:
        add("HASHTAGS", "MAL", f"{len(tags)} hashtags: Instagram permite {TOPE_HASHTAGS} desde diciembre de 2025. Dejá los 5 más específicos")
    elif relleno:
        add("HASHTAGS", "REVISAR", f"{len(tags)} hashtags, {len(relleno)} de relleno ({', '.join(relleno[:3])}): no describen nada")
    else:
        add("HASHTAGS", "OK", f"{len(tags)} hashtag(s)" + (f": {' '.join(tags)}" if tags else ""))
    if tags and any(x in vis for x in tags):
        add("LUGAR DE HASHTAGS", "REVISAR", "hay un hashtag antes del corte: gasta lugar visible en una etiqueta")
    add("LINKS", "REVISAR" if links else "OK",
        f"{len(links)} link(s): en el texto no se pueden tocar. Van en la bio o por mensaje" if links else "sin links muertos")
    if len(pedidos) == 1:
        add("UN SOLO PEDIDO", "OK", f"pide una cosa: {pedidos[0]}")
    elif not pedidos:
        add("UN SOLO PEDIDO", "REVISAR", "no pide nada. Decidí para qué es la publicación")
    else:
        add("UN SOLO PEDIDO", "REVISAR", f"{len(pedidos)} pedidos ({', '.join(pedidos)}): dos pedidos valen lo mismo que ninguno")
    add("ESCRIBINOS", "OK" if "escribinos" in pedidos else "REVISAR",
        "el pedido es 'escribinos'" if "escribinos" in pedidos else "falta el 'escribinos' (regla de marca)")
    add("UBICACIÓN", "OK" if re.search(r"(?i)villa [aá]ngela", t) else "REVISAR",
        "menciona Villa Ángela" if re.search(r"(?i)villa [aá]ngela", t) else "no dice Villa Ángela: el que lo ve no sabe que el taller es de acá")
    dens = len(emojis) * 100 / max(chars, 1)
    add("EMOJIS", "REVISAR" if dens > 4 else "OK",
        f"{len(emojis)} emoji(s), {dens:.1f} cada 100 caracteres" + (" - parece decoración" if dens > 4 else ""))
    add("AFIRMACIONES", "REVISAR" if afirm else "OK",
        (f"confirmá antes de publicar: {', '.join(afirm)}" if afirm else "sin promesas, precios ni plazos para confirmar"))
    if claves:
        low = t.lower()
        hay = [k for k in claves if k.lower() in low]
        faltan = [k for k in claves if k.lower() not in low]
        add("BÚSQUEDA", "OK" if not faltan else ("REVISAR" if hay else "MAL"),
            f"{len(hay)}/{len(claves)} frases de búsqueda" + (f". Faltan: {', '.join(faltan)}" if faltan else ""))
    malos = sum(c["estado"] == "MAL" for c in controles)
    revisar = sum(c["estado"] == "REVISAR" for c in controles)
    veredicto = "ARREGLAR" if malos else ("REVISAR" if revisar else "LISTO")
    return {"caracteres": chars, "visible": vis, "cortado": chars > corte, "hashtags": tags,
            "pedidos": pedidos, "afirmaciones": afirm, "controles": controles, "veredicto": veredicto}


def mostrar(a, ancho=52):
    cab = f"TEXTO · {a['caracteres']} / {LIMITE} caracteres · {len(a['hashtags'])} hashtags · {len(a['pedidos'])} pedido(s)"
    print("\n" + cab + "\n" + "=" * max(len(cab), 64))
    print("\n  LO QUE SE VE EN EL FEED\n  +" + "-" * (ancho + 2) + "+")
    lineas = []
    for raw in a["visible"].split("\n"):
        lineas.extend(textwrap.wrap(raw, ancho) or [""])
    for l in lineas[:8]:
        print(f"  | {l:<{ancho}} |")
    cola = "… más" if a["cortado"] else "(entra entero)"
    print("  +" + "-" * (ancho - len(cola) - 1) + f" {cola} +\n")
    for c in a["controles"]:
        print(f"  {c['estado']:<8} {c['control']:<18} {c['detalle']}")
    print("-" * max(len(cab), 64) + f"\n  VEREDICTO  {a['veredicto']}\n")


def main():
    ap = argparse.ArgumentParser(description="Revisa el texto de una publicación de TECNOFIX.")
    ap.add_argument("entrada", nargs="?", default="-")
    ap.add_argument("--corte", type=int, default=CORTE)
    ap.add_argument("--claves", default="", help="frases de búsqueda separadas por comas")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raw = sys.stdin.read() if a.entrada == "-" else open(a.entrada, encoding="utf-8").read()
    r = analizar(raw, a.corte, a.claves.split(","))
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        mostrar(r)
    sys.exit(0 if r["veredicto"] == "LISTO" else 1)


if __name__ == "__main__":
    main()
