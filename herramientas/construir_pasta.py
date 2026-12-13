"""Genera index.html (HyperFrames) del explicativo de la pasta térmica, 1080x1920.
Uso: python construir_pasta.py tiempos.json proyecto/index.html"""
import json, re, sys

tiempos = json.load(open(sys.argv[1], encoding="utf-8"))
DUR = tiempos["duracion"]
FR = tiempos["frases"]

TINTA, TINTA2, CARD, NARANJA, MARFIL, SUAVE = "#142C3A", "#0F2230", "#1C3A4C", "#F08A25", "#F7F4ED", "#B7C3C9"
ROJO, VERDE, AIRE, PASTA, SECA = "#E5483B", "#3FBF7F", "#7FD0FF", "#BFC4CA", "#8E8170"


def w(frase, palabra, n=1):
    """Tiempo (s) de la n-ésima palabra que empieza así en la frase (1-based)."""
    k = 0
    for p in FR[frase - 1]["palabras"]:
        if re.sub(r"[^\wáéíóúñü]", "", p["w"].lower()).startswith(palabra.lower()):
            k += 1
            if k == n:
                return p["t"]
    raise KeyError((frase, palabra))


T = {  # momentos clave
    "apaga": w(1, "apaga"), "culpa": w(1, "culpa"), "pasta1": w(1, "pasta"),
    "adentro": w(2, "adentro"), "procesador": w(2, "procesador"), "calor2": w(2, "calor"), "disipador": w(2, "disipador"),
    "sacarlo": w(2, "sacarlo"), "cerca": w(3, "cerca"), "superficies": w(3, "superficies"), "huequitos": w(3, "huequitos"),
    "aire": w(3, "aire"), "nodeja": w(3, "no"), "pasta4": w(4, "pasta"), "rellena": w(4, "rellena"), "pase": w(4, "pase"),
    "trabas": w(4, "trabas"), "seca": w(5, "seca"), "cuartea": w(5, "cuartea"), "vuelven": w(5, "vuelven"),
    "calor5": w(5, "calor"), "chip5": w(5, "chip"), "ventilador": w(5, "ventilador"), "lento": w(5, "lento"),
    "apaga5": w(5, "apaga"), "asi": w(6, "así"), "reseca": w(6, "reseca"), "veinte": w(6, "veinte"),
    "solucion": w(7, "la"), "limpiar": w(7, "limpiar"), "poner": w(7, "poner"), "nueva": w(7, "nueva"),
    "si": w(8, "si"), "escribinos": w(8, "escribinos"), "revisamos": w(8, "revisamos"),
}
S2 = FR[1]["inicio"] - 0.1
S3 = FR[2]["inicio"]
S6 = FR[5]["inicio"] - 0.12
S7 = FR[6]["inicio"] - 0.12
S8 = FR[7]["inicio"] - 0.12

# ---------- bordes rugosos de la vista ampliada (deterministas) ----------
semilla = [7]


def rnd():
    semilla[0] = (semilla[0] * 1103515245 + 12345) % 2147483648
    return semilla[0] / 2147483648


