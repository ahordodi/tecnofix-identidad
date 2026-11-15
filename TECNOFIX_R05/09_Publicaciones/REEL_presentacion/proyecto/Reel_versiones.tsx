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
// No está siempre: aparece en momentos clave (saludo, reacciones y cierre), entrando y saliendo por los bordes.
const FIXIE = { cuadros: 990, w: 1024, h: 1290 };
type Tramo = { desde: number; hasta: number; x: number; y: number; esc: number; lado: "abajo" | "izq" | "der" };
const TRAMOS: Tramo[] = [
  { desde: 0, hasta: 152, x: 120, y: 930, esc: 0.76, lado: "abajo" },     // saludo, grande
  { desde: 238, hasta: 302, x: 640, y: 1430, esc: 0.46, lado: "der" },    // «¿…como un avión?»
  { desde: 386, hasta: 440, x: -10, y: 1320, esc: 0.52, lado: "izq" },    // «¡y muchas cosas más!»
  { desde: 644, hasta: 786, x: 660, y: 1400, esc: 0.5, lado: "der" },     // «consejos… en el taller»
  { desde: 789, hasta: 990, x: 0, y: 1260, esc: 0.55, lado: "abajo" },    // cierre: Seguinos / WhatsApp
];
const FixieTrack: React.FC = () => {
  const f = useCurrentFrame();
  if (f >= FIXIE.cuadros) return null;
  const t = TRAMOS.find((r) => f >= r.desde && f < r.hasta);
  if (!t) return null;
  const ent = f - t.desde < 2 && t.desde === 0 ? 1 : spring({ frame: f - t.desde, fps: 30, config: { damping: 15, stiffness: 140 } });
  const sal = t.hasta >= FIXIE.cuadros ? 0 : interpolate(f, [t.hasta - 9, t.hasta], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const fuera = Math.max(1 - (t.desde === 0 ? spring({ frame: f - 2, fps: 30, config: { damping: 14, stiffness: 120 } }) : ent), sal);
  const w = FIXIE.w * t.esc, h = FIXIE.h * t.esc;
  const dx = t.lado === "der" ? fuera * (1080 - t.x + 40) : t.lado === "izq" ? -fuera * (t.x + w + 40) : 0;
  const dy = t.lado === "abajo" ? fuera * (1960 - t.y) : 0;
  return (
    <div style={{ position: "absolute", left: t.x + dx, top: t.y + dy, width: w, height: h, filter: "drop-shadow(0 18px 26px rgba(10,20,30,0.35))" }}>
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
    <SinPantallaCompleta><FixieTrack /></SinPantallaCompleta>
    {HAY_VOZ && <Audio src={staticFile(VOZ_ARCHIVO)} />}
    {EFECTOS.map((x, k) => (
      <Sequence key={k} from={Math.max(0, x.en)} durationInFrames={60} layout="none">
        <Audio src={staticFile(`sonidos/${x.s}.wav`)} volume={x.vol} />
      </Sequence>
    ))}
  </AbsoluteFill>
);
