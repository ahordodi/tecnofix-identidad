# Fixie F13 · Guía de animación por código

**TECNOFIX · Versión 1.1 · 14 de noviembre de 2026**

La ampliación [Rig dinámico v1.3](../10_Rig_Dinamico/GUIA_RIG_DINAMICO.md) agrega actuación de cuerpo completo, IK de piernas, pasos y un salto. Esta guía describe el motor y el formato clásicos; el estudio principal conserva esa API y suma los controles nuevos.

Esta guía permite animar el F13 corregido con JavaScript o Python. Incluye 20 poses, 12 expresiones y ocho acciones. El motor mueve las piezas originales del rig; no vuelve a dibujar el robot en cada cuadro. El maestro, las carcasas, las pantorrillas y las botas conservan la geometría de la versión corregida.

El sistema es frontal y 2D. Sirve para gestos, explicaciones, saludos, miradas, pausas y secuencias para publicaciones. Los archivos de identidad y las vistas están en el manual de personaje; acá se explica cómo programar su actuación.

## 01 · Empezar sin instalar nada

Descargá el repositorio completo. Entrá en `FIXIE_F13/08_Animacion_por_codigo/ejemplos` y abrí `01_basico.html`. Los ejemplos funcionan sin conexión y no necesitan Node, Python ni un servidor.

Los cuatro ejemplos son:

| Archivo | Qué permite hacer |
|---|---|
| `01_basico.html` | Cambiar poses, ojos, parpadear, reproducir y exportar un PNG. |
| `02_linea_tiempo.html` | Editar un JSON, validarlo, reproducirlo y recorrer sus cuadros. |
| `03_secuencia.html` | Encadenar acciones y pasar suavemente a una pose. |
| `04_dos_instancias.html` | Controlar dos SVG de manera independiente, sin mezclar sus ojos o recortes. |

El visor principal `FIXIE_F13/ABRIR_FIXIE.html` también usa este motor. Abrí las herramientas de desarrollador del navegador y probá estas instrucciones **de a una** en la consola:

```javascript
const rig = FIXIE.engine;
rig.setPose('P12');
rig.setExpression('E03');
rig.lookAt(1, 0);
rig.play('A06', {loop: true});
rig.pause();
```

En los ejemplos, el controlador está disponible como `window.rig`. En el visor principal está en `FIXIE.engine`. Una pose es un estado detenido; una acción contiene estados distribuidos en el tiempo.

## 02 · Los tres componentes

**El SVG** contiene el dibujo por piezas. Debe estar insertado en el documento, como en los ejemplos entregados. Un elemento `img` que apunta al SVG sólo muestra la imagen: no da acceso a sus articulaciones.

**`fixie-data.js`** contiene controles, límites, poses, expresiones, dibujos de manos y acciones. Sus datos también están disponibles como JSON en `../07_Produccion/controles.json`.

**`fixie-engine.js`** calcula un estado para cada instante y lo aplica al SVG. No usa librerías externas ni necesita servicios de IA. En el navegador expone `FixieEngine`; en Node permite `require` para validar y calcular estados sin dibujarlos.

Dentro de los ejemplos ya se cargan ambos scripts y se incluye el SVG completo. La creación del controlador es:

```javascript
const rig = FixieEngine.createController(
  document.querySelector('#fixie'),
  FIXIE_DATA
);
```

Usá un controlador por SVG. El motor asigna identificadores propios a cada instancia y actualiza las referencias del recorte del visor. Para buscar una pieza desde código, usar `rig.node('head')`, en lugar de un selector global por el ID original.

El motor no cambia el atributo `d` de las carcasas ni su escala para crear una pose. Cambia transformaciones de articulaciones. Los dibujos de manos y ojos sí se reemplazan por sus estados previstos.

## 03 · Coordenadas, lados y jerarquía

El escenario del rig mide **1280 × 1600 unidades**. X aumenta hacia la derecha de la imagen; Y aumenta hacia abajo. A tamaño nativo, una unidad equivale a un píxel. La raíz tiene un desplazamiento de reposo de (97, 75); `root_x` y `root_y` se suman a ese origen.

