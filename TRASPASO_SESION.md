# Traspaso de sesión · TECNOFIX

## Repo principal
**https://github.com/ahordodi/tecnofix-identidad**

- Rama de trabajo: **`ccr-80fc0d87-l8e2ht`**. Tiene todo lo de esta sesión: reels, motor con estilos nuevos, herramientas y guiones. Todavía no se unió a `main`.
- Rama **`main`**: tiene el personaje **Fixie F13** completo (`FIXIE_F13/`, rig 1.1 y manual de animación).

En la sesión nueva, trabajar sobre `ccr-80fc0d87-l8e2ht` o unirla a `main` primero.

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
- `fixie_anim.py`: anima a Fixie por código (secuencia PNG con transparencia). Usa el rig de `FIXIE_F13/herramientas` (rama `main`, variable `FIXIE_RIG`).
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
- **Reels de prueba de Instagram:** no disponibles todavía, porque la cuenta no llega al mínimo de seguidores.

## Cómo trabajamos
1. Pasar **siempre el guion** (con etiquetas de ElevenLabs) y esperar el visto bueno antes de producir.
2. El **problema en el primer segundo**, sin arrancar con un saludo. El primer reel tuvo 79 % de abandono en 3 s.
3. Reels de **menos de 35 s**.
4. Fixie **no en todos los fotogramas**: solo en 2 o 3 momentos y en el cierre.
5. **Alternar estilos** según el tipo de reel, para que el perfil no se vea repetido.
6. Música **distinta** en cada reel.
7. Español de Argentina con **voseo**, y sin prometer servicios que el usuario no confirmó.
8. Ritmo: 3 reels por semana (lunes, miércoles y viernes) y 4 historias por día.

## Estado de las publicaciones
| Reel | Estado |
|---|---|
| Presentación (estilo plano) | Publicado el 15/11 |
| Notebook: 3 señales de limpieza (marfil) | Publicado el 16/11 a las 19:50 |
| Mito: apagar con el botón (naranja) | **Pendiente:** programar el miércoles 18/11 a las 10:00 cuando el usuario suba el original al Drive |
| Consolas v4 (circuito) | **Pendiente:** programar el viernes 20/11 a las 10:00 cuando el usuario suba el original al Drive |

Archivos de cada reel: `TECNOFIX_R05/09_Publicaciones/REEL_*/`.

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
