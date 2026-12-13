"""Busca candidatos CC0 en Freesound: python fs_buscar.py salida.json  (categorías definidas abajo)."""
import json, sys, time, urllib.parse, urllib.request
MUSICA = {
 "alegre": ["upbeat music", "happy music", "ukulele music"],
 "electronica": ["electronic music loop", "synth pop music", "edm loop"],
 "funky": ["funky groove", "funk music loop"],
 "lofi": ["lofi beat", "chill hop"],
 "hiphop": ["hip hop beat instrumental", "boom bap beat"],
 "tecnologia": ["technology background music", "corporate music", "ambient electronic music"],
}
EFECTOS = {
 "whoosh": ["whoosh", "swoosh transition"], "pop": ["pop bubble", "ui pop"], "click": ["button click", "mouse click"],
 "ding": ["ding notification", "success chime"], "error": ["error buzzer", "wrong answer"], "glitch": ["glitch digital"],
 "teclado": ["keyboard typing"], "destornillador": ["screwdriver", "screw"], "ventilador": ["computer fan", "fan noise"],
 "encendido": ["computer startup", "power on electronic"], "impresora": ["printer printing", "inkjet printer"],
 "consola": ["game console", "video game controller buttons"], "riser": ["riser", "uplifter"], "golpe": ["impact hit", "boom impact"],
}
def buscar(q, dur):
    f = f'license:"Creative Commons 0" duration:[{dur[0]} TO {dur[1]}]'
    url = "https://freesound.org/apiv2/search/text/?" + urllib.parse.urlencode({"query": q, "filter": f, "sort": "downloads_desc", "page_size": 15,
        "fields": "id,name,username,license,duration,avg_rating,num_ratings,num_downloads,tags,previews,url"})
    for _ in range(3):
        try: return json.load(urllib.request.urlopen(url, timeout=30))["results"]
        except Exception as e: err = e; time.sleep(2)
    print("fallo", q, err); return []
out = {"musica": {}, "efectos": {}}
for cat, qs in MUSICA.items():
    vistos = {}
    for q in qs:
        for r in buscar(q, (25, 300)): vistos.setdefault(r["id"], r)
    out["musica"][cat] = sorted(vistos.values(), key=lambda r: -r["num_downloads"])
for cat, qs in EFECTOS.items():
    vistos = {}
    for q in qs:
        for r in buscar(q, (0.1, 12)): vistos.setdefault(r["id"], r)
    out["efectos"][cat] = sorted(vistos.values(), key=lambda r: -r["num_downloads"])
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
for g in out:
    for cat, rs in out[g].items():
        print(f"\n## {g}/{cat} ({len(rs)})")
        for r in rs[:12]: print(f"  {r['id']:>7} {r['duration']:6.1f}s ★{r['avg_rating']:.1f}({r['num_ratings']}) ↓{r['num_downloads']:<6} {r['username'][:14]:14} {r['name'][:50]}")