xs = list(range(-20, 841, 20))
metal = [round(340 + 26 * (rnd() - 0.5) * 2 + (34 if x in (160, 480, 700) else 0), 1) for x in xs]
chip = [round(462 + 26 * (rnd() - 0.5) * 2 - (40 if x in (160, 480, 700) else 0), 1) for x in xs]
pts_m = " ".join(f"{x},{y}" for x, y in zip(xs, metal))
pts_c = " ".join(f"{x},{y}" for x, y in zip(xs, chip))
poly_metal = f"0,-10 {pts_m} 820,-10"
poly_chip = f"{pts_c} 820,820 -20,820"
poly_hueco = pts_m + " " + " ".join(f"{x},{y}" for x, y in reversed(list(zip(xs, chip))))
mitad = {x: (m + c) / 2 for x, m, c in zip(xs, metal, chip)}
grietas = []
for x0 in (110, 300, 430, 560, 690):
    p = [f"{x0},{mitad[x0 // 20 * 20] - 22}"]
    for k in range(1, 5):
        xx = x0 + k * 14 * (1 if k % 2 else -1) + 6
        yy = mitad[min(max(x0 // 20 * 20, 0), 800)] - 22 + k * 11
        p.append(f"{xx},{yy}")
    grietas.append(" ".join(p))
burbujas = [(x, mitad[x]) for x in (80, 240, 380, 540, 620, 760)]

# ---------- subtítulos por grupos ----------
grupos = []
for i, f in enumerate(FR[:7]):
    actual = []
    for p in f["palabras"]:
        actual.append(p)
        largo = sum(len(q["w"]) + 1 for q in actual)
        if largo >= 26 or (re.search(r"[,.:?!…]$", p["w"]) and largo >= 12):
            grupos.append((i, actual)); actual = []
    if actual:
        grupos.append((i, actual))
subs = []
for k, (i, ps) in enumerate(grupos):
    ini = max(0, ps[0]["t"] - 0.08)
    sig = grupos[k + 1][1][0]["t"] - 0.08 if k + 1 < len(grupos) else None
    fin = ps[-1]["t"] + 0.7
    if sig is not None and sig - fin < 0.6:
        fin = sig
    fin = min(fin, S8)
    subs.append((ini, fin, ps))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


subs_html, subs_js = [], []
for k, (ini, fin, ps) in enumerate(subs):
    spans = " ".join(f'<span id="w{k}_{j}">{esc(p["w"])}</span>' for j, p in enumerate(ps))
    subs_html.append(f'<div id="sub{k}" class="clip sub" data-start="{ini:.2f}" data-duration="{fin - ini:.2f}" data-track-index="5">'
                     f'<div class="subin">{spans}</div></div>')
    for j, p in enumerate(ps):
        subs_js.append(f'tl.set("#w{k}_{j}",{{color:"{NARANJA}"}},{p["t"]:.2f});')
        nxt = ps[j + 1]["t"] if j + 1 < len(ps) else fin
        subs_js.append(f'tl.set("#w{k}_{j}",{{color:"{MARFIL}"}},{nxt - 0.01:.2f});')

# ---------- efectos ----------
sfx = [("whoosh", S2, 0.30), ("whoosh", T["cerca"] - 0.2, 0.30), ("pop", T["procesador"], 0.35), ("pop", T["disipador"] + 0.25, 0.35),
       ("pop", T["aire"], 0.35), ("pop", T["pasta4"], 0.30), ("ding", T["trabas"], 0.22), ("crack", T["cuartea"], 0.40),
       ("ventilador", T["ventilador"] - 0.1, 0.45), ("apagado", T["apaga5"], 0.35), ("whoosh", S6, 0.30), ("pop", T["reseca"], 0.30),
       ("whoosh", S7, 0.25), ("ding", T["nueva"] - 0.25, 0.22), ("whoosh", T["nueva"] + 0.3, 0.25), ("pop", T["nueva"] + 0.6, 0.30), ("whoosh", S8, 0.30), ("pop", T["escribinos"], 0.35),
       ("apagado", T["apaga"], 0.18)]
sfx_html = "\n".join(f'<audio id="sfx{k}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-volume="{v}" data-track-index="{8 + k % 3}"></audio>'
                     for k, (n, t, v) in enumerate(sfx))

# ---------- flechas de calor ----------
def chevron(id_, x, y, color=NARANJA, s=1.0):
    return (f'<g id="{id_}" opacity="0"><path d="M{x - 26 * s},{y + 16 * s} L{x},{y - 10 * s} L{x + 26 * s},{y + 16 * s}" '
            f'fill="none" stroke="{color}" stroke-width="{11 * s}" stroke-linecap="round" stroke-linejoin="round"/></g>')


flechas_diag = "".join(chevron(f"fd{c}_{r}", x, 0) for c, x in enumerate((470, 540, 610)) for r in range(3))
flechas_micro = "".join(chevron(f"fm{c}_{r}", x, 0, s=1.3) for c, x in enumerate((220, 400, 590)) for r in range(2))
aletas = "".join(f'<rect x="{312 + i * 52}" y="190" width="26" height="290" rx="5" fill="#B5BFC8"/>' for i in range(9))
aspas = "".join(f'<path d="M540,110 C{540 + 20},{110 - 30} {540 + 55},{110 - 60} {540 + 10},{110 - 78} Z" fill="{SUAVE}" transform="rotate({a} 540 110)"/>' for a in range(0, 360, 72))
grietas_svg = "".join(f'<polyline class="grieta" points="{g}" fill="none" stroke="#3A2F25" stroke-width="6" stroke-linecap="round" stroke-dasharray="1000" stroke-dashoffset="1000"/>' for g in grietas)
burbujas_svg = "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="13" fill="{AIRE}" opacity="0.85"/>' for x, y in burbujas)

html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family: "Space Grotesk"; src: url("assets/fonts/SpaceGrotesk-400.ttf") format("truetype"); font-weight: 400; }}
@font-face {{ font-family: "Space Grotesk"; src: url("assets/fonts/SpaceGrotesk-500.ttf") format("truetype"); font-weight: 500; }}
@font-face {{ font-family: "Space Grotesk"; src: url("assets/fonts/SpaceGrotesk-700.ttf") format("truetype"); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {TINTA}; }}
body {{ font-family: "Space Grotesk", sans-serif; color: {MARFIL}; }}
#root {{ position: absolute; inset: 0; }}
#fondo {{ position: absolute; inset: 0; overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #1B3A4C 0%, {TINTA} 55%, {TINTA2} 100%); }}
#reja {{ position: absolute; left: -120px; top: -120px; width: 1320px; height: 2160px; opacity: 0.18;
  background-image: linear-gradient({SUAVE}33 2px, transparent 2px), linear-gradient(90deg, {SUAVE}33 2px, transparent 2px); background-size: 60px 60px; }}