Los nombres R y L son anatómicos. **R es la derecha de Fixie y se ve a tu izquierda en una vista frontal.** Para señalar a la izquierda de la publicación, usar P13; para señalar a la derecha, P04. No espejar el personaje completo: cambiaría el lado de la aleta.

La cadena superior se organiza así:

```text
fixie_root
  torso
    arm_R / arm_L
      forearm_R / forearm_L
        hand_R / hand_L
    head
      eyes
  leg_R / leg_L
    shin_R / shin_L
      foot_R / foot_L
```

La pelvis y las carcasas de los hombros tienen su lugar propio en la composición. Los hombros externos se sostienen sobre el torso; levantar un brazo no les cambia la forma. La fuente exacta de padres y pivotes es `../05_Rig_2D/pivotes_y_capas.json`.

El orden de transformación es `translate → rotate → scale`. El reflejo anatómico del lado opuesto hace que un giro local de codo no se lea igual en ambos lados. Por eso las poses son un buen punto de partida: ajustar pocos grados desde ellas resulta más previsible que inventar todos los ángulos.

Los ángulos son absolutos dentro del sistema local de cada articulación. Por ejemplo, el hombro R descansa en 26°, no en 0°. El motor interpola valores numéricos y no busca automáticamente el camino angular más corto.

Los prefijos distinguen categorías: F13 es el modelo del personaje, P13 es una pose, E03 es una expresión y A06 es una acción. Elegir P13 no cambia el modelo F13.

## 04 · Catálogo completo de controles

| Control | Reposo y unidad | Intervalo admitido |
|---|---|---|
| `root_x`, `root_y` | 0; unidades de escenario | −2000 a 2000 |
| `body` | 0° | −5° a 5° |
| `head` | 0° | −12° a 12° |
| `shoulder_R` | 26° | −40° a 60° |
| `shoulder_L` | −26° | −60° a 40° |
| `elbow_R`, `elbow_L` | −16° | −135° a 135° |
| `wrist_R`, `wrist_L` | 0° | −35° a 35° |
| `hip_R`, `hip_L` | 0° | −15° a 15° |
| `knee_R`, `knee_L` | 0° | −35° a 35° |
| `ankle_R`, `ankle_L` | 0° | −20° a 20° |
| `gaze_x` | 0; unidades locales de cabeza | −1,8 a 1,8 |
| `gaze_y` | 0; unidades locales de cabeza | −0,8 a 0,8 |
| `blink` | 0; proporción de cierre | 0 a 1 |

Los límites son límites de autoría del motor, no una garantía de que toda combinación produzca una pose atractiva. Las acciones incluidas mantienen las piernas en reposo y los pies apoyados. El rig no tiene cinemática inversa ni resuelve colisiones.

`gaze_x` y `gaze_y` no son píxeles del video. Se miden dentro de la cabeza y luego se aplica la escala 5,25. Por eso `lookAt(1, 0)` produce un desplazamiento pequeño y apropiado; `lookAt(100, 0)` es un error.

```javascript
rig.setPose('P09');
rig.setControls({head: -4, gaze_x: -1});
```

`setControls` recibe sólo los valores que querés cambiar y conserva el resto del estado actual. Los controles desconocidos, los números no finitos y los valores fuera del intervalo producen un error explicativo. No existe un control para afinar las piernas o estirar la cabeza.

## 05 · Las 12 poses nuevas

Las primeras ocho poses se conservan. Se suman estas doce, disponibles en el visor y por código:

