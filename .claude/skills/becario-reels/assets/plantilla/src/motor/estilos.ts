// Estilos visuales. Cada estilo define colores con nombre de uso (no "azul" sino "acento"), fuentes y
// la "familia" de acabado: "suave" (tarjetas blancas con sombra difusa y fondo con manchas de luz) o
// "marcado" (tarjetas con borde grueso y sombra dura, fondo liso con grano).
// Las escenas solo usan estos nombres, así que cualquier escena funciona con cualquier estilo.

export type Fuente = { archivo: string; peso: number };
export type Estilo = {
  nombre: string;
  familia: "suave" | "marcado";
  colores: {
    fondo: string; // color base del fondo
    fondo2: string; // segundo tono del degradado
    manchas: string[]; // manchas de luz que se mueven despacio (familia suave)
    texto: string; // texto principal sobre el fondo
    suave: string; // texto secundario
    acento: string; // color de marca: palabras clave, botones, detalles
    acentoTexto: string; // texto encima del acento
    tarjeta: string; // fondo de las tarjetas
    tarjetaTexto: string;
    linea: string; // separadores y huecos vacíos
    oscuro: string; // paneles oscuros (código, ventanas)
    oscuroTexto: string;
    borde: string; // borde de tarjetas (familia marcado)
    exito: string;
    error: string;
  };
  fuentes: {
    titulo: Fuente; // titulares
    texto: Fuente[]; // subtítulos y textos (varios pesos)
    mano: Fuente; // anotaciones a mano y palabras de énfasis
    mono: Fuente[]; // código
  };
  /** Tamaño de las letras del título respecto a Poppins (las condensadas como Anton necesitan más). */
  escalaTitulo: number;
  grano: number; // opacidad de la textura de papel (0–1)
  /** Dibujo de fondo que se mueve despacio: "plano" (cuadrícula de plano técnico), "circuito" (pistas de placa
   *  con pulsos de luz), "perforado" (panel de herramientas), "rayas" (franjas diagonales), "puntos" (semitono)
   *  o "ninguno". El color sale de `colores.linea`. */
  motivo?: Motivo;
};
export type Motivo = "ninguno" | "plano" | "circuito" | "perforado" | "rayas" | "puntos";

const MONO: Fuente[] = [
  { archivo: "fuentes/jetbrains-mono-latin-400-normal.woff2", peso: 400 },
  { archivo: "fuentes/jetbrains-mono-latin-700-normal.woff2", peso: 700 },
];
const MANO: Fuente = { archivo: "fuentes/caveat-latin-700-normal.woff2", peso: 700 };
const fu = (n: string, p: number): Fuente => ({ archivo: `fuentes/${n}-latin-${p}-normal.woff2`, peso: p });
// Colores de TECNOFIX (manual R05): tinta, marfil y naranja.
const TX = { tinta: "#142C3A", tinta2: "#0F2230", marfil: "#F7F4ED", naranja: "#F08A25", acero: "#B7C3C9" };

