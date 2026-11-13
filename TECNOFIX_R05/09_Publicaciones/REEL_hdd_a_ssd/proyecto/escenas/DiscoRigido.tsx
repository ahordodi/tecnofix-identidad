// Disco rígido animado con SVG. Tres modos:
//  "gira":    vista superior, el plato gira; momentos: 1 entra el disco, 2 píldora de rpm, 3 el brazo se mueve.
//  "cabezal": zoom lateral del cabezal sobre el plato; 1 cabezal y plato, 2 entra un pelo para comparar, 3 píldora.
//  "busca":   vista superior, el brazo salta entre pistas buscando archivos; 1 empieza a buscar, 2 píldora, 3 tiempo por archivo.
import React from "react";
import { AbsoluteFill, Easing, interpolate, spring, useCurrentFrame } from "remotion";
import { C } from "../motor/actual";
import { FPS } from "../motor/constantes";
import { F } from "../motor/estilos";
import { Pildora } from "../piezas/basicas";
import type { DefEscena, PropsEscena } from "../tipos";
import { txt } from "../escenas/util";

const T = { tinta: "#142C3A", marfil: "#F7F4ED", naranja: "#F08A25", acero1: "#E3E8EB", acero2: "#9AA7AE", caja: "#22394A", cajaClaro: "#35546A" };
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));

const pop = (f: number, desde: number) => spring({ frame: f - desde, fps: FPS, config: { damping: 13, stiffness: 160, mass: 0.7 } });

const Plato: React.FC<{ cx: number; cy: number; r: number; giro: number; desenfoque: number }> = ({ cx, cy, r, giro, desenfoque }) => (
  <g>
    <defs>
      <radialGradient id="metal" cx="40%" cy="35%" r="75%">
        <stop offset="0%" stopColor="#FFFFFF" />
        <stop offset="45%" stopColor={T.acero1} />
        <stop offset="100%" stopColor={T.acero2} />
      </radialGradient>
    </defs>
    <circle cx={cx} cy={cy} r={r} fill="url(#metal)" stroke={T.tinta} strokeWidth={6} />
    {/* pistas concéntricas */}
    {[0.88, 0.74, 0.6, 0.46].map((k, i) => (
      <circle key={i} cx={cx} cy={cy} r={r * k} fill="none" stroke={T.acero2} strokeOpacity={0.45} strokeWidth={2} />
    ))}
    {/* reflejos que giran: se ve el movimiento */}
    <g transform={`rotate(${giro} ${cx} ${cy})`}>
      {[0, 120, 240].map((a) => (
        <path key={a} d={`M ${cx} ${cy} L ${cx + r * 0.98} ${cy - 18} A ${r} ${r} 0 0 1 ${cx + r * 0.98} ${cy + 18} Z`} fill="#FFFFFF" opacity={0.18 + 0.25 * desenfoque} transform={`rotate(${a} ${cx} ${cy})`} />
      ))}
      <rect x={cx + r * 0.5} y={cy - 6} width={r * 0.3} height={12} rx={6} fill={T.naranja} opacity={1 - 0.7 * desenfoque} />
    </g>
    <circle cx={cx} cy={cy} r={r * 0.17} fill={T.acero1} stroke={T.tinta} strokeWidth={5} />
    {[0, 60, 120, 180, 240, 300].map((a) => (
      <circle key={a} cx={cx + Math.cos(((a + giro) * Math.PI) / 180) * r * 0.11} cy={cy + Math.sin(((a + giro) * Math.PI) / 180) * r * 0.11} r={5} fill={T.tinta} />
    ))}
  </g>
);

