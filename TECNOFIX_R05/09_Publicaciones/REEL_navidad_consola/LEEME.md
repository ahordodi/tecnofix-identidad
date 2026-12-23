# Reel: la Play nueva no va adentro del mueble (Navidad 2026)

Consejo para quien recibe una consola nueva: dejarla en un lugar abierto, con 10 cm libres atrás, y revisar la vieja. Cada parte del video es una foto colgada de un árbol de papel; al final la cámara se aleja y se ve el árbol entero.

- **Video:** `TECNOFIX_REEL_navidad_arbol.mp4`: 37,1 s, 1080×1920, 30 fps, estéreo a 48 kHz, −14,0 LUFS, pico −1,9 dBTP.
- **Portada:** `TECNOFIX_REEL_navidad_arbol_portada.png`. Lo importante entra en el recorte 4:5 de la grilla.
- **Guion:** `guion.txt` (con las etiquetas de ElevenLabs).
- **Publicación:** jueves 24/12/2026 a las 10:00.

## Cómo se hizo

- **Escena:** skill `collage-vox`: `python3 papeles.py` una vez y después `ESCENA=arbolscene VOZ=voz.wav python3 render.py`. Portada: `portada_arbol.py`. `arbolscene.py` usa los dibujos de `navidadscene.py`.
- **Voz:** Vihan (ElevenLabs, eleven_v4). La primera frase se generó de nuevo: "Ojo:" sonaba "ocho". Con `[warning] ¡Ojo...!` se entiende. Se controla con `herramientas/oir_voz.py`.
- **Música:** *Holiday Funk*, hecha por el usuario en Flow Music. Se cortaron 2 pulsos del inicio para que el golpe final caiga en el cierre. Mezcla con `herramientas/mezclar_reel.sh ... 0.36`.
- **Papeles:** diario roto, cartón y trama con código de `cloveric/claude-drawing-skill` (MIT, ver `scripts/diario/LICENCIA_ORIGEN.txt`).
- **Cámara:** reglas tomadas de `bangtutorial/bang-motion` (MIT); no se usó su código.
- **Ilustraciones:** del usuario. **`ps5.png` y `tele.png` no están en el repo**: hay que ponerlas en `ilus/` antes de renderizar. Las fotos del taller son de `REEL_limpieza_ps3/fotos`.

## Revisión de audio (earshot)

`earshot critique`: **launch-grade**, 0 problemas críticos o importantes. Avisos menores: poco ancho estéreo y medios algo altos. p_real 0,96, medido sobre el archivo final.

## Texto para la publicación

¿Llegó una Play nueva a tu casa esta Navidad? 🎄🎮 No la metas adentro del mueble de la tele.

La consola toma aire fresco y tira aire caliente. Encerrada, vuelve a respirar su propio calor: el ventilador se acelera, hace más ruido y junta más polvo.

✅ En un lugar abierto, con 10 cm libres atrás
❌ Nunca sobre la alfombra o la cama

¿Y la consola vieja? Si se apaga o hace ruido, no la tires: escribinos y la revisamos 📲

¡Feliz Navidad de parte de TECNOFIX! 🎅
📍 Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #Chaco #PlayStation #ServicioTecnico
