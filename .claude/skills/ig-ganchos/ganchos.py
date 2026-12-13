#!/usr/bin/env python3
"""
ganchos.py - puntúa el gancho de un reel en español (voseo) y reconoce qué
fórmula de ganchos.json usa.

Adaptado de hookscore.py de instagram-agent-skill (c) 2026 Jake Schincariol,
licencia MIT (ver LICENCIA_ORIGEN.txt). Las listas de palabras, los saludos,
los números hablados y las reglas de TECNOFIX son nuevos, para el español.

Qué es: cinco controles hechos solo con el texto, en esta máquina, sin red.
Miden cosas que comparten los ganchos que retienen: que se diga en unos
tres segundos, que tenga algo concreto (un equipo, un número, una marca), que
haya algo en juego, que lo importante esté adelante, y que le hable a alguien.

Qué NO es: un predictor de vistas. El original separaba bien un gancho real
de uno malo a propósito, y casi nada los aciertos de un creador de sus
fracasos. Sirve para descartar saludos, presentaciones, ganchos vacíos y
ganchos largos. Para elegir entre dos buenos, publicalos como reels de prueba
y mirá la retención a 3 s en Metricool (skill ig-auditoria).

Uso
  python3 ganchos.py ganchos.txt               # uno por línea, en ranking
  python3 ganchos.py --gancho "¿Tu Play 3 se apaga a los 20 minutos?"
  python3 ganchos.py ganchos.txt --json
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))

WORD_RE = re.compile(r"[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ$%°'’-]+")
NUMBER_RE = re.compile(
    r"\$\s?\d[\d.,]*"
    r"|\b\d[\d.,]*\s?(?:%|°c?|gb|tb|mah|w|hs?|horas?|min(?:utos)?|seg(?:undos)?|días?|semanas?|meses|años?)?",
    re.IGNORECASE)
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

NUMEROS_HABLADOS = {
    "cero", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve",
    "diez", "once", "doce", "quince", "veinte", "treinta", "cuarenta",
    "cincuenta", "cien", "ciento", "doscientos", "quinientos", "mil", "millón",
    "millones", "mitad", "doble", "triple", "docena",
}
PLATA = {"pesos", "dólares", "dolares", "lucas", "mangos", "plata", "precio",
         "caro", "cara", "barato", "barata", "gratis"}
# Equipos, piezas y marcas: en un taller, nombrar el equipo es lo concreto.
CONCRETOS = {
    "play", "ps1", "ps2", "ps3", "ps4", "ps5", "playstation", "xbox", "nintendo",
    "switch", "joystick", "joysticks", "dualsense", "joy-con", "palanca",
    "notebook", "notebooks", "compu", "pc", "netbook", "monitor", "impresora",
    "epson", "hp", "canon", "cartucho", "cabezal", "almohadillas", "disco",
    "ssd", "hdd", "memoria", "ram", "placa", "procesador", "gráfica", "cooler",
    "ventilador", "fuente", "batería", "cargador", "pantalla", "teclado",
    "mouse", "pasta", "térmica", "windows", "celular", "tablet", "router",
    "drift", "hall", "switches", "bios", "chip",
}
EN_JUEGO = {
    "no", "nunca", "nadie", "nada", "ojo", "cuidado", "error", "errores",
    "mal", "peor", "roto", "rota", "rompe", "rompió", "falla", "fallas",
    "apaga", "apagó", "apagaba", "apagás", "quema", "quemó", "calienta",
    "recalienta", "gasta", "gastó", "seca", "pierde", "perdiste", "perder",
    "cuesta", "costar", "costó", "problema", "peligro", "riesgo", "secreto",
    "verdad", "mentira", "solo", "sola", "solos", "sin", "antes", "hasta",
    "aunque", "pero", "todavía", "ya", "dejá", "pará", "lento", "lenta",
    "ruido", "suena", "traba", "trabado", "bloquea", "fantasma", "muere",
    "murió", "arruina", "tirar", "tirás", "nueva", "nuevo", "reemplazo",
    "en vez", "contra", "vs", "único", "única", "nunca", "todas", "todos",
}
SALUDOS_FLOJOS = [
    "hola", "buenas", "buen día", "buenos", "qué tal", "que tal", "bueno",
    "bien", "entonces", "hoy", "chicos", "gente", "amigos", "bienvenidos",
    "bienvenidas", "en este", "les voy", "les quiero", "te voy a", "te quiero",
    "quiero", "vamos a", "hay", "como", "un", "una", "el otro día",
    "este es", "esta es", "sabías que",
]
IMPERATIVOS = {
    "pará", "dejá", "mirá", "probá", "guardá", "fijate", "escuchá", "revisá",
    "limpiá", "cambiá", "apagá", "sacá", "no", "nunca", "evitá", "ojo",
    "cuidado", "antes", "si",
}
# Palabras con tilde final que no son verbos en vos.
NO_VOSEO = {"más", "después", "jamás", "atrás", "además", "detrás", "país",
            "inglés", "través", "quizás", "compás", "francés", "interés",
            "mes", "café", "también", "allá", "acá", "está", "así", "sí", "aquí",
            "ahí", "ningún", "algún", "según", "jamás"}

DEALBREAKERS = [
    (re.compile(r"(?i)^\W*(?:hola|buenas|buen d[ií]a|qu[eé] tal|bienvenid)"),
     "Saluda. Nadie entró al feed para que lo saluden."),
    (re.compile(r"(?i)\ben (?:este|el) (?:video|reel)\b|\bhoy (?:te|les) (?:voy|vamos|quiero)\b|"
                r"\bte voy a (?:mostrar|contar|enseñar|explicar)\b|\bles voy a\b"),
     "Presentación del video. Borrala y arrancá por lo importante."),
    (re.compile(r"(?i)\bno (?:scrollees|pases de largo|te vayas)\b|\bdej[aá] de scrollear\b"),
     "Pide atención ('no scrollees'). Pedirla demuestra que no te la ganaste."),
    (HASHTAG_RE, "Hashtag en el gancho. Van al final del texto, si van."),
    (EMOJI_RE, "Emoji en el gancho. En la placa de gancho hay lugar para palabras o para un emoji, no para los dos."),
]

CONTROLES = ["LARGO", "CONCRETO", "EN JUEGO", "ADELANTE", "A QUIÉN"]
PALABRAS_POR_SEG = 3.0   # la voz de TECNOFIX (Vihan) habla ~3,1 palabras por segundo


def clamp(n):
    return max(0.0, min(100.0, n))


def palabras(texto):
    t = re.sub(r"(?<=\d)[.,](?=\d)", "", texto.replace("¿", " ").replace("¡", " "))
    return WORD_RE.findall(t)


def bajas(texto):
    return [w.lower().strip("'’-") for w in palabras(texto)]


def nombres_propios(texto):
    w = palabras(texto)
    return {x for i, x in enumerate(w) if i and re.match(r"^[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}$", x)} | \
           {x for x in w if re.match(r"^[A-Z]{2,}\d*$|^[A-Z]+\d+$", x)}


def control_largo(texto):
    n = len(palabras(texto))
    seg = n / PALABRAS_POR_SEG
    chars = len(texto.strip())
    if 5 <= n <= 12:
        s = 100.0
    elif n < 5:
        s = clamp(100 - (5 - n) * 20)
    else:
        s = clamp(100 - (n - 12) * 11)
    if chars > 65:
        s -= 12
    return clamp(s), f"{n} palabras, {chars} caracteres, ~{seg:.1f} s hablado (ideal 5-12 palabras)"


def control_concreto(texto):
    nums = [n.strip() for n in NUMBER_RE.findall(texto) if n.strip()]
    low = bajas(texto)
    habl = [w for w in low if w in NUMEROS_HABLADOS or w in PLATA]
    equipos = sorted({w for w in low if w in CONCRETOS})
    propios = sorted(nombres_propios(texto) - {w for w in palabras(texto) if w.lower() in CONCRETOS})
    hits = len(nums) + len(habl) + len(equipos) + len(propios)
    s = 15.0 if hits == 0 else clamp(45 + hits * 25)
    encontrado = ", ".join((nums + habl + equipos + propios)[:4])
    return s, (f"{hits} dato(s) concreto(s)" + (f": {encontrado}" if encontrado
               else " - ni equipo, ni número, ni marca: nada que se pueda chequear"))


def control_en_juego(texto):
    low = bajas(texto)
    t = " ".join(low)
    marcas = sorted({w for w in low if w in EN_JUEGO} | {f for f in ("en vez",) if f in t})
    if re.search(r"\$\s?\d", texto):
        marcas.append("un precio")
    n = len(marcas)
    s = {0: 20.0, 1: 70.0}.get(n, 100.0)
    return clamp(s), (f"{n} marca(s) de tensión" + (f": {', '.join(marcas[:4])}" if marcas
                      else " - no hay nada en juego en esta frase"))


def control_adelante(texto):
    w = palabras(texto)
    if not w:
        return 0.0, "vacío"
    low = bajas(texto)
    inicio = " ".join(low[:3])
    castigo, flojo = 0, None
    for s in SALUDOS_FLOJOS:
        if inicio.startswith(s + " ") or inicio == s or low[0] == s:
            castigo, flojo = 30, s
            break
    carga = None
    for i, tok in enumerate(low):
        if (tok in EN_JUEGO or tok in NUMEROS_HABLADOS or tok in PLATA or tok in CONCRETOS
                or NUMBER_RE.fullmatch(w[i]) or (i and re.match(r"^[A-ZÁÉÍÓÚÑ]", w[i]))):
            carga = i
            break
    if carga is None:
        base, donde = 30.0, "ninguna palabra fuerte en toda la frase"
    elif carga <= 3:
        base, donde = 100.0, f"lo importante en la palabra {carga + 1}"
    elif carga <= 6:
        base, donde = 70.0, f"lo importante en la palabra {carga + 1}, se puede adelantar"
    else:
        base, donde = 40.0, f"lo importante en la palabra {carga + 1}, demasiado tarde"
    return clamp(base - castigo), donde + (f"; arranque flojo \"{flojo}\"" if flojo else "")


def control_a_quien(texto):
    low = bajas(texto)
    if re.search(r"\b(vos|tu|tus|te|ti)\b", " ".join(low)) or any(
            re.search(r"[áéí]s$", x) and x not in NO_VOSEO for x in low):
        return 100.0, "le habla al que mira (vos)"
    if low and low[0] in IMPERATIVOS:
        return 90.0, f"arranca con una orden (\"{low[0]}\")"
    if re.search(r"\b(yo|mi|mis|me|nosotros|nuestro|nuestra|nos|taller)\b", " ".join(low)):
        return 70.0, "primera persona, no nombra al que mira"
    return 35.0, "tercera persona, no le habla a nadie"


def formulas():
    ruta = os.path.join(AQUI, "ganchos.json")
    d = json.load(open(ruta, encoding="utf-8"))
    por_id = {h["id"]: h for h in d["ganchos"]}
    return [por_id[i] for i in d["orden_clasificacion"]]


def clasificar(texto, fs=None):
    t = unicodedata.normalize("NFC", texto.strip())
    for h in fs or formulas():
        if re.search(h["match"], t, re.I):
            return h["id"], h["nombre"]
    return None, None


def puntuar(texto):
    r = {"LARGO": control_largo(texto), "CONCRETO": control_concreto(texto),
         "EN JUEGO": control_en_juego(texto), "ADELANTE": control_adelante(texto),
         "A QUIÉN": control_a_quien(texto)}
    banderas = [m for p, m in DEALBREAKERS if p.search(texto)]
    notas = [r[c][0] for c in CONTROLES]
    total = clamp(statistics.mean(notas) * 0.6 + min(notas) * 0.4 - len(banderas) * 15)
    veredicto = "FUERTE" if total >= 70 and min(notas) >= 55 and not banderas else (
        "ZAFA" if total >= 50 else "FLOJO")
    return r, total, veredicto, banderas


def barra(s, ancho=24):
    k = round(s / 100 * ancho)
    return "#" * k + "." * (ancho - k)


def main():
    ap = argparse.ArgumentParser(description="Puntúa ganchos de reels en español.")
    ap.add_argument("entrada", nargs="?", default="-", help="archivo con un gancho por línea, o -")
    ap.add_argument("--gancho", help="un solo gancho")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.gancho:
        lineas = [a.gancho]
    else:
        raw = sys.stdin.read() if a.entrada == "-" else open(a.entrada, encoding="utf-8").read()
        lineas = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lineas:
        print("no hay nada para puntuar", file=sys.stderr)
        sys.exit(2)
    fs = formulas()
    filas = []
    for l in lineas:
        r, total, v, b = puntuar(l)
        fid, fnom = clasificar(l, fs)
        filas.append({"gancho": l, "puntaje": round(total, 1), "veredicto": v,
                      "formula": {"id": fid, "nombre": fnom},
                      "controles": {k: {"puntaje": round(x[0], 1), "detalle": x[1]} for k, x in r.items()},
                      "mas_debil": min(CONTROLES, key=lambda c: r[c][0]), "banderas": b})
    if a.json:
        print(json.dumps(filas if len(filas) > 1 else filas[0], ensure_ascii=False, indent=2))
    elif len(filas) == 1:
        f = filas[0]
        print(f"\nPUNTAJE DEL GANCHO\n{'=' * 64}\n  \"{f['gancho']}\"")
        print(f"  fórmula: " + (f"#{f['formula']['id']} {f['formula']['nombre']}" if f["formula"]["id"] else "ninguna reconocida") + "\n")
        for c in CONTROLES:
            x = f["controles"][c]
            print(f"  {c:<10} {barra(x['puntaje'])} {x['puntaje']:5.1f}\n  {'':<10} {x['detalle']}")
        print(f"{'-' * 64}\n  {'TOTAL':<10} {barra(f['puntaje'])} {f['puntaje']:5.1f}   {f['veredicto']}")
        for b in f["banderas"]:
            print(f"\n  DESCALIFICA  {b}")
        if f["veredicto"] != "FUERTE":
            print(f"\n  Lo más flojo: {f['mas_debil']}. Arreglá eso y volvé a correrlo.")
        print()
    else:
        print(f"\nRANKING DE GANCHOS\n{'=' * 78}")
        for i, f in enumerate(sorted(filas, key=lambda x: -x["puntaje"]), 1):
            g = f["gancho"] if len(f["gancho"]) <= 60 else f["gancho"][:57] + "..."
            fo = f"#{f['formula']['id']} {f['formula']['nombre']}" if f["formula"]["id"] else "sin fórmula"
            print(f"{'->' if i == 1 else '  '} {f['puntaje']:5.1f} {f['veredicto']:<7} {g}")
            print(f"        {fo} · lo más flojo: {f['mas_debil']} ({f['controles'][f['mas_debil']]['puntaje']:.0f})")
            for b in f["banderas"]:
                print(f"        descalifica: {b}")
        print("\nEl texto solo no decide cuál gana: probá los dos mejores como reels de prueba.\n"
              "Si el mejor está debajo de 50, ninguno de estos es el gancho todavía.\n")
    sys.exit(0 if max(f["puntaje"] for f in filas) >= 70 else 1)


if __name__ == "__main__":
    main()
