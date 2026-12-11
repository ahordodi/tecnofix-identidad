// Comparación ANTES / DESPUÉS con fotos reales ENTERAS (nunca recortadas), como la portada.
// Cada recuadro toma la proporción exacta de su foto ("aspecto" = ancho / alto).
//  · una foto sola: lo más grande posible.
//  · dos verticales: una al lado de la otra.
//  · si alguna es horizontal: una arriba de la otra (la de DESPUÉS, con 1,5 veces el área de la de ANTES).
// La foto de arriba empieza sola y grande; cuando entra la de abajo, se achica y le hace lugar.
// Props: titulo?, pares: [{ arriba: Foto, abajo?: Foto }], carteles?: string[], cartelesY?: number.
// Foto = { src, aspecto, etiqueta?, tono?: "antes" | "despues" }.
// Momentos: para cada par entra «abajo» (y desde el segundo par, también entra el par); con «ampliar», uno más en que
// la foto de abajo (el DESPUÉS) crece hasta ocupar todo el lugar y la de arriba se va; después, uno por cartel.
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, OffthreadVideo, spring, staticFile, useCurrentFrame } from "remotion";
import { C } from "../motor/actual";
import { FPS } from "../motor/constantes";
import { F } from "../motor/estilos";
import type { DefEscena, PropsEscena } from "../tipos";

type Foto = { src: string; aspecto: number; etiqueta?: string; tono?: "antes" | "despues" };
type Par = { arriba: Foto; abajo?: Foto; ampliar?: boolean };
type Rect = { x: number; y: number; w: number; h: number };
const AREA = { x: 40, y: 290, w: 1000, h: 1216 };
const GAP = 24;

const momentosDe = (q: Record<string, unknown>) => {
  const pares = (q.pares as Par[]) ?? [];
  let n = 0;
  pares.forEach((p, k) => { if (k > 0) n++; if (p.abajo) n++; if (p.abajo && p.ampliar) n++; });
  return n + (((q.carteles as string[]) ?? []).length);
};

const sola = (a: number, arribaFija: boolean): Rect => {
  const w = Math.min(AREA.w, AREA.h * a), h = w / a;
  return { x: AREA.x + (AREA.w - w) / 2, y: arribaFija ? AREA.y : AREA.y + (AREA.h - h) / 2, w, h };
};

const pareja = (a1: number, a2: number, peso = 1, extra = 0): [Rect, Rect, "lado" | "pila"] => {
  if (a1 < 1 && a2 < 1) {
    // lado a lado: el bloque fotos + carteles queda centrado en el área, sin hueco abajo
    const H = Math.min(AREA.h, (AREA.w - GAP) / (a1 + a2));
    const w1 = a1 * H, w2 = a2 * H, x0 = AREA.x + (AREA.w - (w1 + w2 + GAP)) / 2;
    const y0 = AREA.y + Math.max(0, (AREA.h - H - extra) / 2);
    return [{ x: x0, y: y0, w: w1, h: H }, { x: x0 + w1 + GAP, y: y0, w: w2, h: H }, "lado"];
  }
  const libre = AREA.h - GAP;
  let h1 = libre / (1 + Math.sqrt((peso * a1) / a2)), h2 = libre - h1;   // la de abajo ocupa «peso» veces el área de la de arriba
  if (a1 * h1 > AREA.w) { h1 = AREA.w / a1; h2 = Math.min(libre - h1, AREA.w / a2); }
  if (a2 * h2 > AREA.w) { h2 = AREA.w / a2; h1 = Math.min(libre - h2, AREA.w / a1); }
  const w1 = a1 * h1, w2 = a2 * h2, y0 = AREA.y + (AREA.h - (h1 + h2 + GAP)) / 2;
  return [{ x: AREA.x + (AREA.w - w1) / 2, y: y0, w: w1, h: h1 }, { x: AREA.x + (AREA.w - w2) / 2, y: y0 + h1 + GAP, w: w2, h: h2 }, "pila"];
};

const mezcla = (r1: Rect, r2: Rect, k: number): Rect => ({ x: r1.x + (r2.x - r1.x) * k, y: r1.y + (r2.y - r1.y) * k, w: r1.w + (r2.w - r1.w) * k, h: r1.h + (r2.h - r1.h) * k });