| Código | Pose | Uso |
|---|---|---|
| P09 | Escucha | Recibir una consulta y prestar atención. |
| P10 | Asiente | Estado de un asentimiento corto. |
| P11 | Presenta a izquierda | Acompañar un texto a la izquierda de la imagen. |
| P12 | Presenta con ambas | Abrir una explicación o comparar dos opciones. |
| P13 | Señala a izquierda | Indicar una zona superior izquierda. |
| P14 | Señala abajo | Acompañar un dato o contenido inferior. |
| P15 | Observa arriba | Dirigir la atención mediante los ojos. |
| P16 | Acompaña | Gesto tranquilo con ambas manos abiertas. |
| P17 | Listo para trabajar | Actitud firme, manos recogidas. |
| P18 | Pregunta | Duda o invitación a pensar una respuesta. |
| P19 | Mira a derecha | Reaccionar a información ubicada a la derecha. |
| P20 | Despedida | Cierre amable con una mano levantada. |

```javascript
rig.setPose('P13');
await rig.transitionToPose('P18', {
  seconds: 0.8,
  ease: 'easeInOutSine'
});
```

Una transición interpola los controles entre dos estados. No inventa un recorrido libre de cruces entre brazos y cuerpo. Revisar los cuadros intermedios si se conectan poses muy distintas.

![Doce poses adicionales del F13](../04_Poses/FIXIE_F13_poses_adicionales.png)

## 06 · Ojos y manos

Las 12 expresiones E01 a E12 mantienen los dos sensores dentro del visor: neutral, atento, contento, sorprendido, pensando, concentrado, preocupado, tranquilo, orgulloso, cansado, guiño y reposo.

```javascript
rig.setPose('P12');
rig.setExpression('E03');
rig.lookAt(0.8, -0.2);
rig.setHands({R: 'open', L: 'open'});
rig.blink({seconds: 0.19});
```

Las manos admiten `relaxed`, `open`, `point` y `fist`. Conservan tres dedos más pulgar, con las ocultaciones propias del dibujo. Los sensores y las manos son estados discretos: el sistema no transforma lentamente una mano abierta en un puño mediante deformación de sus trazos.

El método `blink` usa el reloj interactivo del navegador. Para una exportación reproducible, escribir los parpadeos en `blinks` del JSON. `renderAt` cancela un parpadeo interactivo y calcula el cuadro sólo a partir de la línea de tiempo.

El visor y la carcasa de cabeza no se achican para crear expresiones. No se agregan pupilas, cejas ni boca. Para representar atención, basta combinar dirección de mirada, una inclinación pequeña y una mano apropiada.

## 07 · Anatomía de una acción JSON

El archivo `ejemplos/C01_presentacion.json` es una acción completa y editable. Su estructura se puede reducir a esto:

```json
{
  "name": "Mi presentación",
  "seconds": 4,
  "fps": 24,
  "stateMode": "hold",
  "ease": "smoothstep",
  "frames": [
    {"t": 0, "pose": "P01"},
    {"t": 0.8, "pose": "P12",
     "ease": "easeOutCubic"},
    {"t": 2.4, "pose": "P12",
     "params": {"head": -3, "gaze_x": -0.6}},
    {"t": 3.5, "pose": "P01"},
    {"t": 4, "pose": "P01"}
  ],
  "blinks": [[0.7, 0.9], [2.7, 2.9]]
}
```

Un keyframe define un estado en un instante, no un cuadro de video. `t` se mide en segundos. Debe haber por lo menos dos keyframes, el primero en 0 y el último en `seconds`. Los tiempos crecen estrictamente: no puede haber dos estados distintos con el mismo tiempo.

Cada keyframe se resuelve en este orden: valores de reposo, valores de la pose elegida y cambios de `params`. La expresión y las manos se toman de la pose, salvo que se indiquen explícitamente. **No se heredan automáticamente los controles del keyframe anterior.**

| Operación | Cómo completa los controles faltantes |
|---|---|
| `setPose` | Reposo más pose. |
| `setControls` | Conserva el estado actual y cambia lo indicado. |
| Keyframe JSON | Reposo más pose, más `params` de ese keyframe. |

Para sostener un gesto, repetir la pose en dos tiempos. Si una mano debe permanecer abierta durante la espera, conservar ese estado en ambos keyframes. El esquema `clip.schema.json` ayuda a detectar nombres y tipos incorrectos en un editor; el motor también revisa orden, duración y límites.

## 08 · Curvas y cambios de estado

