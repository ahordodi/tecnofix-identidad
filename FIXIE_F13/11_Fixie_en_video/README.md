# Fixie en video · F13 v1.4

**[Abrí el editor](FIXIE_EN_VIDEO.html)** desde tu computadora para poner a Fixie sobre una grabación. El editor incluye los dibujos y las 24 animaciones. Funciona sin conexión. En GitHub descargá el HTML antes de abrirlo.

[Ver las 24 animaciones en 14 segundos](CATALOGO_24.mp4) · [GIF](GIF/) · [WebM](WEBM/) · [28 poses vectoriales](Poses_SVG/)

## Hacé tu primer video

1. Abrí `FIXIE_EN_VIDEO.html` en Chrome o Edge actualizado y elegí un archivo de video compatible.
2. Elegí una animación, ajustá el tamaño y arrastrá a Fixie a una esquina. Evitá tapar el equipo o los subtítulos.
3. Indicá en qué segundo aparece. Para un solo gesto, desmarcá **Repetir hasta el final**.
4. Para combinar gestos, elegí el primero y tocá **Sumar gesto**. Elegí el siguiente y volvé a sumarlo. La lista se reproduce una vez desde el segundo indicado, con la misma posición y escala. **Vaciar lista** vuelve al modo individual.
5. Revisá el resultado con **Ver**. Elegí **Exportar video**, mantené la pestaña activa durante la reproducción y usá el botón de descarga al terminar. El navegador determina si la salida es MP4 o WebM.

El editor procesa el archivo localmente. La exportación vuelve a codificar la imagen y el audio reproducible a través del navegador. La captura apunta a 30 fps y limita el lado largo a 1920 px y el corto a 1080 px. La fluidez depende del dispositivo. Probá primero con un fragmento corto. Para Instagram, si el resultado es WebM, exportalo a MP4 H.264 con audio AAC desde tu editor habitual.

### Una secuencia para mostrar una reparación

Sumá **D05 Piensa**, **D11 Señala a derecha** y **D14 Pulgar arriba**. Poné a Fixie a la izquierda. Si empezás en el segundo cero, podés cortar a la imagen del trabajo a los 3,6 s y al resultado a los 6,4 s. El último gesto termina a los 8,6 s.

## Usá los archivos en otro editor

- **WebM VP9 con transparencia** · 800 × 1000 px, 30 fps. Ponelo en una pista arriba de la grabación. Duplicalo si necesitás repetirlo. Algunos programas muestran el alfa como negro. En ese caso, usá el editor incluido o un programa que admita VP9 con alfa.
- **GIF transparente** · 400 × 500 px, 20 fps, repetición continua. Útil para mensajes y vistas rápidas. Los bordes tienen transparencia de un bit. Algunas aplicaciones convierten los GIF en videos y eliminan la transparencia.
- **SVG** · Las 28 poses conservan las piezas vectoriales. Con el estudio de poses también podés exportar cualquier cuadro como PNG transparente.
- **Catálogo MP4** · Muestra las acciones con fondo y duración adaptada a cada página. Los archivos individuales mantienen el ritmo original.

## Elegí según la situación

