# TECNOFIX · Reels del taller

**[Descargar el paquete completo para PC](https://github.com/ahordodi/tecnofix-identidad/archive/refs/heads/reels-descarga.zip)** · 83 MiB. Descomprimí también `Editable.zip` para regenerar los videos o `Motion-TECNOFIX.zip` para usar las seis capas transparentes.

![Las tres portadas de Tecnofix](Entrega/Portadas.jpg)

| Caso | Video | Portada |
| --- | --- | --- |
| PS3 A · Pregunta | [27 s](Entrega/ps3A.mp4) | [PNG](Entrega/ps3A.png) |
| PS3 B · Tiempo de juego | [27 s](Entrega/ps3B.mp4) | [PNG](Entrega/ps3B.png) |
| Epson · Almohadillas | [21 s](Entrega/impresora.mp4) | [PNG](Entrega/impresora.png) |

[Guía de Reels](Entrega/Guia-Reels.pdf) · [Capas MOV](Entrega/Capas/) · [Textos para publicar](Publicaciones.txt) · [Planilla de resultados](Entrega/Resultados.xlsx) · [Control de entrega](REVISION.md)

Este módulo acompaña a la plantilla Remotion de la rama de Reels. Los planes de este módulo se renderizan directamente con Node y FFmpeg. Los proyectos anteriores permanecen intactos.

## Cómo regenerar

En el ZIP editable están la voz y la música ya producidas, las fotos, el clip de taller, las fuentes con sus licencias, los logos originales y una copia del motor F13 v2.2. Descomprimí la carpeta. Con Node 22.12 o superior y FFmpeg en el PATH, abrí una terminal en la carpeta que contiene package.json.

```sh
npm install
npm run muestra
npm run render
npm run capas
```

La salida se guarda en `salida/`. La muestra genera portadas y hojas de escenas sin codificar los videos. Para un solo caso usá `node render.cjs ps3` o `node render.cjs impresora`. Si trabajás desde el repositorio en vez del ZIP, indicá en FIXIE_MAESTRO la ruta absoluta a FIXIE_F13/12_Esqueleto_maestro de main. El programa toma el resto de los materiales de la rama de Reels. SALIDA permite elegir otra carpeta.

## Qué cambiar

- En `plan.json`, `marca` define localidad, Instagram y colores. Los archivos SVG conservan sus colores de origen.
- Cada caso usa `origen/fotos` y `origen/proyecto/{voz,musica}.mp3`. Los tiempos están en segundos. Usá la voz fuente sin las pausas que se añadieron a los videos largos. El campo `voz` concatena pares de entrada y salida de esa pista. La duración total debe caber en `segundos` y en la pista musical. `acentos` define los golpes de sonido.
- `texto` lleva la frase de la locución con su inicio ya montado. El asterisco resalta palabras y la barra vertical corta línea. El SRT incluye la transcripción completa. En la imagen, los titulares, comparaciones y cierres sustituyen algunas frases por una síntesis. Evitá superponer el SRT sobre los textos de diseño.
- `escenas` se ordena por segundo de inicio. Cada fila termina al comenzar la siguiente. `inicio` carga foto JPG y dos líneas por apertura. La PS3 tiene dos variantes. Las dos usan idéntica locución, música y cuerpo desde 3,10 s. `titular` sirve para una segunda afirmación sobre la foto de tinta. `foto` usa nombre sin extensión, título, etiqueta opcional y código de pose opcional. `par` usa fotos antes y después, título y segundo local de la comparación. `video` usa el clip de taller, título y punto donde empieza el fragmento original. `contacto` usa foto, dos líneas y pedido concreto.
- En `render.cjs`, `evidence` guarda las coordenadas de las lupas en proporción al ancho y alto de cada foto. Calibralas con nuevas fotos. Los gráficos `aire`, `tinta` y `contador` son ilustraciones del proceso. Los números animados del contador son ilustrativos. Los 20 minutos corresponden al relato de este caso.
- Para otra reparación duplicá una de las dos recetas en una copia de la carpeta. Reemplazá los medios y los textos, ajustá escenas y audio y revisá los focos y las superposiciones. Los esquemas técnicos específicos de cada equipo se cambian por código. No se genera voz ni se llama a ninguna API.
- El personaje se dibuja con `F.preparar(F.preset(id)).svg(...)`. Cambiá el código de pose en lugar de retocar las manos o el esqueleto. Revisá las tres etapas de cada gesto y la lectura en tamaño chico.

## Uso en edición

Las seis capas MOV usan PNG con canal alfa, 1080 × 1920, 30 fps, sin audio. Ponelas en una pista superior con mezcla normal. Un visor que pinta el fondo de negro puede ocultar la transparencia. Si el editor no acepta PNG en MOV, podés convertir conservando alfa con FFmpeg.

```sh
ffmpeg -i 03_Contacto.mov -c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le Contacto_4444.mov
```

Para la comparación, superponé el plano final sobre el inicial y revelalo con una máscara de izquierda a derecha entre 1,30 y 1,90 s, centrada en 1,60 s. El MOV aporta la barra y las etiquetas. Para el detalle, alineá el centro del círculo con la falla. El punto de referencia en la capa es x 520 e y 854.

Antes de publicar verificá que se entienda sin audio, revisá el recorte central de la portada en el perfil, activá la etiqueta de IA que corresponde a la voz sintética y evitá duplicar música o subtítulos. Consultá la guía y el registro de resultados para la prueba de aperturas.
