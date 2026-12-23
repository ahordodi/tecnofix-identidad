---
name: estilos-reel
description: >-
  Catálogo de 10 estilos de animación vertical dibujados con código (corte 3D por dentro, objeto
  de estudio, expediente, habitación en miniatura, plano técnico, pizarrón, collage anotado,
  píxel 16 bits, PS1 y maqueta isométrica) con el motor que los renderiza acá, sin placa de video.
  Usala cuando un reel de TECNOFIX pida un estilo distinto del collage ("hacelo en 3D",
  "por dentro", "estilo plano", "pixel art", "otro estilo", "una variante") o para alternar
  estilos entre publicaciones. Para el collage de papel tipo Vox va collage-vox.
---

# estilos-reel

Sale de *reel-skills* (satyaxbt, licencia MIT, commit abb8f8b, ver `LICENCIA_ORIGEN.txt`): de 66
estilos quedaron los 10 que le sirven a un taller. `three.min.js` es la r160 oficial (MIT, mismo
sha256 que en npm). No instala paquetes: usa Node 22, Chromium y ffmpeg.

| Estilo (`motor/styles/...`) | Para qué |
|---|---|
| `3d-and-cinematic/cutaway-xray` | Mostrar un equipo por dentro, cortado al medio |
| `3d-and-cinematic/hero-object-doc` | Una sola pieza en un estudio limpio, con etiquetas |
| `3d-and-cinematic/case-file-moody` | Caso del taller contado como investigación |
| `3d-and-cinematic/miniature-room` | Escena en una habitación en miniatura |
| `paper-and-print/blueprint` | Cómo se arma o se mide algo |
| `paper-and-print/chalkboard` | Explicar un concepto paso a paso |
| `paper-and-print/collage-annotated` | Foto o recorte con anotaciones a mano |
| `game-and-retro/pixel-16bit` | Consolas viejas, historias de juegos |
| `game-and-retro/ps1-lowpoly` | Play 1, nostalgia |
| `flat-and-sticker/isometric-2-5d` | Procesos con varias estaciones |

Cada carpeta tiene `ESTILO.md` (dirección de arte), `story.js` (el código del ejemplo) y
`storyboard.jpg`. El ejemplo cuenta un cohete: se toma el método, nunca el cohete.

## Uso

```bash
cd .claude/skills/estilos-reel/motor
node scripts/render-story.mjs blueprint --sheet /tmp/hoja.jpg --at 5,13 --cpu --jobs 1 --scale 1.5   # ver un estilo
```

Para un reel propio: copiá `motor/` a una carpeta temporal, partí de `template/`, escribí el guion en
`brief.js` y las escenas en `story.js`, y renderizá con
`node scripts/render-video.mjs template/index.html --out reel.mp4`. Siempre `--cpu` (acá no hay placa
de video) y escala 1.5 para llegar a 1080x1920. Primero la hoja de cuadros, después el video.

## Reglas de TECNOFIX que pisan a las del estilo

- Paleta y letra de la marca: Tinta #142C3A, Naranja #F08A25, Marfil #F7F4ED, Space Grotesk.
- Fixie no se redibuja en estos estilos: si aparece, es el dibujo aprobado.
- Guion aprobado antes de producir, gancho en el primer segundo, zona segura y nada inventado.
- La voz es la de siempre (`herramientas/generar_voz.py`), y el sonido sale de `13_Sonidos`, no del
  sintetizador del motor.
- No repetir estilo en dos reels seguidos.

## Cambios nuestros al original

- `scripts/lib/chrome.mjs`: busca Chromium en `/opt/pw-browsers` y usa `--no-sandbox` solo si corre como administrador.
- Los `SKILL.md` de cada estilo se llaman `ESTILO.md` para que no aparezcan como skills sueltas.