const Panel: React.FC<{ foto: Foto; r: Rect; f: number; t0: number; t1: number; entra: number }> = ({ foto, r, f, t0, t1, entra }) => {
  // el movimiento lento es del recuadro entero, así la foto nunca se recorta
  const s = interpolate(f, [t0, t1], [0.965, 1.035], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const despues = foto.tono === "despues";
  const pill = spring({ frame: f - t0 - 6, fps: FPS, config: { damping: 12, stiffness: 180, mass: 0.6 } });
  return (
    <div style={{ position: "absolute", left: r.x, top: r.y, width: r.w, height: r.h, transform: `scale(${s})`, clipPath: `inset(${(1 - entra) * 100}% 0 0 0)` }}>
      <div style={{ position: "absolute", left: 9, top: 11, width: r.w, height: r.h, background: C.borde, borderRadius: 30 }} />
      <div style={{ position: "absolute", inset: 0, borderRadius: 30, overflow: "hidden", border: `6px solid ${C.borde}` }}>
        {/\.(mp4|webm|mov)$/i.test(foto.src)
          ? <OffthreadVideo src={staticFile(foto.src)} muted style={{ width: "100%", height: "100%", objectFit: "contain" }} />
          : <Img src={staticFile(foto.src)} style={{ width: "100%", height: "100%", objectFit: "contain" }} />}
      </div>
      {foto.etiqueta && (
        <div style={{ position: "absolute", left: 20, top: 20, transform: `scale(${pill})`, transformOrigin: "left center", background: despues ? C.acento : C.oscuro, color: despues ? C.acentoTexto : C.oscuroTexto, fontFamily: F.titulo, fontSize: 36, letterSpacing: 2, padding: "9px 24px", borderRadius: 28, whiteSpace: "nowrap" }}>{foto.etiqueta}</div>
      )}
    </div>
  );
};

const AntesDespues: React.FC<PropsEscena> = ({ p, b, dur }) => {
  const f = useCurrentFrame();
  const q = p as Record<string, unknown>;
  const pares = (q.pares as Par[]) ?? [];
  const carteles = (q.carteles as string[]) ?? [];
  const cartelesY = typeof q.cartelesY === "number" ? (q.cartelesY as number) : null;
  const ins: { par: number; abajo: number | null; zoom: number | null }[] = [];
  let m = 0;
  pares.forEach((pr, k) => {
    const par = k === 0 ? 0 : b[m++] ?? 0;
    const abajo = pr.abajo ? b[m++] ?? par + 30 : null;
    const zoom = pr.abajo && pr.ampliar ? b[m++] ?? (abajo as number) + 45 : null;
    ins.push({ par, abajo, zoom });
  });
  const tc = carteles.map((_, i) => b[m + i] ?? 9999);
  const k = ins.reduce((acc, it, i) => (f >= it.par ? i : acc), 0);
  const pr = pares[k];
  const t1 = k + 1 < ins.length ? ins[k + 1].par : dur;
  const cambio = k > 0 ? interpolate(f, [ins[k].par, ins[k].par + 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;

  const rSola = pr ? sola(pr.arriba.aspecto, cartelesY !== null) : null;
  const geo = pr?.abajo ? pareja(pr.arriba.aspecto, pr.abajo.aspecto, pr.abajo.tono === "despues" ? 1.5 : 1, carteles.length ? 40 + carteles.length * 104 : 0) : null;
  const ta = pr?.abajo && ins[k].abajo !== null ? (ins[k].abajo as number) : 1e9;
  const kA = interpolate(f, [ta, ta + 14], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
  const rArriba = rSola && geo ? mezcla(rSola, geo[0], kA) : rSola;
  const entraAbajo = interpolate(f, [ta + 4, ta + 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  // ampliar: el DESPUÉS pasa de su lugar en la pareja a ocupar toda el área (entero, sin recorte)
  const tz = ins[k]?.zoom ?? 1e9;
  const kZ = interpolate(f, [tz, tz + 16], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
  const rAbajo = pr?.abajo && geo ? mezcla(geo[1], sola(pr.abajo.aspecto, false), kZ) : null;

  // carteles: debajo de las fotos si queda lugar; si no, encima de la foto de arriba
  const bajo = geo && geo[2] === "lado" ? geo[0].y + geo[0].h + 40 : null;
  const yC = cartelesY ?? bajo ?? (rArriba ? rArriba.y + 90 : AREA.y + 90);
  const centrar = cartelesY !== null || bajo !== null;
  return (
    <AbsoluteFill>
      {q.titulo ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: 200, display: "flex", justifyContent: "center" }}>
          <div style={{ background: C.oscuro, color: C.oscuroTexto, fontFamily: F.titulo, fontSize: 40, letterSpacing: 4, padding: "12px 34px", borderRadius: 40 }}>{String(q.titulo)}</div>
        </div>
      ) : null}
      <div style={{ position: "absolute", inset: 0, opacity: cambio, transform: `translateX(${(1 - cambio) * 80}px)` }}>
        {pr && rArriba && kZ < 1 && <div style={{ opacity: 1 - kZ }}><Panel foto={pr.arriba} r={rArriba} f={f} t0={ins[k].par} t1={t1} entra={1} /></div>}
        {pr?.abajo && rAbajo && f >= ta && <Panel foto={pr.abajo} r={rAbajo} f={f} t0={ta} t1={t1} entra={entraAbajo} />}
      </div>
      <div style={{ position: "absolute", left: 50, right: 50, top: yC, display: "flex", flexDirection: "column", alignItems: centrar ? "center" : "flex-end", gap: 16 }}>
        {carteles.map((c, i) => {
          if (f < tc[i]) return null;
          const s = spring({ frame: f - tc[i], fps: FPS, config: { damping: 13, stiffness: 170, mass: 0.7 } });
          return <div key={i} style={{ transform: `scale(${s})`, transformOrigin: centrar ? "center" : "right center", background: C.acento, color: C.acentoTexto, fontFamily: F.titulo, fontSize: 48, padding: "14px 32px", borderRadius: 24, border: `5px solid ${C.borde}`, boxShadow: `6px 7px 0 ${C.borde}`, whiteSpace: "nowrap" }}>{c}</div>;
        })}
      </div>
    </AbsoluteFill>
  );
};

export const antesDespues: DefEscena = {
  C: AntesDespues,
  momentos: (p) => Math.max(1, momentosDe(p as Record<string, unknown>)),
  sonidos: (p) => Array.from({ length: Math.max(1, momentosDe(p as Record<string, unknown>)) }, (_, k) => [k, k % 2 ? "pop" : "swoosh", 0.3] as [number, string, number]),
};