export const ESTILOS: Record<string, Estilo> = {
  nube: {
    nombre: "nube",
    familia: "suave",
    colores: {
      fondo: "#EEF0FF",
      fondo2: "#E1E5FF",
      manchas: ["#D6CEFF", "#CBE2FF", "#FFFFFF"],
      texto: "#1C1F3A",
      suave: "#5A5F86",
      acento: "#6157F5",
      acentoTexto: "#FFFFFF",
      tarjeta: "#FFFFFF",
      tarjetaTexto: "#1C1F3A",
      linea: "#E3E5F5",
      oscuro: "#171A33",
      oscuroTexto: "#E9EBFA",
      borde: "#1C1F3A",
      exito: "#22B07D",
      error: "#E5484D",
    },
    fuentes: {
      titulo: { archivo: "fuentes/manrope-latin-800-normal.woff2", peso: 800 },
      texto: [
        { archivo: "fuentes/manrope-latin-600-normal.woff2", peso: 600 },
        { archivo: "fuentes/manrope-latin-800-normal.woff2", peso: 800 },
      ],
      mano: MANO,
      mono: MONO,
    },
    escalaTitulo: 1,
    grano: 0.25,
  },
  noche: {
    nombre: "noche",
    familia: "suave",
    colores: {
      fondo: "#0E1120",
      fondo2: "#1A1F3D",
      manchas: ["#2B3A88", "#5A2A72", "#14324F"],
      texto: "#F3F4FB",
      suave: "#A9B0CF",
      acento: "#B8F34B",
      acentoTexto: "#0E1120",
      tarjeta: "#1C2242",
      tarjetaTexto: "#F3F4FB",
      linea: "#2D3664",
      oscuro: "#090C18",
      oscuroTexto: "#E8EBF7",
      borde: "#F3F4FB",
      exito: "#3DDC97",
      error: "#FF6B6B",
    },
    fuentes: {
      titulo: { archivo: "fuentes/space-grotesk-latin-700-normal.woff2", peso: 700 },
      texto: [
        { archivo: "fuentes/inter-latin-600-normal.woff2", peso: 600 },
        { archivo: "fuentes/inter-latin-800-normal.woff2", peso: 800 },
      ],
      mano: MANO,
      mono: MONO,
    },
    escalaTitulo: 1.02,
    grano: 0.12,
  },
  menta: {
    nombre: "menta",
    familia: "marcado",
    colores: {
      fondo: "#DDF3EA",
      fondo2: "#D2EEE2",
      manchas: ["#C6EBDB", "#FFFFFF"],
      texto: "#0D3B35",
      suave: "#4E7A72",
      acento: "#FF4F7B",
      acentoTexto: "#FFFFFF",
      tarjeta: "#FFFFFF",
      tarjetaTexto: "#0D3B35",
      linea: "#CFE5DC",
      oscuro: "#0D3B35",
      oscuroTexto: "#E6F6F0",
      borde: "#0D3B35",
      exito: "#1FA971",
      error: "#E5484D",
    },
    fuentes: {
      titulo: { archivo: "fuentes/bricolage-grotesque-latin-800-normal.woff2", peso: 800 },
      texto: [
        { archivo: "fuentes/dm-sans-latin-600-normal.woff2", peso: 600 },
        { archivo: "fuentes/dm-sans-latin-800-normal.woff2", peso: 800 },
      ],
      mano: MANO,
      mono: MONO,
    },
    escalaTitulo: 1,
    grano: 0.55,
  },
  limon: {
    nombre: "limon",
    familia: "marcado",
    colores: {
      fondo: "#FFE94A",
      fondo2: "#FFE23B",
      manchas: ["#FFF27A", "#FFFFFF"],
      texto: "#141414",
      suave: "#59511C",
      acento: "#2F5BFF",
      acentoTexto: "#FFFFFF",
      tarjeta: "#FFFFFF",
      tarjetaTexto: "#141414",
      linea: "#EBD94A",
      oscuro: "#141414",
      oscuroTexto: "#F5F5F5",
      borde: "#141414",
      exito: "#12A150",
      error: "#E5484D",
    },
    fuentes: {
      titulo: { archivo: "fuentes/anton-latin-400-normal.woff2", peso: 400 },
      texto: [
        { archivo: "fuentes/inter-latin-600-normal.woff2", peso: 600 },
        { archivo: "fuentes/inter-latin-800-normal.woff2", peso: 800 },
      ],
      mano: MANO,
      mono: MONO,
    },
    escalaTitulo: 1.12,
    grano: 0.45,
  },
  pizarra: {
    nombre: "pizarra",
    familia: "marcado",
    colores: {
      fondo: "#1E2B25",
      fondo2: "#22322B",
      manchas: ["#2A3D35", "#1A2620"],
      texto: "#F1EFE4",
      suave: "#B6C0B2",
      acento: "#FFD449",
      acentoTexto: "#1E2B25",
      tarjeta: "#26372F",
      tarjetaTexto: "#F1EFE4",
      linea: "#3A4E44",
      oscuro: "#141D19",
      oscuroTexto: "#ECEADF",
      borde: "#F1EFE4",
      exito: "#7DDB8F",
      error: "#FF7F6B",
    },
    fuentes: {
      titulo: { archivo: "fuentes/archivo-black-latin-400-normal.woff2", peso: 400 },
      texto: [
        { archivo: "fuentes/archivo-latin-600-normal.woff2", peso: 600 },
        { archivo: "fuentes/archivo-latin-800-normal.woff2", peso: 800 },
      ],
      mano: MANO,
      mono: MONO,
    },
    escalaTitulo: 0.95,
    grano: 0.5,
  },

  // ---- Estilos TECNOFIX: misma paleta de marca con acabados distintos, para alternar entre reels ----
  plano: {
    nombre: "plano",
    familia: "marcado",
    colores: {
      fondo: "#1D4F73", fondo2: "#17425F", manchas: ["#2A6390", "#1A4867"],
      texto: TX.marfil, suave: "#C6D8E4", acento: TX.naranja, acentoTexto: TX.tinta,
      tarjeta: "#21587F", tarjetaTexto: TX.marfil, linea: "#7FA9C7", oscuro: "#123650", oscuroTexto: TX.marfil,
      borde: "#E8F1F7", exito: "#7DDB8F", error: "#FF7F6B",
    },
    fuentes: { titulo: fu("chakra-petch", 700), texto: [fu("rubik", 500), fu("rubik", 700)], mano: MANO, mono: MONO },
    escalaTitulo: 1.02,
    grano: 0.1,
    motivo: "plano",
  },
  taller: {
    nombre: "taller",
    familia: "marcado",
    colores: {
      fondo: "#EFE9DD", fondo2: "#E6DECD", manchas: ["#F7F4ED", "#E0D6C2"],
      texto: TX.tinta, suave: "#4E6371", acento: TX.naranja, acentoTexto: TX.tinta,
      tarjeta: TX.marfil, tarjetaTexto: TX.tinta, linea: "#CFC4AE", oscuro: TX.tinta, oscuroTexto: TX.marfil,
      borde: TX.tinta, exito: "#1FA971", error: "#D9442E",
    },
    fuentes: { titulo: fu("archivo-black", 400), texto: [fu("archivo", 600), fu("archivo", 800)], mano: MANO, mono: MONO },
    escalaTitulo: 0.95,
    grano: 0.5,
    motivo: "perforado",
  },
  circuito: {
    nombre: "circuito",
    familia: "suave",
    colores: {
      fondo: "#0C2B2A", fondo2: "#08201F", manchas: ["#124240", "#1B3A2E", "#3A2F1E"],
      texto: TX.marfil, suave: "#A9C5BF", acento: TX.naranja, acentoTexto: TX.tinta,
      tarjeta: "#123634", tarjetaTexto: TX.marfil, linea: "#2E6A5F", oscuro: "#061716", oscuroTexto: TX.marfil,
      borde: TX.marfil, exito: "#4BE3A2", error: "#FF6B6B",
    },
    fuentes: { titulo: fu("chakra-petch", 700), texto: [fu("inter", 600), fu("inter", 800)], mano: MANO, mono: MONO },
    escalaTitulo: 1.02,
    grano: 0.1,
    motivo: "circuito",
  },
  naranja: {
    nombre: "naranja",
    familia: "marcado",
    colores: {
      fondo: TX.naranja, fondo2: "#E57D17", manchas: ["#F59A42", "#FFFFFF"],
      texto: TX.tinta, suave: "#5A3510", acento: TX.tinta, acentoTexto: TX.marfil,
      tarjeta: TX.marfil, tarjetaTexto: TX.tinta, linea: "#F7A85A", oscuro: TX.tinta, oscuroTexto: TX.marfil,
      borde: TX.tinta, exito: "#12804A", error: "#B3261E",
    },
    fuentes: { titulo: fu("barlow-condensed", 800), texto: [fu("rubik", 500), fu("rubik", 700)], mano: MANO, mono: MONO },
    escalaTitulo: 1.18,
    grano: 0.4,
    motivo: "rayas",
  },
  marfil: {
    nombre: "marfil",
    familia: "suave",
    colores: {
      fondo: TX.marfil, fondo2: "#EEE8DC", manchas: ["#FBE3C8", "#DCE7EC", "#FFFFFF"],
      texto: TX.tinta, suave: "#56707F", acento: TX.naranja, acentoTexto: TX.tinta,
      tarjeta: "#FFFFFF", tarjetaTexto: TX.tinta, linea: "#E3DCCD", oscuro: TX.tinta, oscuroTexto: TX.marfil,
      borde: TX.tinta, exito: "#1FA971", error: "#D9442E",
    },
    fuentes: { titulo: fu("rubik", 800), texto: [fu("rubik", 500), fu("rubik", 700)], mano: MANO, mono: MONO },
    escalaTitulo: 1,
    grano: 0.2,
    motivo: "puntos",
  },
  tinta: {
    nombre: "tinta",
    familia: "suave",
    colores: {
      fondo: TX.tinta, fondo2: TX.tinta2, manchas: ["#1E4256", "#24394A", "#3A2F2A"],
      texto: TX.marfil, suave: TX.acero, acento: TX.naranja, acentoTexto: TX.tinta,
      tarjeta: "#1C3A4C", tarjetaTexto: TX.marfil, linea: "#2E4D5F", oscuro: "#0B1C26", oscuroTexto: TX.marfil,
      borde: TX.marfil, exito: "#3DDC97", error: "#FF6B6B",
    },
    fuentes: { titulo: fu("space-grotesk", 700), texto: [fu("inter", 600), fu("inter", 800)], mano: MANO, mono: MONO },
    escalaTitulo: 1.02,
    grano: 0.12,
    motivo: "ninguno",
  },
};

