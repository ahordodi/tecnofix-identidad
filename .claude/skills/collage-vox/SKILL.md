---
name: collage-vox
description: Reels verticales TECNOFIX con edición estilo Vox (collage de papel, recortes con trama de puntos, marcador, resaltador, letras de rescate, pinceladas naranjas), dibujados enteros en código. Dos modos — mapa (historias que viajan por el mundo) y tablero (collage sin mapa, con fotos reales del taller). Usala cuando pidan un reel "estilo Vox", collage, explicativo con mapa o historia de una consola/pieza.
---

# Collage Vox (TECNOFIX)

Adaptación de la skill "map-story-collage" a TECNOFIX: vertical 9:16, paleta y tipografía de marca, voz en español
rioplatense, Fixie solo en el cierre y fotos reales del taller permitidas. Lo que se conserva del original es el
**lenguaje de edición Vox**: papel con grano, recortes con trama de puntos y borde blanco de tijera, tinta de marcador
que se dibuja sola, resaltador debajo de palabras clave, letras de rescate (recortadas de revista) para el número fuerte,
y barridos de pintura como transición. Todo animado "en dos" (cada 2 frames), con temblor leve y entradas con golpe.

`scripts/` es un ejemplo completo y funcionando: "El cerebro de la Play 3" (modo mapa, 7 beats, ~42 s) y una demo de
modo tablero (pasta térmica antes/después, 2 beats). Copialo y adaptalo; no lo reescribas desde cero.

## 1. Reglas que no se negocian

- **Guion primero.** Mandar el guion con tags de ElevenLabs (`[curious]`, `[confident]`, `[excited]`, `[warm]`), una
  línea por beat, con fuentes, y **esperar aprobación** antes de generar la voz o renderizar.
- Gancho en el primer segundo (la primera frase es pregunta o dato fuerte, y el primer elemento entra en el frame 2-4).
- Datos verificados con búsqueda web y fuentes primarias. Distancias calculadas (círculo máximo), nunca a ojo.
  Nada sin confirmar sobre TECNOFIX (precios, plazos, garantías) salvo que el usuario lo dé.
- CTA final: **"escribinos"**, con `@TECNO_FIXVA · WHATSAPP`.
- Hasta 60 s. 1080×1920, 30 fps. Música distinta a la del reel anterior.
- Sin espacios vacíos: cada beat llena la pantalla (bloques naranjas, papel cuadriculado, recortes de diario).
- Fotos reales siempre **enteras**, nunca recortadas (`foto_piece` respeta el encuadre).

## 2. Look TECNOFIX

| Original Vox | TECNOFIX |
|---|---|
| tablero #EFEBE3 | Marfil #F7F4ED (`BOARD`) |
| tinta #1D1C20 | Tinta #142C3A (`INK`) |
| acento amarillo #EDBD2E | Naranja #F08A25 (`YEL` en lib.py, el único acento) |
| Caslon / Special Elite / Anton | Space Grotesk 700/500/400 (títulos, etiquetas, letras) |
| Permanent Marker | se mantiene **solo** para notas a mano |

- Sin fondos oscuros. Sin logos de marcas: las consolas y chips son genéricos (`figures.console`, `figures.chip`).
- Personas reales = figuras genéricas con etiqueta, nunca parecidos.
- Fixie (F13: sin boca, nariz ni cejas; visor azul; aleta y pecho naranja) aparece solo en momentos clave, en color
  (`color_piece`), normalmente en el CTA, y **animado** (nunca tieso): `mapscene.fixie_seq()` arma la secuencia
  salto (P25) → pulgar arriba (P27) → vaivén del pulgar, en dos, con los cuadros de `node fixie.cjs png P25 fixie` y
  `png P27 fixie` (carpeta `fixie/` junto a los scripts o `FIXIE_DIR`). Si no están, usa `assets/fixie_pulgar.png` fijo.
- **Fotos reales del taller a color** (`foto_piece(..., color=True)`), enteras, con borde de tijera. La trama de puntos
  queda para recortes de archivo/diario. Los círculos de marcador sobre fotos a color van en naranja (`color=YEL`).
- **Ilustraciones del usuario primero**: si el usuario pasa dibujos (PNG con transparencia), se usan a color con
  `color_piece` en lugar de las figuras dibujadas en código, y se animan por partes (ver `ilustraciones.py`).
- **Sin subtítulos quemados**: el texto lo llevan las fichas (FIG. 0X + título tipeado), las etiquetas y las letras de
  rescate. Si el usuario pide subtítulos, usar los de becario-reels encima.

