// Escena a pantalla completa que reproduce un vídeo (la intro animada del robot). Si la frase dura menos
// que el vídeo, lo acelera para que entre entero; si dura más, se queda en su último fotograma.
import React from "react";
import { AbsoluteFill, OffthreadVideo, interpolate, staticFile, useCurrentFrame } from "remotion";
import { F } from "../motor/estilos";
import type { DefEscena, PropsEscena } from "../tipos";
import { txt } from "../escenas/util";

const IntroVideo: React.FC<PropsEscena> = ({ p, dur }) => {
  const largo = Number((p as Record<string, unknown>).largo ?? 180);
  const rate = Math.max(1, largo / Math.max(1, dur));
  const f = useCurrentFrame();
  const corte = Math.round(dur * Number((p as Record<string, unknown>).cambio ?? 0.6));
  const fin = Math.min(dur, largo / rate) - 16;   // el rótulo se va antes del cierre en círculo
  const rotulo = (texto: string, desde: number, hasta: number) => {
    const op = interpolate(f, [desde, desde + 6, hasta - 5, hasta], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    const y = interpolate(f, [desde, desde + 8], [24, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    return (
      <div style={{ position: "absolute", left: 70, right: 70, top: 1500, textAlign: "center", fontFamily: F.titulo, fontWeight: 700, fontSize: 82, lineHeight: 1.08, letterSpacing: -1.5, color: "#142C3A", opacity: op, transform: `translateY(${y}px)` }}>
        {texto.split("/").map((l, k) => (<div key={k}>{l.trim()}</div>))}
      </div>
    );
  };
  return (
    <AbsoluteFill style={{ background: "#142C3A" }}>
      <OffthreadVideo src={staticFile(txt(p, "video", "video/intro.mp4"))} muted playbackRate={rate} style={{ width: 1080, height: 1920 }} />
      {rotulo(txt(p, "texto1", ""), 8, corte)}
      {rotulo(txt(p, "texto2", ""), corte, fin)}
    </AbsoluteFill>
  );
};

export const introVideo: DefEscena = {
  C: IntroVideo,
  momentos: 6,
  sonidos: () => [
    [0, "swoosh", 0.3],
    [1, "salto", 0.4],
    [2, "pop", 0.35],
    [3, "idea", 0.4],
    [4, "aire", 0.4],
    [5, "ding", 0.35],
  ],
};