#cabecera {{ position: absolute; left: 0; right: 0; top: 150px; display: flex; justify-content: center; }}
.pildora {{ display: flex; align-items: center; gap: 14px; background: {CARD}; border: 2px solid {SUAVE}55; border-radius: 40px; padding: 14px 30px;
  font-weight: 500; font-size: 32px; letter-spacing: 0.08em; }}
.punto {{ width: 16px; height: 16px; border-radius: 50%; background: {NARANJA}; }}
.titulo {{ position: absolute; left: 90px; right: 90px; text-align: center; font-weight: 700; line-height: 1.02; letter-spacing: -0.02em; }}
.naranja {{ color: {NARANJA}; }}
svg {{ position: absolute; overflow: visible; }}
#escenario {{ left: 40px; top: 380px; width: 1080px; height: 960px; }}
#lupa {{ position: absolute; left: 200px; top: 430px; width: 760px; height: 760px; border-radius: 50%; overflow: hidden; background: {TINTA2};
  box-shadow: 0 0 0 10px {MARFIL}, 0 40px 80px rgba(0,0,0,0.5); opacity: 0; }}
#lupa svg {{ left: 0; top: 0; width: 760px; height: 760px; overflow: hidden; }}
.etq {{ font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 36px; letter-spacing: 0.06em; }}
#fondo7 {{ position: absolute; inset: 0; background: {TINTA}; }}
#marco, .marco {{ position: absolute; left: 165px; top: 340px; width: 750px; height: 1000px; border-radius: 28px; overflow: hidden; border: 8px solid {MARFIL};
  box-shadow: 0 40px 90px rgba(0,0,0,0.55); background: #000; }}
