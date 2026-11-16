import React from "react";
import { AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import "./motor/fuentes";
import { C, CON_PERSONAJE, PLAN, SUBTITULOS } from "./motor/actual";
import { Escena, Semitono } from "./motor/Escena";
import { Fondo } from "./motor/Fondo";
import { Lienzo } from "./motor/Lienzo";
import { CAMBIOS_POSE, EFECTOS, ESCENAS, HAY_VOZ, T, VOZ_ARCHIVO, corte } from "./motor/linea";
import { Personaje } from "./motor/Personaje";
import { SubtitulosBloque, SubtitulosLinea } from "./motor/Subtitulos";

const SIN_SUBTITULOS = PLAN.frases.map((f, i) => (f.sinSubtitulos ? i : -1)).filter((i) => i >= 0);

// el personaje se esconde durante las escenas a pantalla completa (la intro ya lo muestra)
const SinPantallaCompleta: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  const tapado = ESCENAS.some((e) => PLAN.frases[e.i].escena?.pantallaCompleta && f >= e.ini && f < e.ini + e.dur);
  return tapado ? null : <>{children}</>;
};

// Fixie animado por código: secuencia PNG (640×780, escala 0,5) que arranca después de la intro.
// Solo aparece en momentos clave, entrando y saliendo por el costado.
const FIXIE = { inicio: 192, cuadros: 1056, w: 640, h: 780 };
const TRAMOS = [
  { desde: 345, hasta: 474, x: 600, y: 1400, esc: 0.75, lado: "der" },   // más calor, ruido y apagones
  { desde: 878, hasta: 1000, x: -20, y: 1400, esc: 0.75, lado: "izq" },  // ¿alcanza con soplar?
  { desde: 1103, hasta: 1246, x: 0, y: 1330, esc: 0.85, lado: "abajo" }, // cierre
];
const FixieTrack: React.FC = () => {
  const f = useCurrentFrame();
  const i = f - FIXIE.inicio;
  const t = TRAMOS.find((r) => f >= r.desde && f < r.hasta);
  if (!t || i < 0 || i >= FIXIE.cuadros) return null;
  const ent = spring({ frame: f - t.desde, fps: 30, config: { damping: 15, stiffness: 140 } });
  const sal = t.hasta >= FIXIE.inicio + FIXIE.cuadros - 2 ? 0 : interpolate(f, [t.hasta - 9, t.hasta], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const fuera = Math.max(1 - ent, sal);
  const w = FIXIE.w * t.esc, h = FIXIE.h * t.esc;
  const dx = t.lado === "der" ? fuera * (1080 - t.x + 40) : t.lado === "izq" ? -fuera * (t.x + w + 40) : 0;
  const dy = t.lado === "abajo" ? fuera * (1960 - t.y) : 0;
  return (
    <div style={{ position: "absolute", left: t.x + dx, top: t.y + dy, width: w, height: h, filter: "drop-shadow(0 18px 26px rgba(0,0,0,0.35))" }}>
      <Img src={staticFile(`fixie/${String(i).padStart(4, "0")}.png`)} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%" }} />
    </div>
  );
};

export const Reel: React.FC = () => (
  <AbsoluteFill style={{ background: C.fondo }}>
    <Fondo />
    {ESCENAS.map((e) => {
      const Comp = e.def?.C;
      if (!Comp) return null;
      return (
        <Sequence key={e.i} from={e.ini} durationInFrames={Math.max(1, e.dur)} name={`${e.i + 1}. ${PLAN.frases[e.i].escena?.tipo}`}>
          <Escena dur={e.dur} entrada={e.i === 0 ? "corte" : e.entrada} salida={e.salida}>
            {PLAN.frases[e.i].escena?.pantallaCompleta ? (
              <Comp p={e.p} b={e.b} dur={e.dur} palabras={e.palabras} i={e.i} />
            ) : (
              <Lienzo>
                <Comp p={e.p} b={e.b} dur={e.dur} palabras={e.palabras} i={e.i} />
              </Lienzo>
            )}
          </Escena>
        </Sequence>
      );
    })}
    {/* la transición de semitono tapa solo la escena: los subtítulos y el personaje siguen encima */}
    {ESCENAS.filter((e) => e.entrada === "semitono").map((e) => (
      <Semitono key={e.i} centro={corte(e.i)} />
    ))}
    {SUBTITULOS === "linea" && <SubtitulosLinea frases={T.frases} sin={SIN_SUBTITULOS} />}
    {SUBTITULOS === "bloque" && <SubtitulosBloque frases={T.frases} sin={SIN_SUBTITULOS} />}
    <SinPantallaCompleta><FixieTrack /></SinPantallaCompleta>
    {HAY_VOZ && <Audio src={staticFile(VOZ_ARCHIVO)} />}
    {EFECTOS.map((x, k) => (
      <Sequence key={k} from={Math.max(0, x.en)} durationInFrames={60} layout="none">
        <Audio src={staticFile(`sonidos/${x.s}.wav`)} volume={x.vol} />
      </Sequence>
    ))}
  </AbsoluteFill>
);
