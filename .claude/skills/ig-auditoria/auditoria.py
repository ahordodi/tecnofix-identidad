#!/usr/bin/env python3
"""
auditoria.py - qué reels de TECNOFIX funcionaron de verdad, con los datos de
Metricool, y qué los separa de los que no.

Idea tomada de ig-audit de instagram-agent-skill (c) 2026 Jake Schincariol,
licencia MIT (ver LICENCIA_ORIGEN.txt): ordenar por múltiplo sobre la mediana
de la propia cuenta y por compartidos sobre alcance, no por vistas. El script
es nuevo y lee el formato de Metricool.

Entrada: la respuesta de getAnalyticsDataByMetrics guardada como JSON, pedida
con estas métricas y EN ESTE ORDEN (ver SKILL.md):
  IGRE02 IGRE03 IGRE06 IGRE11 IGRE23 IGRE21 IGRE12 IGRE07 IGRE10 IGRE24 IGRE26 IGRE27 IGRE28 IGRE30

Uso
  python3 auditoria.py metricool_reels.json
  python3 auditoria.py metricool_reels.json --registro registro.csv --json
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import statistics
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
COLUMNAS = ["fecha", "texto", "url", "alcance", "vistas", "compartidos", "guardados",
            "comentarios", "likes", "tiempo_medio", "duracion", "retencion", "vista3s", "salto"]
NUM = set(COLUMNAS) - {"fecha", "texto", "url"}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def cargar_metricool(ruta):
    d = json.load(open(ruta, encoding="utf-8"))
    filas = d["rows"] if isinstance(d, dict) else d
    out = []
    for r in filas:
        f = dict(zip(COLUMNAS, r))
        for k in NUM:
            f[k] = num(f.get(k))
        # Metricool da la fecha en UTC (AAAAMMDDhhmmss): Argentina es UTC-3, sin horario de verano.
        t = dt.datetime.strptime(str(f["fecha"])[:14], "%Y%m%d%H%M%S") - dt.timedelta(hours=3)
        f["fecha_ar"] = t.strftime("%Y-%m-%d %H:%M")
        f["dia"] = t.strftime("%Y-%m-%d")
        f["texto"] = f.get("texto") or ""
        out.append(f)
    return out


def cargar_registro(ruta):
    if not ruta or not os.path.exists(ruta):
        return []
    return list(csv.DictReader(open(ruta, encoding="utf-8")))


def formulas():
    ruta = os.path.join(AQUI, "..", "ig-ganchos", "ganchos.json")
    if not os.path.exists(ruta):
        return {}, []
    d = json.load(open(ruta, encoding="utf-8"))
    por_id = {h["id"]: h for h in d["ganchos"]}
    return por_id, [por_id[i] for i in d["orden_clasificacion"]]


def unir(filas, registro, fs):
    por_url = {r["url"].strip(): r for r in registro if r.get("url", "").strip()}
    por_dia = {}
    for r in registro:
        por_dia.setdefault(r["fecha"], []).append(r)
    for f in filas:
        reg = por_url.get((f["url"] or "").strip())
        if reg is None and len(por_dia.get(f["dia"], [])) == 1 and not por_dia[f["dia"]][0].get("url"):
            reg = por_dia[f["dia"]][0]
        f["reel"] = reg["reel"] if reg else ""
        f["prueba"] = (reg or {}).get("prueba", "")
        f["variante"] = (reg or {}).get("variante", "")
        f["gancho"] = (reg or {}).get("gancho") or f["texto"].split("\n")[0].strip()
        f["gancho_origen"] = "registro" if reg and reg.get("gancho") else "texto de la publicación"
        fid = (reg or {}).get("formula", "").strip()
        if not fid and fs:
            for h in fs:
                if re.search(h["match"], f["gancho"], re.I):
                    fid = str(h["id"])
                    break
        f["formula"] = int(fid) if fid.isdigit() else None
        if f["duracion"] is None and reg and num(reg.get("duracion_s")):
            f["duracion"] = num(reg["duracion_s"])
    return filas


def calcular(filas):
    vistas = [f["vistas"] for f in filas if f["vistas"] is not None]
    med = statistics.median(vistas) if vistas else None
    for f in filas:
        a = f["alcance"] or 0
        f["multiplo"] = (f["vistas"] / med) if med and f["vistas"] is not None else None
        f["comp_x1000"] = (f["compartidos"] or 0) * 1000 / a if a else None
        f["guard_x1000"] = (f["guardados"] or 0) * 1000 / a if a else None
        f["visto_pct"] = (f["tiempo_medio"] / f["duracion"] * 100) if f["tiempo_medio"] and f["duracion"] else (f["retencion"])
    return med


def fmt(x, pat="{:.1f}", nada="—"):
    return nada if x is None else pat.format(x)


def linea(f, nombres):
    fo = f"#{f['formula']} {nombres.get(f['formula'], {}).get('nombre', '')}" if f["formula"] else "sin fórmula"
    pr = " [prueba]" if f["prueba"] == "si" else ""
    g = f["gancho"] if len(f["gancho"]) <= 58 else f["gancho"][:55] + "..."
    return (f"  {fmt(f['multiplo'], '{:4.1f}x'):>6}  {f['fecha_ar'][:10]}  {fmt(f['vistas'], '{:.0f}'):>5} vistas  "
            f"3s {fmt(f['vista3s'], '{:.0f}%'):>4}  salto {fmt(f['salto'], '{:.0f}%'):>4}  "
            f"medio {fmt(f['tiempo_medio'], '{:.1f}s'):>5}{'/' + fmt(f['duracion'], '{:.0f}s') if f['duracion'] else ''}  "
            f"comp {fmt(f['comp_x1000'], '{:.1f}')}‰  guard {fmt(f['guard_x1000'], '{:.1f}')}‰{pr}\n"
            f"          {fo} · \"{g}\"")


def main():
    ap = argparse.ArgumentParser(description="Auditoría de reels de TECNOFIX con datos de Metricool.")
    ap.add_argument("metricool", help="JSON con la respuesta de getAnalyticsDataByMetrics")
    ap.add_argument("--registro", default=os.path.join(AQUI, "registro.csv"))
    ap.add_argument("--min-vistas", type=float, default=30,
                    help="reels con menos vistas se listan aparte (todavía no hay datos)")
    ap.add_argument("--dias-min", type=float, default=2,
                    help="reels publicados hace menos días se listan aparte (default 2)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ahora = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) - dt.timedelta(hours=3)

    nombres, fs = formulas()
    filas = unir(cargar_metricool(a.metricool), cargar_registro(a.registro), fs)
    def joven(f):
        edad = ahora - dt.datetime.strptime(f["fecha_ar"], "%Y-%m-%d %H:%M")
        return (f["vistas"] or 0) < a.min_vistas or edad < dt.timedelta(days=a.dias_min)
    nuevos = [f for f in filas if joven(f)]
    filas = [f for f in filas if not joven(f)]
    med = calcular(filas)
    orden = sorted(filas, key=lambda f: -(f["multiplo"] or 0))

    grupos = {}
    for f in filas:
        grupos.setdefault(f["formula"], []).append(f)
    por_formula = []
    for fid, fl in grupos.items():
        v3 = [x["vista3s"] for x in fl if x["vista3s"] is not None]
        por_formula.append({"formula": fid, "nombre": nombres.get(fid, {}).get("nombre", "sin fórmula"),
                            "n": len(fl), "vista3s_media": statistics.mean(v3) if v3 else None,
                            "multiplo_medio": statistics.mean([x["multiplo"] for x in fl if x["multiplo"]])})

    v3 = [f["vista3s"] for f in filas if f["vista3s"] is not None]
    if a.json:
        print(json.dumps({"mediana_vistas": med, "reels": orden, "sin_datos_aun": nuevos,
                          "por_formula": por_formula}, ensure_ascii=False, indent=2, default=str))
        return

    n = len(filas)
    rango = f"{min(f['dia'] for f in filas)} a {max(f['dia'] for f in filas)}" if filas else ""
    print(f"\nAUDITORÍA · {n} reels · {rango} · mediana {fmt(med, '{:.0f}')} vistas")
    print("=" * 96)
    print("  múltiplo = vistas / mediana de la cuenta · 3s = vieron más de 3 s · salto = se fueron antes de 3 s")
    print("  comp / guard = compartidos / guardados cada 1000 personas alcanzadas\n")
    for f in orden:
        print(linea(f, nombres))
    if nuevos:
        print("\n  TODAVÍA SIN DATOS (menos de %d vistas o de %g días, no se comparan):" % (a.min_vistas, a.dias_min))
        for f in nuevos:
            print(f"    {f['fecha_ar']}  {fmt(f['vistas'], '{:.0f}')} vistas  \"{f['gancho'][:60]}\"")
    print("\n  POR FÓRMULA DE GANCHO")
    for g in sorted(por_formula, key=lambda g: -(g["vista3s_media"] or 0)):
        print(f"    {('#' + str(g['formula'])) if g['formula'] else '--':>4} {g['nombre']:<24} n={g['n']:<3} "
              f"3s medio {fmt(g['vista3s_media'], '{:.0f}%'):>4}  múltiplo medio {fmt(g['multiplo_medio'], '{:.1f}x')}")
    if v3:
        print(f"\n  Vista a 3 s: mediana {statistics.median(v3):.0f}%, de {min(v3):.0f}% a {max(v3):.0f}%.")
    aviso = ("Con menos de 10 reels no hay patrón firme: tomalo como pista, no como regla."
             if n < 10 else "Con 10 a 30 reels se ven tendencias; con más de 30, patrones.")
    print(f"  {aviso}")
    sin_dur = [f for f in filas if not f["duracion"]]
    if sin_dur:
        print(f"  {len(sin_dur)} reel(s) sin duración: agregala en registro.csv para ver el % visto.")
    print()


if __name__ == "__main__":
    main()