El motor calcula primero el progreso entre dos tiempos: `u = (t − inicio) / (fin − inicio)`. Luego aplica una curva y mezcla los ángulos. La curva indicada en un keyframe controla **la llegada a ese keyframe**.

| Curva | Sensación | Valor cuando u = 0,5 |
|---|---|---|
| `smoothstep` | Empieza y termina suave | 0,5 |
| `linear` | Velocidad constante | 0,5 |
| `easeInQuad` | Sale despacio y acelera | 0,25 |
| `easeOutCubic` | Sale rápido y se asienta | 0,875 |
| `easeInOutSine` | Ida y llegada suaves | 0,5 |

Estas curvas no producen sobrepaso del intervalo. Para Fixie suelen funcionar mejor que rebotes elásticos en placas rígidas. La cabeza puede seguir al brazo con un retraso corto, usando keyframes separados.

`stateMode` define cuándo cambia el dibujo de los ojos y las manos:

- **`hold`:** mantiene el estado anterior hasta llegar al tiempo del próximo keyframe.
- **`midpoint`:** cambia al próximo estado en la mitad temporal del tramo. Es el modo de compatibilidad de A01 a A04 y el valor por defecto.

La elección no cambia la interpolación numérica. A05 a A08 usan `hold`. Para ocultar un cambio de ojos dentro de un parpadeo, colocar un intervalo de `blinks` que cruce el instante del cambio.

No confundir `ease` con `stateMode`: la curva controla el movimiento; el modo controla el reemplazo de dibujos. El punto medio temporal no se adelanta al usar una curva rápida.

## 09 · Tiempo, cuadros y bucles

La animación se calcula en segundos. La velocidad del monitor no determina su duración. La reproducción usa un reloj de tiempo transcurrido; una exportación usa tiempos fijos:

```javascript
const fps = 24;
const seconds = 4;
const count = Math.round(seconds * fps);
for (let frame = 0; frame < count; frame++) {
  const t = frame / fps;
  rig.renderAt('A06', t);
  // Exportar este cuadro antes de pasar al siguiente.
}
```

Un video de 4 segundos a 24 fps contiene 96 cuadros. A 30 fps contiene 120. Cambiar los fps aumenta o reduce la cantidad de muestras, no la duración del gesto. En cambio `play('A06', {speed: 2})` reproduce la acción de 4 segundos en 2 segundos reales.

Para un bucle limpio, el estado de `t = 0` y el de `t = seconds` deben coincidir. Los ocho ciclos incluidos vuelven a neutral. No hace falta agregar como último archivo un cuadro duplicado del inicio: el primer cuadro de la siguiente repetición cumple esa función.

Para una acción que termina en otro gesto, sostener la pose final al menos 0,2 segundos antes del cierre. El exportador toma instantes hasta `(count − 1) / fps`, no un cuadro adicional en `seconds`.

No usar números aleatorios sin una semilla o sin guardar sus tiempos dentro del JSON. Un parpadeo aleatorio durante el render puede cambiar el resultado entre dos exportaciones del mismo plano.

## 10 · Reproducir, pausar y encadenar

```javascript
rig.play('A02', {loop: true, speed: 1});
rig.pause();
rig.seek(1.2);

// Una sola pasada. La promesa termina al completar
// la acción o al cancelarla.
const result = await rig.playOnce('A05');
if (result.finished) {
  await rig.playOnce('A06');
}
```

`pause` conserva el estado visible y cancela una espera pendiente de `playOnce` con `{finished: false}`. `seek` necesita una acción previamente seleccionada. Para elegir una acción y un instante a la vez, usar `renderAt`.

```javascript
rig.renderAt('A06', 1.2);
await rig.playSequence(['A02', 'A06', 'A08']);
```

La secuencia anterior dura 12 segundos a velocidad 1. No agrega transiciones inventadas entre acciones: cada ciclo ya cierra en neutral. Para unir gestos que no compartan el mismo estado, escribir una transición o una línea de tiempo que incluya esa unión.

