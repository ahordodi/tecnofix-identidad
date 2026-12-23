# Orden: crear reels de TECNOFIX en la computadora (local)

> Escrito en noviembre de 2026 para el motor `becario-reels`. Sirve para preparar la PC. Las reglas vigentes están en `CLAUDE.md` y el estado en `TRASPASO_SESION.md`.

Este documento junta todo lo que veníamos haciendo en la nube para que **Claude Code en tu PC** produzca los reels.
Abajo de todo está el **texto para pegarle a Claude Code** (sección 6).

---

## 1. Qué necesita la PC (una sola vez)

| Programa | Para qué | Cómo |
|---|---|---|
| **Git** | bajar el repo | git-scm.com |
| **Node.js 18 o más** | motor de video (Remotion) | nodejs.org (LTS) |
| **Python 3.11 o más** | voz, música, Fixie animado | python.org (marcar "Add to PATH") |
| **ffmpeg** | mezclar audio y video | `winget install Gyan.FFmpeg` |
| **Claude Code** | el asistente en local | `npm install -g @anthropic-ai/claude-code` |

En Windows conviene usar **WSL (Ubuntu)** o Git Bash, porque los scripts del repo están pensados para bash.

### Bajar el repo y las dos ramas
```bash
git clone https://github.com/ahordodi/tecnofix-identidad
cd tecnofix-identidad
git checkout ccr-80fc0d87-l8e2ht          # rama de trabajo (reels, motor, herramientas)
git worktree add ../tecnofix-main main    # rama main: el rig de Fixie F13
pip install -r requirements.txt           # elevenlabs, cairosvg, qrcode, numpy, pillow…
```

### Variables de entorno
```bash
export TECNOFIX_REPO="$PWD"
export FIXIE_RIG="$PWD/../tecnofix-main/FIXIE_F13/herramientas"
export ELEVENLABS_API_KEY="tu_clave"      # NO se escribe en archivos ni en el repo
```

**La clave de ElevenLabs** se saca en elevenlabs.io → tu perfil → **API Keys** → *Create API key* (con permiso de
Text to Speech y de lectura de voces). Con eso `herramientas/generar_voz.py` genera la voz en la PC con Vihan A,
igual que en la nube, y gasta los créditos de tu plan (unos 500–650 caracteres por reel).
Para que la variable quede guardada en Windows: `setx ELEVENLABS_API_KEY "tu_clave"` y abrir una terminal nueva.

---

## 2. Las reglas de la marca y de los reels

1. **Siempre pasar el guion primero** (con etiquetas de ElevenLabs) y esperar el visto bueno antes de producir.
2. **Español de Argentina con voseo.** No prometer servicios que no estén confirmados.
3. **El problema en el primer segundo** (nunca arrancar con un saludo).
4. **Menos de 35 s** (los casos del taller pueden llegar a ~42 s si hay que mostrar fotos con calma).
5. **Fixie (F13) solo en momentos clave** (2–3 apariciones + cierre), nunca en todos los fotogramas. Sin boca, ojos verticales.
6. **Alternar estilos** entre reels: `tinta`, `plano`, `circuito`, `taller`, `naranja`, `marfil`.
7. **Música distinta** en cada reel (pistas A, B, C y variantes de D).
8. **Sin espacios vacíos** en pantalla y **fotos reales enteras, sin recortar**.
9. **Audio SIEMPRE a 48 kHz** (con 96 kHz Instagram publica el reel mudo). Usar `herramientas/mezclar_reel.sh`.
10. Activar la **etiqueta de contenido hecho con IA** al publicar.

Voz: ElevenLabs **Vihan A**, modelo `eleven_v4`, estabilidad 0,5, similitud 0,75.

---

## 3. Paso a paso de un reel

```bash
# 0) Proyecto nuevo (copia del motor)
python .claude/skills/becario-reels/scripts/preparar.py ~/reels/mi-reel
cd ~/reels/mi-reel

# 1) Guion aprobado → voz
python "$TECNOFIX_REPO/herramientas/generar_voz.py" voz_texto.txt voz.mp3 --voz Vihan

# 2) Plan de escenas en src/datos/plan.json (ver la sección 4) y alinear la voz
python "$TECNOFIX_REPO/.claude/skills/becario-reels/scripts/alinear.py" voz.mp3 --proyecto . --motor asr
node render.mjs resumen            # sin problemas en el plan

# 3) Fixie animado: gestos en fixie_linea.json, apariciones en src/datos/fixie.json
python fixie_render.py

# 4) Música original
python "$TECNOFIX_REPO/herramientas/componer_musica_reel_d.py" musica.wav 30 108 3 b

# 5) Revisar y renderizar
node render.mjs fotos              # hoja de contacto: mirarla entera
node render.mjs video
bash "$TECNOFIX_REPO/herramientas/mezclar_reel.sh" salida/reel.mp4 musica.wav salida/final.mp4
python "$TECNOFIX_REPO/.claude/skills/becario-reels/scripts/ritmo.py" salida/final.mp4
node render.mjs portada
```

