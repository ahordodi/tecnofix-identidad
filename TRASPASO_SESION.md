# Traspaso de sesión · TECNOFIX

## Repo principal
**https://github.com/ahordodi/tecnofix-identidad**

- Rama de trabajo: **`ccr-80fc0d87-l8e2ht`**. Desde el 23/12/2026 tiene **todo junto**: reels, herramientas y a **Fixie F13 completo** (`FIXIE_F13/`, 40 poses y 41 movimientos). La carpeta aparte `tecnofix-main` ya no hace falta.
- Rama `main`: quedó como estaba, sin los reels ni las herramientas nuevas.
- Reels de captación: sumados en `TECNOFIX_R05/09_Publicaciones/REELS_Captacion/`. Los videos pesados de Fixie siguen en la rama `fixie-2.2-medios` y se bajan a `Extras/` con `herramientas/bajar_todo.ps1`.

## Herramientas instaladas en el repo (`.claude/skills/`)
| Herramienta | Para qué | Origen |
|---|---|---|
| becario-reels | Motor de reels (Remotion) | Instalada desde Google Drive |
| earshot | Escuchar y evaluar audio, banco de efectos | https://github.com/Leonxlnx/earshot |
| motionmaxxing | Dirección de motion graphics | https://github.com/Tejashmakwana/motionmaxxing |
| real-sfx | Efectos de sonido reales | Archivo subido por el usuario |
| real-sound | Bandas sonoras con grabaciones reales | Ya estaba en el repo |

## Otros repos consultados
- https://github.com/JohnHeibel/ClaudeAnimationBase: estilo acuarelado (adaptado en `herramientas/animacion_r05`)
- https://github.com/elevenlabs/skills: guías de ElevenLabs
- https://github.com/zhuyansen/awesome-claude-video-skills: lista de herramientas de video
- https://github.com/WordPress/openverse: búsqueda de sonidos
- https://github.com/debpalash/VoiceStudio/blob/main/docs/expressive-speech.md: guía de expresividad de voz
- https://github.com/Anil-matcha/Open-Generative-AI: revisado y descartado (pago)

## Herramientas propias (`herramientas/`)
- `generar_voz.py`: voz con ElevenLabs. Uso: `python3 herramientas/generar_voz.py GUION.txt SALIDA.mp3 --voz Vihan`
- `fixie_anim.py`: anima a Fixie por código (secuencia PNG con transparencia). Usa el rig de `FIXIE_F13/herramientas`.
- `componer_musica_reel.py`, `_b.py`, `_c.py`, `_d.py`: músicas originales. La D acepta `BPM`, transposición y orden (`b`) para sacar variantes.

## Motor de reels: estilos TECNOFIX
Se eligen con `"estilo"` en el plan:
- `tinta`: el azul de los primeros reels
- `plano`: plano técnico
- `circuito`: placa con pulsos
- `taller`: panel perforado
- `naranja`: llamativo, con franjas
- `marfil`: claro, con semitono

Fuentes nuevas: Chakra Petch, Rubik y Barlow Condensed.

Fixie entra y sale solo en momentos clave: `src/datos/fixie.json` (tramos) y `fixie_linea.json` (gestos).

## Voz, cuentas y publicación
- **Voz de los reels:** ElevenLabs **Vihan A**, modelo `eleven_v4`, estabilidad 0,5, similitud 0,75.
- **Otras voces en la cuenta:** "Axel voice" (clon del usuario, suena porteño), "Fixie Chaco" (diseñada).
- **Instagram:** **@tecno_fixva**, conectado con **Metricool** (marca 8126051, zona `America/Buenos_Aires`).
- **Mejor horario según Metricool:** 10:00, de lunes a viernes.
- **Drive para subir videos a Metricool:** https://drive.google.com/drive/folders/1Gkgz952ZVloBZ1D7u-DT0wMUncUpEGaR
  - Desde una sesión de Claude no se pueden subir archivos de más de ~3 MB. Los originales en 1080p los sube el usuario y los comparte con "cualquier persona con el enlace".
- **Reels de prueba de Instagram:** disponibles y en uso (en Metricool, tipo TRIAL_REEL).

## Cómo trabajamos
Las reglas vigentes están en `CLAUDE.md`, que Claude Code lee solo al abrir el repo.

## Estado al 23/12/2026
| Reel | Estado |
|---|---|
| Limpieza de dos PC, collage | Publicado el 23/12: https://www.instagram.com/reel/DhSsPNkh3cG/ |
| Limpieza de dos PC, 3D | Programado en Metricool como reel de prueba: 23/12, 18:00 |
| Navidad, consola en el mueble | Programado en Metricool: 24/12, 10:00 |

Lo publicado antes está en `.claude/skills/ig-auditoria/registro.csv`.

**Ilustraciones del usuario:** 22 en `TECNOFIX_R05/11_Objetos/ilustraciones_collage/` y 6 en la skill `collage-vox`.

**Pendientes**
1. Generar las planchas de recortes para el collage: `TECNOFIX_R05/11_Objetos/PEDIDOS_planchas_collage.md`. Primero la de manos, y revisarla antes de seguir. Después recortarlas, armar la biblioteca y mostrar una prueba. La plancha de trazos y manchas se hace con código.
2. Usar en los próximos collages las texturas reales de `TECNOFIX_R05/12_Texturas_y_modelos/papeles_y_corchos/`, para que no se repitan los fondos dibujados.
3. Completar en `registro.csv` los enlaces de los tres reels cuando se publiquen.
4. Ofrecido y sin respuesta: logo listo para imprimir en bandera.

## Qué no está en el repo
- **Claves de ElevenLabs y Freesound:** están guardadas en el entorno de la nube. En una PC hay que crear la propia variable `ELEVENLABS_API_KEY`.
- **Conectores** (Metricool, Drive, Lucin): dependen de la cuenta; comprobarlos en cada sesión.
- **Cuadros de Fixie animado:** se vuelven a generar desde `FIXIE_F13/12_Esqueleto_maestro` (`node fixie.cjs png P25 fixie`; P27 para el pulgar, P21 para la caminata del reel de drift). Explicado en la skill `collage-vox`.
- **Programas:** en Windows los revisa e instala `herramientas/preparar_pc.ps1` (con `-Instalar`). No incluye `earshot`, que ocupa unos 4 GB: ver `.claude/skills/AUDIO_LEEME.md`. Los videos todavía no se probaron en Windows.

## Ideas de próximos reels
- Se te cayó agua en la notebook: qué hacer
- ¿Por qué tu PC anda lenta? 5 causas
- Joystick que se mueve solo (drift)
- Por qué se tapa la impresora
- Qué es la pasta térmica y cada cuánto se cambia
- Copias de seguridad: cómo no perder tus fotos
- ¿Cuánta RAM necesitás de verdad?
- Cómo limpiar el teclado sin romperlo
- HDD → SSD (ya existe el reel en `REEL_hdd_a_ssd/`: actualizarlo al motor nuevo)