Los métodos manuales `setPose`, `setControls`, `setHands`, `setExpression` y `lookAt` detienen la acción para que el cambio no sea sobreescrito en el próximo cuadro. Para cambios que deban suceder durante la reproducción, escribirlos como keyframes.

## 11 · Catálogo de las ocho acciones

| Código | Acción | Actuación |
|---|---|---|
| A01 | Espera | Microgestos y parpadeos. |
| A02 | Saludo | Mano arriba, dos movimientos de muñeca y regreso. |
| A03 | Explica | Una palma presenta la información. |
| A04 | Celebra | Ambos brazos suben y se asientan. |
| A05 | Piensa | Mano bajo el mentón, pausa y regreso. |
| A06 | Presenta | Ambas manos abiertas acompañan el mensaje. |
| A07 | Asiente | Escucha y dos inclinaciones pequeñas de cabeza. |
| A08 | Despedida | Gesto breve de cierre con la mano izquierda. |

Cada acción dura 4 segundos y tiene 24 fps como referencia de exportación. Las ocho están en el motor y se entregan en MP4 y WebM con alfa. A01 a A04 también conservan las secuencias PNG ZIP de la primera entrega. Para A05 a A08, o para un JSON propio, el exportador puede producir la secuencia cuando se necesite.

El MP4 lleva fondo marfil. El WebM VP9 conserva transparencia. Las poses PNG y los SVG no dependen de un reproductor de video. Los archivos están en `../06_Animacion`; `indice.json` indica qué formatos acompañan cada acción.

## 12 · Exportar PNG y SVG desde JavaScript

Primero elegir el cuadro exacto. El resultado es reproducible aunque la página se haya reproducido antes a otra velocidad.

```javascript
rig.renderAt('A06', 1.2);
const png = await rig.exportPNG({
  width: 1080,
  height: 1920,
  background: 'transparent'
});
const link = document.createElement('a');
link.href = png;
link.download = 'Fixie_A06_1_2s.png';
link.click();
```

`exportPNG` devuelve una URL de datos PNG y admite `transparent` o `paper`. Ajusta el personaje dentro del lienzo manteniendo su proporción; no estira el cuerpo para llenar un Reel. Las dimensiones admitidas van de 1 a 4096 píxeles por eje.

Para conservar el vector del cuadro:

```javascript
rig.renderAt('A05', 1.4);
const text = rig.getSVG();
const blob = new Blob([text], {
  type: 'image/svg+xml'
});
const url = URL.createObjectURL(blob);
// Descargar url con un enlace y luego liberarla:
// URL.revokeObjectURL(url);
```

El SVG exportado contiene las transformaciones del instante y los dibujos actuales de manos y ojos. Es una imagen estática editable; no incluye por sí mismo el reproductor JavaScript. Para que siga moviéndose, conservar el motor y la línea de tiempo.

## 13 · Trabajar con Python o Node

El cálculo de movimiento en Python usa la misma especificación. Se puede obtener un estado y generar su SVG sin Chromium, FFmpeg ni paquetes externos:

```python
import json
from fixie_f13 import animation_data, build
from movimiento import normalize_clip, sample_normalized

data = animation_data()
clip = normalize_clip(json.load(open('mi_clip.json')), data)
state = sample_normalized(clip, 1.2, data['default'])
document = build(
    state['expression'],
    state['params'],
    state['hands']
)
```

El ejemplo completo ya configura los imports. Desde la raíz del repositorio:

```text
python FIXIE_F13/08_Animacion_por_codigo/ejemplos/animar_python.py --time 1.2
```

Escribe `08_Animacion_por_codigo/salidas/cuadro.svg`. Se pueden indicar `--clip` y `--out`. El resultado es vectorial; para rasterizarlo o producir video se usa el exportador con navegador.

En Node, `require('./fixie-engine.js')` permite validar y muestrear un JSON sin un DOM. El ejemplo `validar_clip.cjs` recibe la ruta y un tiempo opcional:

```text
node FIXIE_F13/08_Animacion_por_codigo/ejemplos/validar_clip.cjs FIXIE_F13/08_Animacion_por_codigo/ejemplos/C01_presentacion.json 1.2
```

