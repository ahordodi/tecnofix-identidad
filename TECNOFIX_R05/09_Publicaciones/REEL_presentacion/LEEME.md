# Reel de presentación TECNOFIX (33 s)

- **Video:** `TECNOFIX_REEL_presentacion_1080x1920.mp4` · **portada:** `TECNOFIX_REEL_presentacion_portada.png`
- **Voz:** ElevenLabs, Vihan A (la misma de los otros reels), texto en `voz_texto.txt`. Alternativas guardadas: `proyecto/voz_axel.mp3`, `proyecto/voz_mi_voz.mp3`.
- **Fixie:** animado por código con `herramientas/fixie_anim.py` (rig F13 1.1). Gestos en `proyecto/fixie_linea.json`; se renderiza con `proyecto/fixie_render.py`. Grande y centrado en el saludo, después en la esquina.
- **Música:** pista D (`herramientas/componer_musica_reel_d.py`), propia, sintetizada; mezclada bajo la voz con sidechain y normalizada a −14 LUFS.
- **Escenas:** saludo · ¿te pasa esto? · revisamos PC, notebooks, consolas y mucho más · escuchamos/revisamos/explicamos · qué hay en la cuenta · Seguinos @tecno_fixva y WhatsApp en Villa Ángela.

## Texto para publicar
¡Hola! Soy Fixie 🤖🔧 y este es mi taller: TECNOFIX, en Villa Ángela.
Revisamos PC, notebooks, consolas y muchas cosas más. Primero escuchamos qué le pasa a tu equipo, lo revisamos y te explicamos qué tiene, con palabras simples.
Seguinos para consejos sobre cómo cuidar tus equipos 💡 y escribinos por WhatsApp si el tuyo te está dando problemas.

#VillaÁngela #Chaco #ServicioTécnico #ReparaciónDePC #Notebooks #Consolas #TECNOFIX

Al publicar: activar la etiqueta de contenido generado con IA (voz sintética).

## Versiones por estilo (prueba A/B)
`versiones_estilos/`: el mismo reel en los estilos `plano`, `taller`, `circuito`, `naranja` y `marfil`, con portada cada uno.
En estas versiones Fixie aparece solo en momentos clave (saludo, «¿un avión?», «¡muchas cosas más!», consejos y cierre).
Proyecto: `proyecto/Reel_versiones.tsx` y `proyecto/plan_versiones.json` (cambiar `"estilo"` para cada versión).
