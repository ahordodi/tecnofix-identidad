# Reel: mantenimiento de consolas (PS3, PS4, PS5 y Xbox)

Reel vertical de 41,5 s con el robot R05 como personaje (abajo a la izquierda, durante todo el video).

- `TECNOFIX_REEL_consolas_1080x1920.mp4`: reel final (41,5 s) con voz de ElevenLabs (Vihan A), subtítulos, efectos y música. Al publicar, activar la etiqueta de contenido generado con IA; el uso comercial de la voz requiere un plan pago de ElevenLabs.
- `TECNOFIX_REEL_consolas_portada.png`: portada (se lee bien en el recorte 3:4 del perfil).
- `voz_texto.txt`: texto para generar la voz en ElevenLabs (misma voz que el reel «3 señales»).
- `proyecto/`: plan, personaje (`personaje/normal.png` + `poses.json`) para terminarlo o rehacerlo con `becario-reels`.

## El robot como personaje

Se usa el busto original de `01_Logos/TECNOFIX_R05_simbolo_color.png`, sin cambios: dos ojos verticales,
aleta naranja y proporciones intactas. Tiene una sola pose; la skill lo hace respirar y balancearse apenas.
La medición automática de la cabeza tomaba la aleta naranja; se corrigió a mano en `poses.json`
(`cabeza=0.5`, `anchoCabeza=1043`, `peloArriba=175`).

## Antes de publicar

- Confirmar que el mantenimiento de consolas forma parte del servicio (el manual pide confirmarlo antes de anunciar una especialidad nueva).
- La PS5 usa metal líquido de fábrica: si no se ofrece ese trabajo, cambiar la frase 6.

## Texto para publicar

¿Tu consola suena como un avión? 🎮

Ruido fuerte, mucho calor o que se apague sola son señales de que necesita mantenimiento.
Hacemos limpieza de ventilador, disipador y rejillas, y cambio de pasta térmica en PS3, PS4, PS5 y Xbox.
La PS5 trae metal líquido de fábrica: se trabaja con más cuidado.

Escribinos con el modelo de tu consola y lo que notás.

#TECNOFIX #ServicioTecnico #PS5 #PS4 #Xbox

## Versión 2 (guion y escenas nuevas)

- Abre con la intro animada del robot (6 s) a pantalla completa, con el gancho escrito sobre el banco.
- Guion nuevo: qué pasa adentro (polvo y pasta seca), consecuencias, qué se hace en el taller, PS5 con metal líquido,
  prueba final, la objeción de «soplar las rejillas», consolas que se atienden y cierre.
- Efectos de sonido: banco de earshot (MIT, hechos con código), en `proyecto/sonidos/`. Reemplazan a los de la plantilla
  con los mismos nombres, más cuatro nuevos (`grave`, `aire`, `salto`, `idea`).
- `proyecto/motor_cambios/`: archivos de la plantilla de becario-reels que se modificaron (escena `IntroVideo`,
  escenas a pantalla completa en `Reel.tsx` y la lista de sonidos en `linea.ts`). Copiarlos sobre un proyecto nuevo
  (`src/propias/`, `src/` y `src/motor/`) junto con `sonidos/` en `public/sonidos/` y la intro en `public/video/intro.mp4`.
- Antes de publicar: confirmar que la prueba final (encendido, ventilador y temperatura) es parte del trabajo real.
- Música: pista B propia de este reel (`herramientas/componer_musica_reel_b.py`: 96 BPM, piano eléctrico con swing, intro despojada, cuerpo con batería y cierre con melodía). El reel «3 señales» usa la pista A.

## Versión 3 · con Fixie animado

- `TECNOFIX_REEL_consolas_v3_Fixie_1080x1920.mp4`: misma voz y guion que la versión final, con Fixie F13 de cuerpo entero
  animado en todo el reel (18 gestos sincronizados con la voz) y una intro nueva donde Fixie asoma detrás del banco,
  se sorprende, se preocupa y señala la consola recalentada. Revisión de earshot: 21 de 23 métricas en rango.
- `TECNOFIX_REEL_consolas_v3_intro_Fixie.mp4`: la intro sola (6,6 s).
- `proyecto_v3/`: plan, `Reel.tsx` modificado (pista de Fixie en lugar del personaje fijo) y `fixie_linea.json` con los gestos y sus tiempos.

Fixie se anima por código con `herramientas/fixie_anim.py`, usando su rig 2D (`FIXIE_F13/herramientas/fixie_f13.py`, rama `main`):
sólo mueve articulaciones, ojos y manos, sin redibujarlo. El fondo de la intro es `herramientas/animacion_r05/src/scenes/consola_fondo.js`.