Node imprime el estado. Para dibujar, necesita un navegador o un sistema que interprete los SVG. No se incluye un renderizador de Canvas para Node.

## 14 · Producir video desde un JSON

Se necesita Python 3.11+, las dependencias de `../herramientas/requirements.txt`, Chromium y FFmpeg con H.264 y VP9. No hace falta instalar esas herramientas para usar los ejemplos HTML; se usan para producir los archivos de video.

Desde la raíz del repositorio, este comando renderiza el ejemplo de 4 segundos:

```text
python FIXIE_F13/herramientas/exportar.py --videos --clip-json FIXIE_F13/08_Animacion_por_codigo/ejemplos/C01_presentacion.json --name C01_presentacion --no-sequence
```

El ejemplo de 12 segundos admite un formato vertical:

```text
python FIXIE_F13/herramientas/exportar.py --videos --clip-json FIXIE_F13/08_Animacion_por_codigo/ejemplos/C02_consejo_reel.json --name C02_consejo --width 1080 --height 1920 --fps 30 --no-sequence
```

Las salidas de acciones propias van, por defecto, a `08_Animacion_por_codigo/salidas`. Se entregan MP4, WebM con alfa, un PNG de muestra y un índice. Quitar `--no-sequence` agrega un ZIP con los PNG transparentes numerados.

`--output-dir` permite elegir otra carpeta. Conviene usarlo para conservar varias resoluciones. Para las acciones de catálogo, `--only` se puede repetir: por ejemplo `--only A05 --only A06`. Sin `--only` se renderizan las ocho.

Las dimensiones de video deben ser pares, de 2 a 4096 por eje. Los fps admitidos son enteros de 1 a 60. Se producen `round(seconds × fps)` cuadros, de modo que duraciones no divisibles por un cuadro se redondean a la muestra más cercana.

El render usa el mismo motor del visor, con un servidor temporal sólo en localhost. Calcula `n / fps`, exporta cada PNG y luego codifica los videos. No captura la pantalla a velocidad real ni depende de que la PC reproduzca la vista previa con fluidez. Si se usa un Chromium propio, se puede pasar su ruta mediante `--chromium`.

## 15 · API de referencia

| Método | Resultado y efecto |
|---|---|
| `createController(svg, data)` | Crea un controlador para un SVG insertado. |
| `setPose(id)` | Detiene y aplica una pose completa. |
| `setControls(params)` | Detiene y cambia controles del estado actual. |
| `setExpression(id)` | Detiene y cambia los dos sensores. |
| `setHands({R, L})` | Detiene y cambia una o ambas manos. |
| `lookAt(x, y)` | Detiene y ajusta la mirada local. |
| `blink({seconds})` | Parpadeo interactivo breve. |
| `addClip(id, json)` | Valida y registra una acción propia. |
| `renderAt(id, t)` | Detiene y dibuja el instante exacto. |
| `play(id, {loop, speed})` | Reproduce con reloj del navegador. |
| `pause()` | Detiene sin volver a neutral. |
| `seek(t)` | Recorre la acción seleccionada y la deja detenida. |
| `playOnce(id)` | Promesa con `finished: true` o `false`. |
| `playSequence(ids)` | Promesa para una secuencia finita, sin transiciones agregadas. |
| `transitionToPose(id, options)` | Promesa para llegar desde el estado actual a una pose. |
| `getState()` | Copia del estado, sin modificar el motor al editarla. |
| `getSVG()` | Texto vectorial del cuadro actual. |
| `exportPNG(options)` | Promesa con una URL de datos PNG. |
| `node(id)` | Elemento de una pieza de esta instancia. |
| `destroy()` | Cancela la animación, el parpadeo y libera el controlador. |

Los setters devuelven el controlador, por lo que se pueden encadenar. `playOnce`, `playSequence` y `transitionToPose` devuelven promesas. `pause` cancela una promesa de reproducción pendiente con `finished: false`; no hace falta usar una excepción para cancelar una secuencia.