## 3. Modos

**Mapa** (`mapscene.py` + `atlas.py`): un solo mapa grabado (Natural Earth, dominio público) y una cámara con keyframes
que vuela entre lugares. La región que se nombra se pinta de naranja con barrido de sur a norte. Bueno para historias de
consolas, empresas y rutas (dónde se diseñó, dónde se fabricó, cómo llegó a Villa Ángela).
- Ventana del atlas: lon 95→335 (Pacífico centrado, cubre Japón, EE. UU. y Argentina). Cambiá `LON0/LON1/LAT0/LAT1`
  para otras historias. Fronteras actuales salvo que la historia pida las de época.
- `admin_1` de Natural Earth 50m **no trae provincias argentinas**; para resaltar el Chaco hay que bajar la 10m.

**Tablero** (`tablero.py`): collage sin mapa sobre papel marfil. Ideal para reparaciones: foto real antes/después con
trama de puntos (`foto_piece`), bloques de pintura naranja, papel cuadriculado con nota a mano, recorte de diario con el
caso, círculo y flecha de marcador, letras de rescate para el resultado, y barrido naranja entre beats.

Se pueden mezclar: un reel de mapa puede tener un beat tablero (otra lista de elementos con `WIPE`).

## 4. Archivos

| Archivo | Qué hace | Qué cambiar |
|---|---|---|
| `preparar.sh` | copia scripts, fuentes de marca, Permanent Marker y geojson a la carpeta de trabajo | nada |
| `timing.py` | palabras → frames (`timing.json`). `tiempos.json` de alinear.py o `--estimar guion.txt` | nada |
| `atlas.py` | dibuja y cachea el mapa (≈15 s la primera vez, `atlas_cache/`) | ventana, `CITIES`, `REGIONES`, `ETIQUETAS` |
| `figures.py` | recortes dibujados: consola, chip (PPE + 8 SPE), bolsa de plata, reloj, documentos, notebook, chip de costado, disipador, ventilador, termómetro, lupa… | agregar utilería |
| `lib.py` | paleta, papel, trama, tinta, letras de rescate (se achican solas si no entran) | normalmente nada |
| `scene.py` | `cue()`, fichas, etiquetas, recortes de diario, `foto_piece`, `color_piece`, `fixie_seq()`; piezas con `seq` (animación cuadro a cuadro) y `spin` (grados/frame, ej. ventilador) | normalmente nada |
| `mapscene.py` | cámara + elementos de cada beat (la historia) | todo |
| `tablero.py` | demo modo tablero: `hoja 30,70 h.png` o `video out.mp4` (variable `FOTOS`) | todo |
| `ilustraciones.py` | prepara las ilustraciones a color de `assets/ilus/` (copias de 1024 px; se trabajan en lienzo de 2048): chip → disipador sobre la misma placa, ventilador = marco fijo + aspas que giran (`spin`), termómetro con la columna que sube en cuadros (`seq`) | agregar ilustraciones |
| `pastascene.py` | ejemplo completo modo tablero (reel pasta térmica, 8 beats): diagrama en zoom de superficies rugosas, barrido de pasta, grietas, ventilador + termómetro, fotos reales, CTA con Fixie animado | copiar como base |
| `papeles.py` + `diario/` | fabrica los fondos de diario roto, cartón y pared empapelada con frases del guion (una sola vez, quedan en `papeles/`). `diario/` es código MIT de cloveric/claude-drawing-skill | `FRASES`, colores |
| `navidadscene.py` | escenas de la consola en el mueble, aire que entra y sale, calor, distancias (reel Navidad, plano) | copiar como base |
| `arbolscene.py` | las mismas escenas como fotos colgadas de un árbol gigante; la cámara viaja de una a otra y al final muestra todo (`portada_arbol.py` hace la portada) | copiar como base para "un solo mundo" |
| `render.py` | 4 procesos → ffmpeg, mezcla voz + SFX reales → `out/mapa.mp4`. `ESCENA=pastascene` renderiza otra escena | `NPROC`, `ESCENA` |
| `sheet.py` | hoja de control: `python3 sheet.py 60,200,400 hoja.png` | nada |

## 5. Flujo

1. Investigar y escribir `guion.txt` (una línea por beat, con tags). Mandarlo con fuentes y **esperar el OK**.
2. `bash .claude/skills/collage-vox/scripts/preparar.sh ~/reel_collage && cd ~/reel_collage`
3. Previa sin voz: `python3 timing.py --estimar guion.txt`, editar `mapscene.py`, revisar con `sheet.py` (mirar
   superposiciones, palabras cortadas, huecos), `python3 render.py` para una previa con SFX.
