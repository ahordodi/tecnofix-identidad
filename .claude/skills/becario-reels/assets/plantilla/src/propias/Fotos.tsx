// Fotos reales a pantalla completa (mitad superior), con zoom lento tipo Ken Burns y carteles encima.
// Props: fotos: [{ src, foco?: [x 0–1, y 0–1], zoom?: [desde, hasta] }], carteles?: [texto por momento], etiqueta?.
// Cada foto entra en su momento (uno por foto); los carteles se apilan arriba, uno por momento extra o por foto.
import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { C } from "../motor/actual";
import { FPS } from "../motor/constantes";
import { F } from "../motor/estilos";
import type { DefEscena, PropsEscena } from "../tipos";

type Foto = { src: string; foco?: [number, number]; zoom?: [number, number] };
const ALTO = 1290;

const Fotos: React.FC<PropsEscena> = ({ p, b, dur }) => {
  const f = useCurrentFrame();
  const q = p as Record<string, unknown>;
  const fotos = (q.fotos as Foto[]) ?? [];
  const carteles = (q.carteles as string[]) ?? [];
  const etiqueta = (q.etiqueta as string) ?? "";
  const inicio = (k: number) => (k === 0 ? 0 : b[k] ?? Math.round((dur * k) / fotos.length));
  const actual = fotos.reduce((acc, _, k) => (f >= inicio(k) ? k : acc), 0);
  return (
    <AbsoluteFill style={{ background: C.fondo }}>
      {fotos.map((ft, k) => {
        if (k < actual - 1 || k > actual) return null;
        const t0 = inicio(k), t1 = k + 1 < fotos.length ? inicio(k + 1) : dur;
        const entra = k === 0 ? 1 : interpolate(f, [t0, t0 + 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const [z0, z1] = ft.zoom ?? [1.04, 1.16];
        const z = interpolate(f, [t0, t1 + 8], [z0, z1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const [fx, fy] = ft.foco ?? [0.5, 0.5];
        return (
          <div key={k} style={{ position: "absolute", left: 0, top: 0, width: 1080, height: ALTO, overflow: "hidden", opacity: entra, transform: `translateX(${(1 - entra) * 120}px)` }}>
            <Img src={staticFile(ft.src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${fx * 100}% ${fy * 100}%`, transform: `scale(${z})`, transformOrigin: `${fx * 100}% ${fy * 100}%` }} />
          </div>
        );
      })}
      {/* fundido al fondo del estilo: abajo quedan los subtítulos legibles */}
      <div style={{ position: "absolute", left: 0, top: ALTO - 260, width: 1080, height: 262, background: `linear-gradient(180deg, rgba(0,0,0,0) 0%, ${C.fondo} 100%)` }} />
      {etiqueta && (
        <div style={{ position: "absolute", left: 0, right: 0, top: 230, display: "flex", justifyContent: "center" }}>
          <div style={{ background: C.oscuro, color: C.oscuroTexto, fontFamily: F.titulo, fontSize: 38, letterSpacing: 3, padding: "12px 30px", borderRadius: 40 }}>{etiqueta}</div>
        </div>
      )}
      <div style={{ position: "absolute", left: 60, right: 60, top: 330, display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
        {carteles.map((c, k) => {
          const t = b[k] ?? 9999;
          if (f < t) return null;
          const s = spring({ frame: f - t, fps: FPS, config: { damping: 13, stiffness: 170, mass: 0.7 } });
          return (
            <div key={k} style={{ transform: `scale(${s})`, background: C.acento, color: C.acentoTexto, fontFamily: F.titulo, fontSize: 52, padding: "16px 34px", borderRadius: 26, border: `5px solid ${C.borde}`, boxShadow: `6px 7px 0 ${C.borde}` }}>{c}</div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const fotos: DefEscena = {
  C: Fotos,
  momentos: (p) => Math.max(((p as Record<string, unknown>).fotos as unknown[] | undefined)?.length ?? 1, ((p as Record<string, unknown>).carteles as unknown[] | undefined)?.length ?? 0),
  sonidos: (p) => Array.from({ length: Math.max(((p as Record<string, unknown>).fotos as unknown[]).length, ((p as Record<string, unknown>).carteles as unknown[] | undefined)?.length ?? 0) }, (_, k) => [k, k === 0 ? "swoosh" : "pop", 0.3] as [number, string, number]),
};
