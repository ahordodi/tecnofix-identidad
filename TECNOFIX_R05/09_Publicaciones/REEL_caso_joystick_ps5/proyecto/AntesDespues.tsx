// Comparación ANTES / DESPUÉS con fotos reales apiladas (como la portada), a pantalla completa.
// Props: titulo?, pares: [{ arriba: Foto, abajo?: Foto }], carteles?: string[].
// Foto = { src, etiqueta?, foco?: [x, y], tono?: "antes" | "despues" }.
// Momentos: para cada par, entra «abajo» (y desde el segundo par, también entra el par nuevo); después, uno por cartel.
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { C } from "../motor/actual";
import { FPS } from "../motor/constantes";
import { F } from "../motor/estilos";
import type { DefEscena, PropsEscena } from "../tipos";

type Foto = { src: string; etiqueta?: string; foco?: [number, number]; tono?: "antes" | "despues"; completa?: boolean };
type Par = { arriba: Foto; abajo?: Foto; alto?: number };
const X = 70, W = 940, Y0 = 300, H1 = 560, GAP = 26, HSOLO = H1 * 2 + GAP;

const momentosDe = (q: Record<string, unknown>) => {
  const pares = (q.pares as Par[]) ?? [];
  let n = 0;
  pares.forEach((p, k) => { if (k > 0) n++; if (p.abajo) n++; });
  return n + (((q.carteles as string[]) ?? []).length);
};

const Panel: React.FC<{ foto: Foto; y: number; h: number; f: number; t0: number; t1: number; desde: "arriba" | "abajo" }> = ({ foto, y, h, f, t0, t1, desde }) => {
  const k = desde === "arriba" ? 1 : interpolate(f, [t0, t0 + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const z = interpolate(f, [t0, t1], [1.02, 1.24], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const [fx, fy] = foto.foco ?? [0.5, 0.5];
  const despues = foto.tono === "despues";
  const pill = spring({ frame: f - t0 - 6, fps: FPS, config: { damping: 12, stiffness: 180, mass: 0.6 } });
  return (
    <div style={{ position: "absolute", left: X, top: y, width: W, height: h, clipPath: `inset(${(1 - k) * 100}% 0 0 0 round 34px)` }}>
      <div style={{ position: "absolute", left: 10, top: 12, width: W, height: h, background: C.borde, borderRadius: 34 }} />
      <div style={{ position: "absolute", inset: 0, borderRadius: 34, overflow: "hidden", border: `6px solid ${C.borde}` }}>
        {foto.completa ? (
          <>
            {/* foto entera (sin recortar): de fondo, la misma foto ampliada y desenfocada para que no quede vacío */}
            <Img src={staticFile(foto.src)} style={{ position: "absolute", inset: -40, width: "calc(100% + 80px)", height: "calc(100% + 80px)", objectFit: "cover", filter: "blur(28px) brightness(0.9)" }} />
            <Img src={staticFile(foto.src)} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "contain", objectPosition: `${fx * 100}% ${fy * 100}%`, transform: `scale(${1 + (z - 1) * 0.2})`, transformOrigin: `${fx * 100}% ${fy * 100}%` }} />
          </>
        ) : (
          <Img src={staticFile(foto.src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${fx * 100}% ${fy * 100}%`, transform: `scale(${z})`, transformOrigin: `${fx * 100}% ${fy * 100}%` }} />
        )}
      </div>
      {foto.etiqueta && (
        <div style={{ position: "absolute", left: 28, top: 26, transform: `scale(${pill})`, transformOrigin: "left center", background: despues ? C.acento : C.oscuro, color: despues ? C.acentoTexto : C.oscuroTexto, fontFamily: F.titulo, fontSize: 40, letterSpacing: 2, padding: "10px 26px", borderRadius: 30 }}>{foto.etiqueta}</div>
      )}
    </div>
  );
};

const AntesDespues: React.FC<PropsEscena> = ({ p, b, dur }) => {
  const f = useCurrentFrame();
  const q = p as Record<string, unknown>;
  const pares = (q.pares as Par[]) ?? [];
  const carteles = (q.carteles as string[]) ?? [];
  // instantes: entrada de cada par y de cada «abajo»
  const ins: { par: number; abajo: number | null }[] = [];
  let m = 0;
  pares.forEach((pr, k) => {
    const par = k === 0 ? 0 : b[m++] ?? 0;
    const abajo = pr.abajo ? b[m++] ?? par + 30 : null;
    ins.push({ par, abajo });
  });
  const tc = carteles.map((_, k) => b[m + k] ?? 9999);
  const k = ins.reduce((acc, it, i) => (f >= it.par ? i : acc), 0);
  const pr = pares[k];
  const t1 = k + 1 < ins.length ? ins[k + 1].par : dur;
  const cambio = k > 0 ? interpolate(f, [ins[k].par, ins[k].par + 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;
  return (
    <AbsoluteFill>
      {q.titulo ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: 205, display: "flex", justifyContent: "center" }}>
          <div style={{ background: C.oscuro, color: C.oscuroTexto, fontFamily: F.titulo, fontSize: 40, letterSpacing: 4, padding: "12px 34px", borderRadius: 40 }}>{String(q.titulo)}</div>
        </div>
      ) : null}
      <div style={{ position: "absolute", inset: 0, opacity: cambio, transform: `translateX(${(1 - cambio) * 80}px)` }}>
        {pr && (() => {
          // la foto de arriba ocupa todo hasta que entra la de abajo; ahí se achica y le hace lugar
          const ta = pr.abajo && ins[k].abajo !== null ? (ins[k].abajo as number) : 1e9;
          const hA = interpolate(f, [ta, ta + 12], [pr.alto ?? HSOLO, H1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
          return <Panel foto={pr.arriba} y={Y0} h={hA} f={f} t0={ins[k].par} t1={t1} desde="arriba" />;
        })()}
        {pr?.abajo && ins[k].abajo !== null && f >= (ins[k].abajo as number) && (
          <Panel foto={pr.abajo} y={Y0 + H1 + GAP} h={H1} f={f} t0={ins[k].abajo as number} t1={t1} desde="abajo" />
        )}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: typeof q.cartelesY === "number" ? (q.cartelesY as number) : q.cartelesAbajo ? Y0 + HSOLO - 330 : Y0 + 90, display: "flex", flexDirection: "column", alignItems: q.cartelesY ? "center" : "flex-end", gap: 16 }}>
        {carteles.map((c, i) => {
          if (f < tc[i]) return null;
          const s = spring({ frame: f - tc[i], fps: FPS, config: { damping: 13, stiffness: 170, mass: 0.7 } });
          return <div key={i} style={{ transform: `scale(${s})`, transformOrigin: "right center", background: C.acento, color: C.acentoTexto, fontFamily: F.titulo, fontSize: 46, padding: "14px 30px", borderRadius: 24, border: `5px solid ${C.borde}`, boxShadow: `6px 7px 0 ${C.borde}` }}>{c}</div>;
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
