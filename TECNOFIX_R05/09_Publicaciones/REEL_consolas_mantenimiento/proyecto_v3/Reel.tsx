import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame } from "remotion";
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

// Fixie animado por código (herramientas/fixie_anim.py): una secuencia PNG con transparencia que arranca después de la intro.
const FIXIE = { inicio: 192, cuadros: 1056, x: 10, y: 1150, w: 640, h: 780 };
const FixieTrack: React.FC = () => {
  const i = useCurrentFrame() - FIXIE.inicio;
  if (i < 0 || i >= FIXIE.cuadros) return null;
  const luz = Math.min(1, i / 12);
  return (
    <>
      <div style={{ position: "absolute", left: FIXIE.x + 20, top: FIXIE.y + 40, width: FIXIE.w - 40, height: FIXIE.h - 60, opacity: luz, background: "radial-gradient(ellipse at 50% 45%, rgba(240,138,37,0.22) 0%, rgba(247,244,237,0.08) 45%, rgba(0,0,0,0) 70%)" }} />
      <Img src={staticFile(`fixie/${String(i).padStart(4, "0")}.png`)} style={{ position: "absolute", left: FIXIE.x, top: FIXIE.y, width: FIXIE.w, height: FIXIE.h }} />
    </>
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
