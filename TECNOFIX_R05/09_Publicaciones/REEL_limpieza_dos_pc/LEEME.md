# Reel: limpieza y pasta térmica de dos PC (diciembre de 2026)

Reparación real del taller: dos PC que fallaban por el calor, con el disipador tapado de pelusa y tierra. El mismo guion y la misma voz en dos estilos.

| Versión | Video | Publicación |
|---|---|---|
| Vox (corcho con fotos reales) | `TECNOFIX_REEL_limpieza_pc_vox.mp4` | Principal, 23/12/2026 a las 10:00 |
| Desarme 3D | `TECNOFIX_REEL_limpieza_pc_desarme3d.mp4` | Reel de prueba, 23/12/2026 a las 18:00 |

Los dos: 42,8 s, 1080×1920, 30 fps, 48 kHz. Vox −14,1 LUFS, pico −1,6 dBTP. 3D −14,4 LUFS, pico −1,5 dBTP. Cada uno tiene su portada, con lo importante dentro del recorte 4:5.

## Cómo se hizo

- **Voz:** Vihan (ElevenLabs). Dice "tu compu" porque "tu PC" sonaba "tu peces". Se agregaron 0,8 y 0,6 s de silencio después de cada "después". Se controla con `herramientas/oir_voz.py`.
- **Vox:** skill `collage-vox`, `ESCENA=corchoscene VOZ=voz.wav python3 render.py`.. Música: *Outside the Box* (fs790954, CC0).
- **3D:** skill `estilos-reel`, carpeta `desarme-pc`. Música: *Melodic Synths* (fs330830, CC0).
- **Portadas:** las imágenes de base las generó el usuario con IA, sin letras. Encima van el título en Space Grotesk y, en la del corcho, las fotos reales enteras. `portada_corcho.py` y `hoja.mjs portada` hacen las portadas alternativas, dibujadas con código.
- **Fotos y videos:** del usuario. En `fotos/` están los pares de antes y después en 3:4; los dos videos de las torres no están en el repo.

## Texto, versión Vox

¿Tu compu hace ruido, se calienta o se apaga sola? Mirá lo que tenían adentro estas dos PC 😮

Las dos fallaban por el calor. El disipador, la pieza que le saca el calor al procesador, estaba tapado de pelusa y tierra. Así el aire no pasa.

Qué les hicimos en el taller:
🔧 Limpieza de PC por dentro, pieza por pieza
🔧 Cambio de pasta térmica
🔧 Cables, placa y ventiladores sin tierra

¿La tuya hace ruido o se calienta? No esperes a que se apague sola: escribinos 📲

📍 TECNOFIX, Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #LimpiezaDePC #PastaTérmica #ServicioTecnico

## Texto, versión 3D

Así se ve una PC tapada de tierra por dentro, pieza por pieza 🔧

El procesador se calienta, el disipador le saca ese calor y el ventilador lo tira afuera. Con pelusa en el medio, el aire no pasa.

Al taller llegaron dos así, y las dos fallaban por el calor. Limpieza de PC completa y cambio de pasta térmica. Las fotos del antes y después son reales.

¿La tuya hace ruido o se calienta? Escribinos 📲

📍 TECNOFIX, Villa Ángela, Chaco

#TECNOFIX #VillaÁngela #LimpiezaDePC #PastaTérmica #ServicioTecnico