const Brazo: React.FC<{ px: number; py: number; ang: number; largo: number }> = ({ px, py, ang, largo }) => (
  <g transform={`rotate(${ang} ${px} ${py})`}>
    <path d={`M ${px - 20} ${py} L ${px - largo} ${py - 14} L ${px - largo} ${py + 14} Z`} fill={T.marfil} stroke={T.tinta} strokeWidth={5} strokeLinejoin="round" />
    <rect x={px - largo - 26} y={py - 16} width={34} height={32} rx={6} fill={T.naranja} stroke={T.tinta} strokeWidth={5} />
    <circle cx={px} cy={py} r={46} fill={T.cajaClaro} stroke={T.tinta} strokeWidth={6} />
    <circle cx={px} cy={py} r={16} fill={T.acero1} stroke={T.tinta} strokeWidth={4} />
  </g>
);

const VistaSuperior: React.FC<{ f: number; b: number[]; modo: string }> = ({ f, b, modo }) => {
  const [b0, b1, b2] = b;
  const entra = pop(f, b0);
  const vel = modo === "gira" ? 14 + 10 * cl((f - b0) / 30) : 22;
  const giro = f * vel;
  const cx = 500, cy = 560, r = 270, px = 790, py = 860;
  let ang = 0;
  if (modo === "gira") ang = interpolate(f, [b2, b2 + 12, b2 + 26], [4, 16, 10], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  else {
    // salta de pista en pista: cada 9 cuadros un destino nuevo, con frenada
    const paso = 9, k = Math.max(0, Math.floor((f - b0) / paso)), t = cl(((f - b0) % paso) / 5);
    const pistas = [3, 21, 9, 26, 14, 2, 18, 24, 6];
    const de = pistas[k % pistas.length], a = pistas[(k + 1) % pistas.length];
    ang = f < b0 ? 4 : de + (a - de) * Easing.out(Easing.cubic)(t);
  }
  const esc = 0.55 + 0.45 * entra;
  return (
    <svg width={960} height={860} viewBox="0 0 960 860" style={{ overflow: "visible" }}>
      <g transform={`translate(480 460) scale(${esc}) translate(-480 -460)`} opacity={cl(entra * 1.4)}>
        <rect x={150} y={180} width={700} height={800} rx={46} fill={T.caja} stroke={T.tinta} strokeWidth={8} />
        {[[195, 225], [805, 225], [195, 935], [805, 935]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={12} fill={T.cajaClaro} stroke={T.tinta} strokeWidth={4} />)}
        <Plato cx={cx} cy={cy} r={r} giro={giro} desenfoque={cl((vel - 12) / 12)} />
        <Brazo px={px} py={py} ang={ang} largo={300} />
        {modo === "busca" && f >= b0 && (
          // destellos donde el cabezal encuentra un dato
          <g>{[0, 1, 2].map((i) => {
            const t0 = b0 + 6 + i * 9, k = cl(1 - (f - t0) / 10);
            return f >= t0 && k > 0 ? <circle key={i} cx={cx + 160 - i * 60} cy={cy - 120 + i * 70} r={18 + 30 * (1 - k)} fill="none" stroke={T.naranja} strokeWidth={6} opacity={k} /> : null;
          })}</g>
        )}
      </g>
    </svg>
  );
};

const Cabezal: React.FC<{ f: number; b: number[] }> = ({ f, b }) => {
  const [b0, b1] = b;
  const entra = pop(f, b0), pelo = pop(f, b1);
  const vib = Math.sin(f * 1.7) * 1.2;
  const sup = 640;                                  // superficie del plato
  return (
    <svg width={960} height={860} viewBox="0 0 960 860" style={{ overflow: "visible" }}>
      {/* el pelo visto de frente: un círculo enorme que entra desde abajo a la izquierda */}
      {f >= b1 && (
        <g transform={`translate(${-40 - 260 * (1 - pelo)} ${80 + 380 * (1 - pelo)})`} opacity={cl(pelo * 1.4)}>
          <circle cx={300} cy={330} r={330} fill="#5A3B2A" stroke={T.tinta} strokeWidth={8} />
          <circle cx={240} cy={260} r={210} fill="#6E4A35" />
          <circle cx={200} cy={210} r={90} fill="#83593F" />
          <text x={250} y={360} fontFamily={F.titulo} fontSize={58} fill={T.marfil} textAnchor="middle">un pelo</text>
          <text x={250} y={420} fontFamily={F.titulo} fontSize={40} fill={T.marfil} opacity={0.85} textAnchor="middle">≈ 70.000 nm</text>
        </g>
      )}
      <g opacity={cl(entra * 1.4)} transform={`translate(0 ${(1 - entra) * 60})`}>
        {/* superficie del plato, con marcas que pasan rápido */}
        <rect x={60} y={sup} width={900} height={120} rx={18} fill={T.acero1} stroke={T.tinta} strokeWidth={6} />
        {Array.from({ length: 9 }).map((_, i) => {
          const x = 80 + ((i * 120 - f * 38) % 880 + 880) % 880;
          return <rect key={i} x={x} y={sup + 30} width={70} height={8} rx={4} fill={T.acero2} opacity={0.6} />;
        })}
        {/* cabezal: flota a una rendija mínima del plato */}
        <g transform={`translate(0 ${vib})`}>
          <rect x={560} y={330} width={340} height={56} rx={14} fill={T.marfil} stroke={T.tinta} strokeWidth={6} />
          <path d="M 680 386 L 800 386 L 782 586 L 698 586 Z" fill={T.marfil} stroke={T.tinta} strokeWidth={6} strokeLinejoin="round" />
          <rect x={668} y={584} width={144} height={48} rx={8} fill={T.naranja} stroke={T.tinta} strokeWidth={6} />
        </g>
        {/* lupa sobre la rendija */}
        <circle cx={740} cy={636} r={44} fill="none" stroke={T.naranja} strokeWidth={6} />
        <line x1={772} y1={668} x2={808} y2={704} stroke={T.naranja} strokeWidth={9} strokeLinecap="round" />
        <line x1={740} y1={680} x2={740} y2={790} stroke={T.naranja} strokeWidth={5} strokeDasharray="10 8" />
        <text x={740} y={846} fontFamily={F.titulo} fontSize={52} fill={C.texto} textAnchor="middle">≈ 5 nm de distancia</text>
      </g>
    </svg>
  );
};

const DiscoRigido: React.FC<PropsEscena> = ({ p, b }) => {
  const f = useCurrentFrame();
  const modo = txt(p, "modo", "gira");
  const etiqueta = txt(p, "pildora", "");
  const tPill = modo === "cabezal" ? b[2] : b[1];
  const kPill = pop(f, tPill ?? 9999);
  const extra = txt(p, "extra", "");
  const kExtra = pop(f, b[2] ?? 9999);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 0, top: 0, width: 960, height: 860 }}>
        {modo === "cabezal" ? <Cabezal f={f} b={b} /> : <VistaSuperior f={f} b={b} modo={modo} />}
      </div>
      {etiqueta && f >= (tPill ?? 9999) && (
        <div style={{ position: "absolute", left: 0, right: 0, top: modo === "cabezal" ? 30 : 30, display: "flex", justifyContent: "center", transform: `scale(${kPill})` }}>
          <Pildora fondo={C.acento} color={C.acentoTexto} tam={44}>{etiqueta}</Pildora>
        </div>
      )}
      {extra && modo !== "cabezal" && f >= (b[2] ?? 9999) && (
        <div style={{ position: "absolute", left: 0, right: 0, top: 120, display: "flex", justifyContent: "center", transform: `scale(${kExtra})` }}>
          <Pildora tam={38}>{extra}</Pildora>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const discoRigido: DefEscena = {
  C: DiscoRigido,
  momentos: 3,
  sonidos: (p) => {
    const modo = String((p as Record<string, unknown>).modo ?? "gira");
    if (modo === "cabezal") return [[0, "whoosh", 0.3], [1, "golpe", 0.3], [2, "pop", 0.3]];
    if (modo === "busca") return [[0, "tic", 0.25], [1, "pop", 0.3], [2, "tecla", 0.3]];
    return [[0, "whoosh", 0.3], [1, "pop", 0.3], [2, "clic", 0.3]];
  },
};