Guardar el resultado en `TECNOFIX_R05/09_Publicaciones/REEL_<tema>/` (video, portada, `voz_texto.txt` y `proyecto/` con plan, fixie y música), commit y push.

---

## 4. Piezas del motor (en `.claude/skills/becario-reels/assets/plantilla`)

- **Estilos:** `src/motor/estilos.ts` (los 6 de TECNOFIX) y `src/motor/Fondo.tsx` (motivos animados).
- **Fixie por tramos:** `src/Reel.tsx` lee `src/datos/fixie.json`:
  ```json
  {"cuadros": 900, "tramos": [{"desde": 70, "hasta": 180, "x": 660, "y": 1400, "esc": 0.5, "lado": "der"}]}
  ```
  (`desde`/`hasta` en cuadros a 30 fps; `lado`: `der`, `izq` o `abajo`). Los gestos van en `fixie_linea.json`
  (`[[segundo, "saludo"], [3.2, "senala"], …]`; nombres en `herramientas/fixie_anim.py`).
- **Escenas propias:**
  - `Fotos`: fotos reales a pantalla completa con carteles.
  - `AntesDespues`: ANTES arriba / DESPUÉS abajo, fotos enteras; cada foto lleva `"aspecto"` (ancho/alto).
- **Posición de subtítulos:** `"subtitulosY": 1590` en el plan.
- **Portada con Fixie de cuerpo entero:** `"portada": {"fixie": "fixie/0040.png", …}`.

Ejemplos completos para copiar: `TECNOFIX_R05/09_Publicaciones/REEL_caso_joystick_ps5/proyecto/` (caso del taller con fotos),
`REEL_notebook_limpieza/proyecto/` (consejo con escenas de la biblioteca).

---

## 5. Publicar

- **Instagram:** @tecno_fixva, conectado con **Metricool** (marca 8126051, horario America/Buenos_Aires).
- **Mejor horario:** 10:00, de lunes a viernes.
- Subir el `.mp4` a la carpeta de Drive https://drive.google.com/drive/folders/1Gkgz952ZVloBZ1D7u-DT0wMUncUpEGaR,
  compartirlo con enlace y programarlo en Metricool (desde la app o pidiéndoselo a Claude con el conector de Metricool).
- **Presupuestos:** `python herramientas/presupuesto.py datos.json TECNOFIX_R05/10_Presupuestos` (ver el `0001.json` de ejemplo).

---

## 6. Texto para pegarle a Claude Code en tu PC

Abrí una terminal en la carpeta `tecnofix-identidad` (rama `ccr-80fc0d87-l8e2ht`), ejecutá `claude` y pegá:

```
Sos el asistente de contenido de TECNOFIX (servicio técnico en Villa Ángela, Chaco; Instagram @tecno_fixva).
Leé primero ORDEN_REELS_LOCAL.md y TRASPASO_SESION.md de este repo, y la skill .claude/skills/becario-reels.

Vamos a producir reels en esta PC. Antes de empezar:
1. Verificá que tengo Node 18+, Python 3.11+, ffmpeg y las dependencias de requirements.txt; si falta algo,
   decime exactamente qué instalar (no instales nada sin avisarme).
2. Verificá que exista el worktree ../tecnofix-main (rama main, con FIXIE_F13) y las variables
   TECNOFIX_REPO, FIXIE_RIG y ELEVENLABS_API_KEY. Nunca escribas la clave en archivos ni la muestres.
3. Hacé una prueba corta: renderizá 3 segundos de Fixie con fixie_render.py y una hoja de contacto
   del reel de ejemplo REEL_notebook_limpieza para confirmar que el motor funciona.

Después, para cada reel nuevo, seguí las reglas de la sección 2 de ORDEN_REELS_LOCAL.md:
pasame siempre el guion con etiquetas de ElevenLabs y esperá mi ok; el problema en el primer segundo;
menos de 35 s; Fixie solo en momentos clave; estilo y música distintos al reel anterior; sin espacios vacíos;
fotos reales enteras; audio a 48 kHz con herramientas/mezclar_reel.sh; revisá la hoja de contacto y ritmo.py
antes de darme el video. Guardá cada reel en TECNOFIX_R05/09_Publicaciones/REEL_<tema>/ y hacé commit.

Primer reel: [contame el tema o pasame las fotos].
```
