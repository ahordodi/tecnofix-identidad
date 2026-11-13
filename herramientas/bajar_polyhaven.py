"""Busca y descarga texturas, modelos 3D y fondos de iluminación de Poly Haven (todo CC0).

  python herramientas/bajar_polyhaven.py buscar textures madera            # tipos: textures, models, hdris
  python herramientas/bajar_polyhaven.py textura wood_table_001 [1k|2k]    # baja color, normal y rugosidad en JPG
  python herramientas/bajar_polyhaven.py modelo ClassicConsole_01 [1k]     # baja el glTF con sus texturas
Salida: TECNOFIX_R05/12_Texturas_y_modelos/<id>/. La red del entorno debe permitir api.polyhaven.com y dl.polyhaven.org.
La búsqueda mira el id, el nombre, las categorías y las etiquetas (en inglés: wood, metal, plastic, dust, concrete…).
"""
import json, sys, urllib.request
from pathlib import Path
API = 'https://api.polyhaven.com'; OUT = Path(__file__).resolve().parents[1] / 'TECNOFIX_R05' / '12_Texturas_y_modelos'
def get(u, raw=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'tecnofix-asset-library'}), timeout=120)
    return r.read() if raw else json.load(r)
def guardar(url, destino):
    destino.parent.mkdir(parents=True, exist_ok=True); destino.write_bytes(get(url, True)); print('  ', destino.relative_to(OUT.parent))
def main():
    cmd = sys.argv[1]
    if cmd == 'buscar':
        tipo, q = sys.argv[2], ' '.join(sys.argv[3:]).lower()
        for k, v in get(f'{API}/assets?t={tipo}').items():
            texto = ' '.join([k, v.get('name', ''), *v.get('categories', []), *v.get('tags', [])]).lower()
            if all(p in texto for p in q.split()): print(f"{k:32} {v.get('name', '')}  [{', '.join(v.get('categories', [])[:3])}]")
    elif cmd == 'textura':
        aid, res = sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else '1k'); f = get(f'{API}/files/{aid}')
        for mapa in ('Diffuse', 'nor_gl', 'Rough', 'AO'):
            if mapa in f and res in f[mapa]: u = f[mapa][res]['jpg']['url']; guardar(u, OUT / aid / u.rsplit('/', 1)[1])
    elif cmd == 'modelo':
        aid, res = sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else '1k'); g = get(f'{API}/files/{aid}')['gltf'][res]['gltf']
        guardar(g['url'], OUT / aid / g['url'].rsplit('/', 1)[1])
        for rel, inc in g.get('include', {}).items(): guardar(inc['url'], OUT / aid / rel)
    info = get(f'{API}/info/{sys.argv[2]}') if cmd in ('textura', 'modelo') else None
    if info: (OUT / sys.argv[2] / 'CREDITO.txt').write_text(
        f"{info.get('name')} — Poly Haven (polyhaven.com/a/{sys.argv[2]})\nAutores: {', '.join(info.get('authors', {}))}\nLicencia: CC0\n", encoding='utf-8')
if __name__ == '__main__':
    main()
