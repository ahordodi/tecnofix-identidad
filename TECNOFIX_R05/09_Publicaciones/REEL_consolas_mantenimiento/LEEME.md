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