export const ESTILO_POR_DEFECTO = "nube";

/** Estilo personalizado en el plan: parte de uno de serie y cambia lo que haga falta. */
export type EstiloPlan =
  | string
  | {
      base?: string;
      familia?: Estilo["familia"];
      colores?: Partial<Estilo["colores"]>;
      fuentes?: Partial<Estilo["fuentes"]>;
      escalaTitulo?: number;
      grano?: number;
      motivo?: Motivo;
    };

export const resolverEstilo = (e: EstiloPlan | undefined): Estilo => {
  if (!e) return ESTILOS[ESTILO_POR_DEFECTO];
  if (typeof e === "string") {
    const s = ESTILOS[e];
    if (!s) throw new Error(`No existe el estilo «${e}». Estilos de serie: ${Object.keys(ESTILOS).join(", ")}`);
    return s;
  }
  const base = ESTILOS[e.base ?? ESTILO_POR_DEFECTO];
  if (!base) throw new Error(`No existe el estilo base «${e.base}». Estilos de serie: ${Object.keys(ESTILOS).join(", ")}`);
  return {
    ...base,
    nombre: `${base.nombre}+propio`,
    familia: e.familia ?? base.familia,
    colores: { ...base.colores, ...(e.colores ?? {}) },
    fuentes: { ...base.fuentes, ...(e.fuentes ?? {}) },
    escalaTitulo: e.escalaTitulo ?? base.escalaTitulo,
    grano: e.grano ?? base.grano,
    motivo: e.motivo ?? base.motivo,
  };
};

/** Nombres de familia con los que se registran las fuentes del estilo (las escenas solo usan estos). */
export const F = { titulo: "BRTitulo", texto: "BRTexto", mano: "BRMano", mono: "BRMono" } as const;

/** Añade transparencia a un color #RRGGBB. */
export const alfa = (hex: string, a: number) =>
  `${hex}${Math.round(Math.max(0, Math.min(1, a)) * 255)
    .toString(16)
    .padStart(2, "0")}`;