#marco img, .marco img {{ width: 100%; height: 100%; object-fit: contain; display: block; }}
.sello {{ position: absolute; left: 50%; padding: 16px 34px; border-radius: 18px; font-weight: 700; font-size: 44px; white-space: nowrap; }}
.sub {{ position: absolute; left: 60px; right: 60px; top: 1400px; text-align: center; }}
.subin {{ display: inline-block; font-weight: 700; font-size: 66px; line-height: 1.12; text-shadow: 0 4px 18px rgba(0,0,0,0.6); }}
.subin span {{ color: {MARFIL}; }}
#cta-tit {{ top: 300px; font-size: 104px; }}
.boton {{ position: absolute; left: 50%; top: 1420px; background: {NARANJA}; color: {TINTA}; font-weight: 700; font-size: 58px; padding: 26px 54px; border-radius: 60px; white-space: nowrap; }}
#cta-user {{ position: absolute; left: 0; right: 0; top: 1570px; text-align: center; font-weight: 500; font-size: 44px; color: {SUAVE}; }}
.fx {{ position: absolute; left: 150px; top: 480px; width: 760px; height: 950px; object-fit: contain; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.2f}" data-width="1080" data-height="1920">
  <div id="fondo"><div id="reja"></div></div>

  <!-- 1 · gancho -->
  <div id="s1" class="clip" data-start="0" data-duration="{S2:.2f}" data-track-index="1">
    <div id="t1" class="titulo" style="top:370px;font-size:132px">¿SE APAGA<br><span class="naranja">SOLA?</span></div>
    <div id="t2" class="titulo" style="top:370px;font-size:104px;opacity:0">La culpa:<br><span id="t2b" class="naranja" style="opacity:0">la pasta térmica</span></div>
    <svg id="consola" viewBox="0 0 1080 700" style="left:0;top:700px;width:1080px;height:700px">
      <g id="ondas">
        <path id="o1" d="M380,250 q30,-40 0,-80 q-30,-40 0,-80" fill="none" stroke="{NARANJA}" stroke-width="12" stroke-linecap="round" opacity="0"/>
        <path id="o2" d="M540,240 q30,-40 0,-80 q-30,-40 0,-80" fill="none" stroke="{NARANJA}" stroke-width="12" stroke-linecap="round" opacity="0"/>
        <path id="o3" d="M700,250 q30,-40 0,-80 q-30,-40 0,-80" fill="none" stroke="{NARANJA}" stroke-width="12" stroke-linecap="round" opacity="0"/>
      </g>
      <g id="caja">
        <rect x="220" y="290" width="640" height="190" rx="34" fill="{CARD}" stroke="{MARFIL}" stroke-width="6"/>
        <rect x="260" y="330" width="380" height="16" rx="8" fill="{SUAVE}" opacity="0.35"/>
        <rect x="260" y="364" width="300" height="16" rx="8" fill="{SUAVE}" opacity="0.25"/>
        <circle id="led" cx="800" cy="430" r="16" fill="{VERDE}"/>
        <rect x="270" y="480" width="70" height="22" rx="6" fill="{CARD}" stroke="{MARFIL}" stroke-width="4"/>
        <rect x="740" y="480" width="70" height="22" rx="6" fill="{CARD}" stroke="{MARFIL}" stroke-width="4"/>
      </g>
      <g id="tubo" opacity="0">
        <rect x="300" y="300" width="380" height="120" rx="26" fill="{MARFIL}"/>
        <rect x="300" y="300" width="70" height="120" rx="14" fill="{SUAVE}"/>
        <path d="M680,330 L760,345 L760,375 L680,390 Z" fill="{SUAVE}"/>
        <text x="500" y="378" text-anchor="middle" class="etq" fill="{TINTA}" font-size="40">PASTA</text>
        <ellipse id="gota" cx="800" cy="360" rx="0" ry="0" fill="{PASTA}"/>
      </g>
    </svg>
  </div>

  <!-- termómetro, de 0 al cierre -->
  <svg id="termo" class="clip" data-start="0" data-duration="{S8:.2f}" data-track-index="2" viewBox="0 0 140 620" style="left:40px;top:600px;width:140px;height:620px">
    <text x="70" y="40" text-anchor="middle" class="etq" fill="{SUAVE}" font-size="34">°C</text>
    <rect x="48" y="70" width="44" height="440" rx="22" fill="{TINTA2}" stroke="{SUAVE}" stroke-width="4"/>
    <rect id="mercurio" x="58" y="470" width="24" height="40" rx="12" fill="{NARANJA}"/>
    <circle id="bulbo" cx="70" cy="545" r="44" fill="{NARANJA}" stroke="{SUAVE}" stroke-width="4"/>
  </svg>

  <!-- 2-5 · diagrama que crece -->
  <div id="diag" class="clip" data-start="{S2:.2f}" data-duration="{S8 - S2:.2f}" data-track-index="1">
    <svg id="escenario" viewBox="0 0 1080 960">
      <g id="placa" opacity="0">
        <rect x="170" y="760" width="800" height="56" rx="10" fill="#2F6B4E"/>
        <rect x="190" y="782" width="220" height="6" rx="3" fill="#5FAF83"/><rect x="700" y="782" width="250" height="6" rx="3" fill="#5FAF83"/>
      </g>
      <g id="chip" opacity="0">
        <rect x="330" y="650" width="420" height="110" rx="12" fill="#23272D"/>
        <rect x="420" y="612" width="240" height="40" rx="6" fill="#A9B3BC"/>
        <rect id="brillo" x="420" y="612" width="240" height="40" rx="6" fill="{ROJO}" opacity="0"/>
      </g>
      <rect id="pastad" x="420" y="590" width="240" height="22" fill="{PASTA}" opacity="0"/>
      <g id="disip-mov"><g id="disip" opacity="0">
        <rect x="300" y="470" width="480" height="120" rx="8" fill="#C9D1D8"/>
        {aletas}
      </g></g>
      <g id="flechasd">{flechas_diag}</g>
      <g id="vent" opacity="0">
        <circle cx="540" cy="110" r="92" fill="{CARD}" stroke="{SUAVE}" stroke-width="6"/>
        <g id="aspas">{aspas}</g>
        <circle cx="540" cy="110" r="16" fill="{MARFIL}"/>
      </g>
      <g id="lbl-proc" opacity="0"><text x="540" y="722" text-anchor="middle" class="etq" fill="{MARFIL}" font-size="34">PROCESADOR</text></g>
      <g id="lbl-dis" opacity="0"><text x="540" y="545" text-anchor="middle" class="etq" fill="{TINTA}" font-size="38">DISIPADOR</text></g>
      <g id="lbl-vent" opacity="0"><text x="660" y="90" class="etq" fill="{NARANJA}" font-size="34">¡A FONDO!</text></g>
      <g id="lento" opacity="0"><rect x="700" y="230" width="300" height="84" rx="20" fill="{NARANJA}"/>
        <text x="850" y="286" text-anchor="middle" class="etq" fill="{TINTA}" font-size="44">LENTO</text></g>
      <g id="apag" opacity="0">
        <rect x="-80" y="-420" width="1240" height="1960" fill="#000" opacity="0.85"/>
        <circle cx="540" cy="470" r="150" fill="none" stroke="{ROJO}" stroke-width="22"/>
        <rect x="529" y="280" width="22" height="170" rx="11" fill="{ROJO}"/>
        <text x="540" y="720" text-anchor="middle" class="etq" fill="{MARFIL}" font-size="64">SE APAGA</text>
      </g>
    </svg>
    <div id="lupa">
      <svg viewBox="0 0 800 800">
        <defs><clipPath id="clipPasta"><rect id="rPasta" x="-20" y="0" width="0" height="800"/></clipPath>
          <clipPath id="clipNueva"><rect id="rNueva" x="-20" y="0" width="0" height="800"/></clipPath></defs>
        <polygon points="{poly_metal}" fill="#C9D1D8"/>
        <polygon points="{poly_chip}" fill="#A9B3BC"/>
        <rect id="chipRojo" x="-20" y="380" width="860" height="440" fill="{ROJO}" opacity="0"/>
        <polygon points="{poly_chip}" fill="#A9B3BC" opacity="0.55"/>
        <text x="400" y="190" text-anchor="middle" class="etq" fill="{TINTA}" font-size="44">DISIPADOR</text>
        <text x="400" y="700" text-anchor="middle" class="etq" fill="{TINTA}" font-size="44">CHIP</text>
        <polyline id="bordeM" points="{pts_m}" fill="none" stroke="{NARANJA}" stroke-width="7" opacity="0"/>
        <polyline id="bordeC" points="{pts_c}" fill="none" stroke="{NARANJA}" stroke-width="7" opacity="0"/>
        <polygon id="aire" points="{poly_hueco}" fill="{AIRE}" opacity="0"/>
        <g id="pastaVieja" clip-path="url(#clipPasta)"><polygon id="pastaPoly" points="{poly_hueco}" fill="{PASTA}"/>
          <g id="grietas">{grietas_svg}</g><g id="burbujas" opacity="0">{burbujas_svg}</g></g>
        <g id="pastaNueva" clip-path="url(#clipNueva)"><polygon points="{poly_hueco}" fill="{PASTA}"/></g>
        <g id="lbl-aire" opacity="0"><rect x="560" y="300" width="190" height="64" rx="16" fill="{TINTA}"/>
          <text x="655" y="345" text-anchor="middle" class="etq" fill="{AIRE}" font-size="38">AIRE</text></g>
        <g id="lbl-pasta" opacity="0"><rect x="215" y="230" width="370" height="64" rx="16" fill="{TINTA}"/>
          <text x="400" y="275" text-anchor="middle" class="etq" fill="{MARFIL}" font-size="36">PASTA TÉRMICA</text></g>
        <g id="flechasm">{flechas_micro}</g>
        <g id="cruz" opacity="0"><circle cx="400" cy="560" r="70" fill="{ROJO}"/>
          <path d="M370,530 L430,590 M430,530 L370,590" stroke="{MARFIL}" stroke-width="14" stroke-linecap="round"/></g>
        <g id="tilde" opacity="0"><circle cx="620" cy="175" r="66" fill="{VERDE}"/>
          <path d="M588,177 L612,201 L655,153" fill="none" stroke="{MARFIL}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>
        <g id="trapo" opacity="0"><g transform="rotate(-10 -110 400)"><path d="M-215,330 Q-160,312 -100,326 Q-40,318 -10,340 Q4,400 -8,462 Q-60,480 -110,470 Q-170,484 -212,466 Q-228,400 -215,330 Z" fill="{MARFIL}" stroke="{SUAVE}" stroke-width="5"/><path d="M-180,350 Q-170,400 -184,452 M-120,342 Q-108,400 -124,460 M-60,346 Q-50,400 -62,456" fill="none" stroke="{SUAVE}" stroke-width="5" stroke-linecap="round"/><path d="M-212,440 Q-120,450 -10,436" fill="none" stroke="{SECA}" stroke-width="10" stroke-linecap="round" opacity="0.8"/></g></g>
      </svg>
    </div>
  </div>

  <!-- 6 · caso real -->
  <div id="s6" class="clip" data-start="{S6:.2f}" data-duration="{S7 - S6:.2f}" data-track-index="3">
    <div id="marco" class="marco"><img src="assets/pasta_reseca.jpg" alt="Pasta térmica reseca de una PlayStation 3" /></div>
    <div id="sello1" class="sello" style="top:300px;background:{NARANJA};color:{TINTA};opacity:0">PLAY 3 · PASTA RESECA</div>
    <div id="sello2" class="sello" style="top:1260px;background:{ROJO};color:{MARFIL};opacity:0">Se apagaba a los 20 min</div>
  </div>

  <!-- 7b · resultado real -->
  <div id="s7f" class="clip" data-start="{T['nueva'] + 0.3:.2f}" data-duration="{S8 - T['nueva'] - 0.3:.2f}" data-track-index="3">
    <div id="fondo7"></div>
    <div id="marco2" class="marco"><img src="assets/pasta_nueva.jpg" alt="Pasta térmica nueva en una PlayStation 3" /></div>
    <div id="sello3" class="sello" style="top:300px;background:{VERDE};color:{TINTA};opacity:0">PLAY 3 · PASTA NUEVA ✓</div>
  </div>

  <!-- 8 · cierre -->
  <div id="s8" class="clip" data-start="{S8:.2f}" data-duration="{DUR - S8:.2f}" data-track-index="1">
    <div id="cta-tit" class="titulo">¿Tu equipo<br><span class="naranja">calienta de más?</span></div>
    <div id="cta-btn" class="boton" style="opacity:0">Escribinos por WhatsApp</div>
    <div id="cta-user" style="opacity:0">@tecno_fixva · TECNOFIX · Villa Ángela</div>
  </div>
  <video id="fx1" class="clip fx" src="assets/fixie_senala.webm" muted playsinline data-start="{S8 + 0.1:.2f}" data-duration="2.80" data-track-index="4"></video>
  <video id="fx2" class="clip fx" src="assets/fixie_pulgar.webm" muted playsinline data-start="{S8 + 2.9:.2f}" data-duration="{DUR - S8 - 2.9:.2f}" data-track-index="4"></video>

  <div id="cabecera"><div class="pildora"><div class="punto"></div>TECNOFIX EXPLICA</div></div>

  {"".join(subs_html)}

  <audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-volume="1" data-track-index="7"></audio>
  {sfx_html}
</div>
<script>
const T = {json.dumps({k: round(v, 3) for k, v in T.items()})};
const tl = gsap.timeline({{ paused: true }});
const E = "power3.out";
// fondo que se mueve despacio
tl.fromTo("#reja", {{ x: 0, y: 0 }}, {{ x: 60, y: 120, duration: {DUR:.2f}, ease: "none" }}, 0);
// 1 · gancho
tl.fromTo("#t1", {{ scale: 1.08 }}, {{ scale: 1, duration: 0.5, ease: E }}, 0);
for (let k = 0; k < 6; k++) {{
  ["#o1", "#o2", "#o3"].forEach((o, j) => {{
    const t0 = 0.3 + k * 0.7 + j * 0.2;
    tl.fromTo(o, {{ y: 30, opacity: 0 }}, {{ y: -40, opacity: 1, duration: 0.35, ease: "sine.out" }}, t0)
      .to(o, {{ y: -90, opacity: 0, duration: 0.35, ease: "sine.in" }}, t0 + 0.35);
  }});
}}
tl.to("#led", {{ attr: {{ fill: "{ROJO}" }}, duration: 0.1 }}, T.apaga);
tl.fromTo("#caja", {{ x: 0 }}, {{ x: -10, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }}, T.apaga);
tl.to("#t1", {{ opacity: 0, y: -60, duration: 0.35, ease: "power2.in" }}, T.culpa - 0.4);
tl.fromTo("#t2", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: E }}, T.culpa - 0.1);
tl.fromTo("#t2b", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, T.pasta1);
tl.to("#caja", {{ opacity: 0, y: 80, duration: 0.4 }}, T.pasta1 - 0.6);
tl.to("#ondas", {{ opacity: 0, duration: 0.3 }}, T.pasta1 - 0.6);
tl.fromTo("#tubo", {{ opacity: 0, x: -200 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: E }}, T.pasta1 - 0.3);
tl.to("#gota", {{ attr: {{ rx: 46, ry: 34 }}, duration: 0.5, ease: "back.out(2)" }}, T.pasta1 + 0.3);
// termómetro
function temp(n, t, col, d = 0.8) {{
  const h = 40 + n * 400;
  tl.to("#mercurio", {{ attr: {{ y: 510 - h, height: h, fill: col }}, duration: d, ease: "power2.inOut" }}, t);
  tl.to("#bulbo", {{ attr: {{ fill: col }}, duration: d }}, t);
}}
temp(0.82, 0.5, "{ROJO}", 2.0);
temp(0.45, T.adentro, "{NARANJA}");
temp(0.70, T.calor2, "{ROJO}");
temp(0.45, T.sacarlo, "{NARANJA}");
temp(0.80, T.nodeja, "{ROJO}");
temp(0.30, T.pase, "{VERDE}");
temp(0.95, T.calor5, "{ROJO}", 1.2);
temp(0.25, T.nueva - 0.3, "{VERDE}", 0.6);
// 2 · diagrama
tl.fromTo("#placa", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: E }}, T.adentro - 0.1);
tl.fromTo("#chip", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: E }}, T.procesador - 0.1);
tl.to("#lbl-proc", {{ opacity: 1, duration: 0.3 }}, T.procesador + 0.2);
tl.fromTo("#brillo", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, T.calor2 - 0.1);
tl.to("#pastad", {{ opacity: 1, duration: 0.3 }}, T.disipador - 0.3);
tl.fromTo("#disip-mov", {{ y: -520 }}, {{ y: 0, duration: 0.6, ease: "bounce.out" }}, T.disipador - 0.25);
tl.to("#disip", {{ opacity: 1, duration: 0.2 }}, T.disipador - 0.25);
tl.to("#lbl-dis", {{ opacity: 1, duration: 0.3 }}, T.disipador + 0.4);
function subir(sel, desde, hasta, t, d) {{
  tl.fromTo(sel, {{ y: desde, opacity: 0 }}, {{ y: hasta, opacity: 1, duration: d * 0.5, ease: "none" }}, t)
    .to(sel, {{ y: hasta - (desde - hasta) * 0.6, opacity: 0, duration: d * 0.5, ease: "none" }}, t + d * 0.5);
}}
for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) {{
  subir(`#fd${{c}}_${{r}}`, 600, 400, T.calor2 + 0.15 + r * 0.25 + c * 0.08, 0.9);
  subir(`#fd${{c}}_${{r}}`, 580, 250, T.sacarlo - 0.4 + r * 0.3 + c * 0.1, 1.2);
}}
// 3 · lupa
tl.to(["#placa", "#chip", "#disip", "#pastad"], {{ opacity: 0.22, duration: 0.4 }}, T.cerca - 0.2);
tl.to(["#lbl-proc", "#lbl-dis"], {{ opacity: 0, duration: 0.3 }}, T.cerca - 0.2);
tl.fromTo("#lupa", {{ opacity: 0, scale: 0.06, transformOrigin: "50% 71%" }}, {{ opacity: 1, scale: 1, duration: 0.8, ease: "power3.inOut" }}, T.cerca - 0.3);
tl.fromTo(["#bordeM", "#bordeC"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, yoyo: true, repeat: 3 }}, T.superficies);
tl.fromTo("#aire", {{ opacity: 0 }}, {{ opacity: 0.8, duration: 0.5 }}, T.huequitos);
tl.fromTo("#lbl-aire", {{ opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, T.aire - 0.05);
for (let c = 0; c < 3; c++) for (let r = 0; r < 2; r++) {{
  const t0 = T.nodeja - 1.0 + r * 0.45 + c * 0.12;
  tl.fromTo(`#fm${{c}}_${{r}}`, {{ y: 780, opacity: 0 }}, {{ y: 520, opacity: 1, duration: 0.5, ease: "power1.out" }}, t0)
    .to(`#fm${{c}}_${{r}}`, {{ y: 545, opacity: 0, duration: 0.35, ease: "power1.in" }}, t0 + 0.5);
}}
tl.fromTo("#cruz", {{ opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, T.nodeja);
tl.to("#cruz", {{ opacity: 0, duration: 0.3 }}, T.pasta4 - 0.3);
// 4 · pasta que rellena
tl.to("#lbl-aire", {{ opacity: 0, duration: 0.3 }}, T.rellena - 0.2);
tl.to("#rPasta", {{ attr: {{ width: 860 }}, duration: 1.1, ease: "power1.inOut" }}, T.rellena - 0.1);
tl.to("#aire", {{ opacity: 0, duration: 0.6 }}, T.rellena + 0.5);
tl.fromTo("#lbl-pasta", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, T.pasta4);
tl.to("#lbl-pasta", {{ opacity: 0, duration: 0.3 }}, T.pase - 0.3);
for (let c = 0; c < 3; c++) for (let r = 0; r < 2; r++) {{
  const t0 = T.pase - 0.2 + r * 0.45 + c * 0.12;
  tl.fromTo(`#fm${{c}}_${{r}}`, {{ y: 780, opacity: 0 }}, {{ y: 400, opacity: 1, duration: 0.55, ease: "none" }}, t0)
    .to(`#fm${{c}}_${{r}}`, {{ y: 60, opacity: 0, duration: 0.55, ease: "none" }}, t0 + 0.55);
}}
tl.fromTo("#tilde", {{ opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, T.trabas - 0.1);
tl.to("#tilde", {{ opacity: 0, duration: 0.3 }}, T.seca - 0.4);
// 5 · se seca
tl.to("#pastaPoly", {{ attr: {{ fill: "{SECA}" }}, duration: 0.8 }}, T.seca - 0.1);
tl.to(".grieta", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.5, stagger: 0.08, ease: "power2.out" }}, T.cuartea - 0.05);
tl.fromTo("#burbujas", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, T.vuelven);
for (let c = 0; c < 3; c++) {{
  const t0 = T.calor5 - 0.2 + c * 0.12;
  tl.fromTo(`#fm${{c}}_0`, {{ y: 780, opacity: 0 }}, {{ y: 520, opacity: 1, duration: 0.5 }}, t0).to(`#fm${{c}}_0`, {{ opacity: 0, duration: 0.3 }}, t0 + 0.5);
}}
tl.fromTo("#chipRojo", {{ opacity: 0 }}, {{ opacity: 0.55, duration: 0.4 }}, T.chip5 - 0.3);
tl.to("#lupa", {{ scale: 0.06, opacity: 0, duration: 0.5, ease: "power3.in" }}, T.ventilador - 0.6);
tl.to(["#placa", "#chip", "#disip", "#pastad", "#lbl-proc", "#lbl-dis"], {{ opacity: 1, duration: 0.4 }}, T.ventilador - 0.4);
tl.to("#pastad", {{ attr: {{ fill: "{SECA}" }}, duration: 0.2 }}, T.ventilador - 0.4);
tl.to("#brillo", {{ opacity: 0.8, duration: 0.4 }}, T.ventilador - 0.3);
tl.fromTo("#vent", {{ opacity: 0, y: -60 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: E }}, T.ventilador - 0.15);
tl.fromTo("#aspas", {{ rotation: 0, svgOrigin: "540 110" }}, {{ rotation: 360 * 14, duration: T.apaga5 - T.ventilador + 0.4, ease: "power1.in" }}, T.ventilador - 0.1);
tl.to("#aspas", {{ rotation: "+=180", duration: 1.2, ease: "power2.out" }}, T.apaga5 + 0.3);
tl.fromTo("#lbl-vent", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, T.ventilador + 0.3);
tl.fromTo("#lento", {{ opacity: 0, scale: 0.5, svgOrigin: "850 272" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, T.lento - 0.1);
tl.fromTo("#apag", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, T.apaga5);
tl.to(["#lbl-proc", "#lbl-dis", "#lbl-vent", "#lento"], {{ opacity: 0, duration: 0.2 }}, T.apaga5);
// 6 · caso real
tl.fromTo("#marco", {{ opacity: 0, y: 80, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: E }}, {S6:.2f});
tl.to("#marco", {{ scale: 1.03, duration: {S7 - S6 - 0.6:.2f}, ease: "none" }}, {S6 + 0.55:.2f});
tl.fromTo("#sello1", {{ opacity: 0, xPercent: -50, y: -30 }}, {{ opacity: 1, xPercent: -50, y: 0, duration: 0.35, ease: E }}, T.reseca - 0.1);
tl.fromTo("#sello2", {{ opacity: 0, xPercent: -50, scale: 1.4, rotation: -4 }}, {{ opacity: 1, xPercent: -50, scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2)" }}, T.veinte - 0.1);
// 7 · solución
tl.to("#apag", {{ opacity: 0, duration: 0.01 }}, {S7:.2f});
tl.to(["#vent", "#lbl-vent", "#lento", "#lbl-proc", "#lbl-dis"], {{ opacity: 0, duration: 0.01 }}, {S7:.2f});
tl.to(["#placa", "#chip", "#disip", "#pastad"], {{ opacity: 0.22, duration: 0.01 }}, {S7:.2f});
tl.to("#lupa", {{ scale: 1, opacity: 1, duration: 0.5, ease: "power3.out" }}, {S7:.2f});
tl.to("#chipRojo", {{ opacity: 0, duration: 0.4 }}, T.poner);
tl.fromTo("#trapo", {{ opacity: 1, x: 0, y: 0 }}, {{ x: 1060, duration: 0.8, ease: "power1.inOut" }}, T.limpiar - 0.15);
tl.to("#trapo", {{ y: -14, duration: 0.1, yoyo: true, repeat: 7, ease: "sine.inOut" }}, T.limpiar - 0.15);
tl.to("#rPasta", {{ attr: {{ x: 840 }}, duration: 0.8, ease: "power1.inOut" }}, T.limpiar - 0.05);
tl.to("#rNueva", {{ attr: {{ width: 860 }}, duration: 0.8, ease: "power1.inOut" }}, T.poner);
tl.fromTo("#tilde", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, T.nueva - 0.3);
tl.fromTo("#fondo7", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.3 }}, T.nueva + 0.3);
tl.fromTo("#marco2", {{ opacity: 0, y: 80, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: E }}, T.nueva + 0.3);
tl.to("#marco2", {{ scale: 1.03, duration: {S8 - T['nueva'] - 0.9:.2f}, ease: "none" }}, T.nueva + 0.8);
tl.fromTo("#sello3", {{ opacity: 0, xPercent: -50, scale: 1.4 }}, {{ opacity: 1, xPercent: -50, scale: 1, duration: 0.3, ease: "back.out(2)" }}, T.nueva + 0.6);
// 8 · cierre
tl.fromTo("#cta-tit", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: E }}, {S8:.2f});
tl.fromTo("#cta-btn", {{ opacity: 0, xPercent: -50, scale: 0.7 }}, {{ opacity: 1, xPercent: -50, scale: 1, duration: 0.35, ease: "back.out(2)" }}, T.escribinos - 0.1);
tl.to("#cta-btn", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, T.escribinos + 0.4);
tl.fromTo("#cta-user", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, T.revisamos - 0.2);
tl.to("#cabecera", {{ opacity: 0, duration: 0.3 }}, {S8 - 0.3:.2f});
// subtítulos
{"".join(subs_js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
open(sys.argv[2], "w", encoding="utf-8").write(html)
print("ok", len(subs), "grupos de subtítulos,", len(sfx), "efectos, duración", DUR)
