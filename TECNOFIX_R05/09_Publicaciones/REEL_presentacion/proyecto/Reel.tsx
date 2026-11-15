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

// Fixie animado por código (herramientas/fixie_anim.py): secuencia PNG con transparencia (escala 0,8 del rig).
// En el saludo está grande y centrado; al pasar a la segunda frase se achica y se va a la esquina.
const FIXIE = { cuadros: 990, w: 1024, h: 1290 };
const FixieTrack: React.FC = () => {
  const f = useCurrentFrame();
  if (f >= FIXIE.cuadros) return null;
  const k = interpolate(f, [140, 158], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
  const entra = spring({ frame: f - 2, fps: 30, config: { damping: 14, stiffness: 120 } });
  const esc = 0.76 + (0.625 - 0.76) * k;
  const x = 60 + (10 - 60) * k, y = 930 + (1150 - 930) * k + (1 - entra) * 500;
  return (
    <div style={{ position: "absolute", left: x, top: y, width: FIXIE.w * esc, height: FIXIE.h * esc }}>
      <div style={{ position: "absolute", inset: "6% 8% 12% 8%", background: "radial-gradient(ellipse at 50% 45%, rgba(240,138,37,0.22) 0%, rgba(247,244,237,0.08) 45%, rgba(0,0,0,0) 70%)" }} />
      <Img src={staticFile(`fixie/${String(f).padStart(4, "0")}.png`)} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%" }} />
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
    {CON_PERSONAJE && <SinPantallaCompleta><FixieTrack /></SinPantallaCompleta>}
    {HAY_VOZ && <Audio src={staticFile(VOZ_ARCHIVO)} />}
    {EFECTOS.map((x, k) => (
      <Sequence key={k} from={Math.max(0, x.en)} durationInFrames={60} layout="none">
        <Audio src={staticFile(`sonidos/${x.s}.wav`)} volume={x.vol} />
      </Sequence>
    ))}
  </AbsoluteFill>
);