Las funciones puras del módulo son `normalizeClip(clip, data)`, `sampleClip(clip, t, data)`, `validateControls(params, data)` y las cinco funciones de `easing`. No necesitan una pantalla. `rig.onFrame` puede recibir una función para actualizar una interfaz:

```javascript
rig.onFrame = ({state, time, playing}) => {
  console.log(time, state.expression, playing);
};
```

No se garantiza que el callback ocurra exactamente 24 veces por segundo: la vista previa sigue al navegador. La exportación usa sus propios instantes fijos y no depende de ese callback.

## 16 · Reglas para que siga siendo F13

Conservar cabeza, pecho, hombros, pantorrillas y botas. Para una pose nueva se cambian articulaciones y estados de sensores o manos; no se editan las carcasas para disimular un giro. La raíz puede desplazarse para una entrada gráfica, pero ese desplazamiento no constituye una caminata con apoyo físico.

Las acciones incluidas tienen los pies plantados. Para una caminata nueva hay que desarrollar contactos y transferencia de peso; no basta con oscilar las piernas y mover la raíz. El sistema no incluye IK ni evita automáticamente cruces de piezas.

Revisar el gesto entero, especialmente la mano junto a la cabeza y los cruces de brazos sobre el torso. Un rango permitido puede producir una superposición poco convincente si se combina con otro control extremo. Para las escenas frecuentes, conviene comenzar con una de las 20 poses probadas.

La expresión debe leerse en un teléfono: una mirada pequeña, un parpadeo y un gesto claro suelen comunicar mejor que muchos cambios simultáneos. Una emoción se sostiene; no se cambia el sensor en cada palabra de la locución.

## 17 · Pruebas, reconstrucción y diagnóstico

Para validar el motor puro:

```text
node FIXIE_F13/08_Animacion_por_codigo/tests_motor.cjs
```

Las comprobaciones completas están en `../herramientas/validar.py` y `../herramientas/validar_codigo.py`. Revisan geometría rígida, encuadres, transparencia, datos erróneos, concordancia JavaScript/Python, reproducción, cancelación de secuencias y varias instancias. Sus informes están en `../07_Produccion/VALIDACION.json` y `VALIDACION_CODIGO.json` de esta carpeta.

Si se cambian poses, controles o acciones en Python, regenerar en este orden:

```text
python FIXIE_F13/herramientas/fixie_f13.py --build
python FIXIE_F13/herramientas/crear_laminas.py
python FIXIE_F13/herramientas/crear_visor.py
python FIXIE_F13/herramientas/crear_ejemplos_codigo.py
```

Luego renderizar las poses y los ciclos que cambiaron. El código del motor vive en `fixie-engine.js`; los datos se generan desde `fixie_f13.py`. El visor integra una copia del motor al construirse, por eso hay que regenerarlo cuando cambia el JavaScript.

| Síntoma | Qué revisar |
|---|---|
| Cambia el otro brazo | R/L son anatómicos. Empezar con P11 o P13 para la izquierda de la imagen. |
| La aleta cambia de lado | Se espejó todo el SVG. Cambiar el brazo, no el personaje. |
| El control vuelve solo | Un método manual detuvo la acción o un keyframe omitió la pose. |
| Salta una mano | Revisar `stateMode` y el instante del reemplazo de dibujo. |
| Error al cargar JSON | Revisar el mensaje, tipos, nombres, orden de tiempos y estado final. |
| Los pies patinan | Se movió la raíz o las piernas sin resolver los apoyos. |
| El video cambia de proporción | Usar el exportador con ajuste uniforme; no estirar el SVG. |
| Otro personaje comparte los ojos | Crear controladores separados y no usar IDs globales para buscar sus piezas. |
| Un WebM se ve negro detrás | Puede ser la vista previa del reproductor; revisar el alfa en el editor o usar PNG. |

Las líneas de tiempo se pueden versionar en Git como JSON. Eso permite conservar el dibujo y modificar una escena revisando sólo poses, tiempos y curvas.
