import React from "react";
import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { C, ESTILO, SUAVE } from "./actual";
import { alfa } from "./estilos";

const W = 1080, H = 1920;

/** Dibujos de fondo (estilo.motivo). Todos se mueven muy despacio para que el fondo nunca quede muerto. */
const Motivo: React.FC<{ f: number }> = ({ f }) => {
  const m = ESTILO.motivo ?? "ninguno";
  const L = C.linea;
  if (m === "plano") {
    // cuadrícula de plano técnico: líneas finas cada 40 px y gruesas cada 200 px, cotas y un círculo de referencia
    const d = (f * 0.35) % 200;
    const finas: React.ReactNode[] = [], gruesas: React.ReactNode[] = [];
    for (let x = -200; x <= W + 200; x += 40) (x % 200 === 0 ? gruesas : finas).push(<line key={`x${x}`} x1={x + d} y1={0} x2={x + d} y2={H} />);
    for (let y = -200; y <= H + 200; y += 40) (y % 200 === 0 ? gruesas : finas).push(<line key={`y${y}`} x1={0} y1={y + d} x2={W} y2={y + d} />);
    return (
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <g stroke={L} strokeOpacity={0.16} strokeWidth={1}>{finas}</g>
        <g stroke={L} strokeOpacity={0.3} strokeWidth={2}>{gruesas}</g>
        <g fill="none" stroke={L} strokeOpacity={0.35} strokeWidth={2}>
          <circle cx={900} cy={1650} r={150} strokeDasharray="10 8" transform={`rotate(${f * 0.3} 900 1650)`} />
          <line x1={740} y1={1650} x2={1060} y2={1650} /><line x1={900} y1={1490} x2={900} y2={1810} />
          <path d="M 60 140 L 60 110 L 420 110 L 420 140 M 60 125 L 420 125" />
        </g>
        <text x={240} y={98} fill={L} fillOpacity={0.5} fontSize={22} textAnchor="middle" fontFamily="monospace">360 mm</text>
      </svg>
    );
  }
  if (m === "circuito") {
    // pistas de placa con vías; un pulso de luz del color de acento recorre cada pista
    const pistas = [
      "M -20 300 H 220 L 300 380 H 520 L 580 320 H 1100",
      "M -20 1500 H 160 L 240 1420 H 480 L 540 1480 H 820 L 900 1400 H 1100",
      "M 120 -20 V 160 L 200 240 V 620 L 140 680 V 900",
      "M 980 -20 V 420 L 900 500 V 760 L 960 820 V 1100",
      "M -20 1780 H 300 L 380 1700 H 700 L 760 1760 H 1100",
      "M 60 1100 H 240 L 300 1160 V 1300",
      "M 1100 1240 H 860 L 800 1180 H 640",
    ];
    const vias = [[300, 380], [580, 320], [240, 1420], [540, 1480], [200, 240], [900, 500], [380, 1700], [760, 1760], [300, 1300], [640, 1180], [140, 680], [960, 820]];
    return (
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <g fill="none" stroke={L} strokeOpacity={0.55} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round">
          {pistas.map((p, i) => <path key={i} d={p} />)}
        </g>
        <g fill="none" stroke={C.acento} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round">
          {pistas.map((p, i) => (
            <path key={i} d={p} pathLength={1000} strokeDasharray="70 930" strokeDashoffset={-((f * 6 + i * 173) % 1000)} strokeOpacity={0.55} />
          ))}
        </g>
        {vias.map(([x, y], i) => (
          <g key={i}>
            <circle cx={x} cy={y} r={14} fill={C.fondo} stroke={L} strokeOpacity={0.8} strokeWidth={5} />
            <circle cx={x} cy={y} r={5} fill={L} fillOpacity={0.8} />
          </g>
        ))}
      </svg>
    );
  }
  if (m === "perforado") {
    // panel perforado de taller (pegboard): agujeros en rejilla con una leve luz que pasa
    const luz = 300 + ((f * 4) % (H + 600)) - 300;
    return (
      <AbsoluteFill>
        <AbsoluteFill style={{ backgroundImage: `radial-gradient(circle 9px at 30px 30px, ${alfa(L, 0.95)} 0 8px, ${alfa(L, 0)} 9px)`, backgroundSize: "60px 60px", backgroundPosition: `0 ${(f * 0.25) % 60}px` }} />
        <AbsoluteFill style={{ background: `linear-gradient(170deg, transparent ${luz - 300}px, ${alfa("#FFFFFF", 0.18)} ${luz}px, transparent ${luz + 300}px)` }} />
      </AbsoluteFill>
    );
  }
  if (m === "rayas") {
    // franjas diagonales anchas que se desplazan
    const d = (f * 1.2) % 160;
    return <AbsoluteFill style={{ backgroundImage: `repeating-linear-gradient(135deg, ${alfa(L, 0.55)} 0 40px, transparent 40px 160px)`, backgroundPosition: `${d}px 0`, opacity: 0.6 }} />;
  }
  if (m === "puntos") {
    // semitono: puntos que crecen hacia las esquinas
    return (
      <AbsoluteFill style={{ backgroundImage: `radial-gradient(circle 5px, ${alfa(C.acento, 0.35)} 0 4px, transparent 5px)`, backgroundSize: "34px 34px", backgroundPosition: `${(f * 0.3) % 34}px 0`,
        WebkitMaskImage: "radial-gradient(ellipse 120% 70% at 50% 50%, transparent 45%, black 100%)", maskImage: "radial-gradient(ellipse 120% 70% at 50% 50%, transparent 45%, black 100%)" }} />
    );
  }
  return null;
};

/** Fondo del estilo: degradado con manchas de luz que se mueven despacio (suave) o liso con grano (marcado), más su motivo. */
export const Fondo: React.FC = () => {
  const f = useCurrentFrame();
  const m = (cx: number, cy: number, r: number, color: string, a: number) => `radial-gradient(circle ${r}px at ${cx}px ${cy}px, ${alfa(color, a)} 0%, ${alfa(color, 0)} 100%)`;
  const [m1, m2, m3] = [C.manchas[0] ?? C.fondo2, C.manchas[1] ?? C.fondo, C.manchas[2] ?? C.manchas[0] ?? C.fondo2];
  const capas = SUAVE
    ? [
        m(820 + 70 * Math.sin(f / 95), 1480 + 90 * Math.cos(f / 120), 980, m1, 0.7),
        m(260 + 90 * Math.cos(f / 105), 520 + 70 * Math.sin(f / 85), 860, m2, 0.85),
        m(980 + 40 * Math.sin(f / 70), 260 + 50 * Math.cos(f / 90), 620, m3, 0.5),
      ]
    : [m(540, 900, 1100, m2, 0.35)];
  return (
    <AbsoluteFill style={{ background: `linear-gradient(170deg, ${C.fondo} 0%, ${C.fondo2} 100%)` }}>
      <AbsoluteFill style={{ backgroundImage: capas.join(",") }} />
      <Motivo f={f} />
      {ESTILO.grano > 0 && (
        <AbsoluteFill
          style={{
            backgroundImage: `url(${staticFile("texturas/grano.png")})`,
            backgroundSize: "512px 512px",
            opacity: ESTILO.grano,
            mixBlendMode: "multiply",
          }}
        />
      )}
    </AbsoluteFill>
  );
};