| Código | Gesto | Duración | Uso |
|---|---|---:|---|
| D01 | [Espera](GIF/Fixie_D01.gif) | 4,4 s | Para escuchar una consulta. |
| D02 | [Saludo](GIF/Fixie_D02.gif) | 2,6 s | Apertura de un reel. |
| D03 | [Explica](GIF/Fixie_D03.gif) | 3,2 s | Dejá lugar a la derecha para el producto. |
| D04 | [Celebra](GIF/Fixie_D04.gif) | 2,4 s | Reparación terminada. |
| D05 | [Piensa](GIF/Fixie_D05.gif) | 3,6 s | Pausa para un diagnóstico. |
| D06 | [Presenta](GIF/Fixie_D06.gif) | 3 s | Compará dos opciones. |
| D07 | [Asiente](GIF/Fixie_D07.gif) | 2 s | Confirmación breve. |
| D08 | [Despedida](GIF/Fixie_D08.gif) | 3,4 s | Cierre tranquilo. |
| D09 | [Pasos](GIF/Fixie_D09.gif) | 2,4 s | Dos pasos alternados en el lugar. |
| D10 | [Salto](GIF/Fixie_D10.gif) | 2,2 s | Impulso, vuelo y recuperación. |
| D11 | [Señala a derecha](GIF/Fixie_D11.gif) | 2,8 s | Título o componente a la derecha. |
| D12 | [Señala a izquierda](GIF/Fixie_D12.gif) | 2,8 s | Título o componente a la izquierda. |
| D13 | [Señala abajo](GIF/Fixie_D13.gif) | 2,6 s | Indicá un enlace o un dato de contacto. |
| D14 | [Pulgar arriba](GIF/Fixie_D14.gif) | 2,2 s | Todo listo para entregar. |
| D15 | [Preocupado](GIF/Fixie_D15.gif) | 3 s | Presentá la falla. |
| D16 | [Acompaña](GIF/Fixie_D16.gif) | 3,2 s | Agradecimiento o mensaje de confianza. |
| D17 | [Listo para trabajar](GIF/Fixie_D17.gif) | 2,6 s | Entrada al taller. |
| D18 | [Idea](GIF/Fixie_D18.gif) | 2,4 s | Mostrá la solución. |
| D19 | [Sorpresa](GIF/Fixie_D19.gif) | 2 s | Reacción a un imprevisto. |
| D20 | [Reverencia](GIF/Fixie_D20.gif) | 2,8 s | Gracias y cierre de video. |
| D21 | [Mira arriba](GIF/Fixie_D21.gif) | 2,6 s | Revelá un título arriba de Fixie. |
| D22 | [Mira a derecha](GIF/Fixie_D22.gif) | 2,4 s | Dirigí la atención hacia el equipo. |
| D23 | [Arreglado](GIF/Fixie_D23.gif) | 2,4 s | Levanta la llave al terminar. |
| D24 | [Destornillador](GIF/Fixie_D24.gif) | 2,8 s | Presenta la herramienta. |

## El esqueleto y las poses

La versión 1.4 usa los pivotes del F13, el apoyo de piernas de la versión 1.3 y un cálculo de dos segmentos para colocar las muñecas en las poses de contacto. Los objetivos se resuelven respecto a cada hombro. En los movimientos se interpolan los ángulos. La mano que toca la cara pasa al frente. Las hombreras se elevan y el cuello acompaña el asentimiento. Los ojos, el visor y los detalles del casco simulan la dirección de la mirada en 2D.

P05, P07, P10, P15, P16, P17 y P19 se ajustaron para distinguir mejor la intención. P04, P13 y P14 orientan la mirada y P06 abre más los brazos. Las nuevas poses articuladas son P27, P28, P29, P30, P31, P34, P36 y P40. Las demás poses del catálogo de 40 siguen siendo ilustraciones. D09 marca pasos en el lugar y D10 es un salto frontal con aterrizaje. Los cambios de mano usan dibujos intermedios. El rig sigue siendo frontal, con giro sugerido y sin desplazamiento de marcha en perspectiva.

El [estudio de poses](../ABRIR_FIXIE.html) abre la versión 1.4. La comparación muestra la pose frontal original cuando existe o la neutral para las poses nuevas. Las acciones clásicas A01 a A08 siguen disponibles. Los botones GIF y WebM descargan los ciclos preparados con parámetros originales. Los ajustes del visor se aplican a la reproducción y al cuadro PNG o SVG que exportes.

## Uso por código en el repositorio

Desde la consola del estudio, probá estas llamadas de a una.

```js
FIXIE.setPose('P05')
FIXIE.renderAt('D14', 1)
await FIXIE.engine.playSequence(['D05','D11','D14'])
FIXIE.engine.play('D02', {loop:true})
FIXIE.engine.pause()
```

Para reconstruir desde esta carpeta, con Python 3.11+, Node.js, Playwright, Chromium y FFmpeg con libvpx y Pillow instalados, usá los comandos siguientes. La regeneración sobrescribe las exportaciones correspondientes. Los archivos fuente de las versiones 1.1 y 1.3 se leen desde sus carpetas del repositorio.

```bash
python construir.py
node tests.cjs
python verificar.py
python exportar.py
python validar_medios.py
```

El estudio histórico está en `10_Rig_Dinamico/VER_RIG_DINAMICO.html`. Las ilustraciones del catálogo original se conservan en `09_Catalogo_40_poses`.