4. Voz aprobada: `python3 herramientas/generar_voz.py guion_voz.txt voz.mp3 --voz Vihan` (en el archivo para la voz conviene escribir
   "Play tres" e "I B M") → `alinear.py` de becario-reels (`--motor asr --cola 1.5`) → `voz.wav` + `tiempos.json` →
   `python3 timing.py tiempos.json`. Los `cue(beat, "palabra", ±frames)` se reacomodan solos; volver a revisar hojas.
   **Antes de armar nada:** `python3 herramientas/oir_voz.py voz.mp3` y comparar con el guion, sobre todo la primera palabra
   ("Ojo:" salió "ocho"; se arregló con `[warning] ¡Ojo...!`). Repetirlo con el video terminado.
5. `VOZ=voz.wav python3 render.py` (tablero: `ESCENA=pastascene VOZ=voz.wav python3 render.py`), después música con `herramientas/mezclar_reel.sh` (sidechain, −14 LUFS, 48 kHz).
6. Entrega final a crf 22-24 (el grano del papel infla el bitrate a crf 17), portada y LEEME en
   `TECNOFIX_R05/09_Publicaciones/REEL_<tema>/`.

## 6. Ritmo y forma

- Un beat por frase. Cada beat arranca 6 frames antes de su primera palabra. Ficha arriba (FIG. 0X), título tipeado
  1 letra/frame, una nota a mano para el chiste, letras de rescate cada 2 frames para el número grande.
- Mapa: GANCHO en el lugar conocido (se pinta) → SE ALEJA con arco punteado y distancia → EL HECHO con zoom y número
  → CONSECUENCIA → VUELTA A CASA (Villa Ángela) → CTA con Fixie. Sostener 1,3 s después de la última palabra.
- Nunca un frame quieto: todo tiembla ±1,5 px cada 8 frames; las piezas entran con golpe (1,1 → 0,98 → 1,0), nunca fundido.

- Un solo mundo (reglas de bangtutorial/bang-motion, MIT; ejemplo `arbolscene.py`): la cámara recorre un único lugar en vez de
  cortar; alterna plano general y primer plano; sale rápido (4 frames) y llega suave (14), recién cuando terminó la palabra;
  dos niveles de texto como máximo y fondo tranquilo detrás; el final se aleja y muestra todo lo recorrido.

## 7. Sonido

SFX reales de `TECNOFIX_R05/13_Sonidos/efectos` (variable `SONIDOS`), mapeados en `render.py → MAPA_SFX`:
golpe de papel (`papel/rolled_paper_slapping_8`), marcador (`marcador/sharpie_marker_drawing_circle_01`),
subrayado (`marcador/underlining_stroke_on_paper`), tipeo (`teclado/keyboard5`), barrido (`whoosh/swoosh`),
deslizamiento (`papel/paperslide`). Todos CC0, listados en `manifiesto.json`.

## Profundidad, corcho y transiciones (`profundo.py`)

Código propio. `from profundo import *` dentro de la escena; `python3 profundo.py carpeta` (en una carpeta
preparada con `preparar.sh`) deja imágenes de prueba.

| Función | Qué hace |
|---|---|
| `paralaje(cv, capas, x, y, zoom)` | Mueve la cámara y cada capa se corre según su profundidad |
| `maqueta(...)` | Hojas con hueco apiladas; las piezas van entre capa y capa |
| `atravesar(a, b, t, dur, foco)` | Transición: entra por un punto de A y sale en B por el papel roto |
| `corcho()`, `chinche()`, `hilo()` | Pizarra con fotos clavadas y unidas |
| `sello(texto)` | Sello de goma gastado, se pega con `mode="multiply"` |

Medidas del estilo (de estudiar guías de Vox, no son ley):

- De 3 a 5 capas de profundidad; la de adelante se mueve entre 1,5 y 3 veces lo que la del fondo.
- Transición `atravesar` de 15 a 21 cuadros, una o dos por reel, no en cada corte.
- Algo nuevo en pantalla cada 3 segundos como máximo; la misma composición no más de dos veces.
- Entradas sin rebote. Naranja como acento, entre 2 y 6 % de la pantalla.
- `python3 herramientas/revisar_ritmo.py video.mp4` mide el ritmo y el naranja del video terminado.
