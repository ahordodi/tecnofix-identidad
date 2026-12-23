# Fixie F13 · Guía de movimiento dinámico

TECNOFIX · Versión 1.3 · 11 de diciembre de 2026.

El nuevo movimiento usa el mismo SVG frontal del F13. La mejora se obtiene con cambios de peso, apoyos de pies, preparación de cada gesto y tiempos propios para cabeza, hombros, codos y muñecas.

## 1. Qué cambió en la actuación

Antes, la mayoría de los gestos mantenía cadera y piernas quietas. Ahora el centro del cuerpo se desplaza y las piernas ajustan sus ángulos para sostener las botas. Un saludo empieza con una preparación breve; la cabeza acompaña después del cuerpo y la muñeca completa el gesto. El movimiento regresa con una recuperación suave.

Las curvas se calculan por canal. La mirada puede adelantarse al brazo, los dos brazos pueden llegar en momentos diferentes y una muñeca puede seguir moviéndose mientras el torso se acomoda. La interpolación cúbica monótona conserva los límites entre claves y la continuidad de velocidad. Las pequeñas pasadas de largo están dibujadas en los valores de las claves; no se agrega un resorte que pueda deformar el personaje.

Los cambios de expresión se colocan en el centro de un parpadeo. Fixie sigue expresándose con sus dos sensores y su postura.

## 2. Usar el estudio

Abrí `FIXIE_F13/ABRIR_FIXIE.html` después de descargar el proyecto. Elegí D01 a D10, ajustá amplitud y velocidad y usá **Comparar con la versión anterior**. El deslizador de tiempo permite detener cualquier cuadro.

**PNG transparente** descarga una imagen de 1280 × 1600 del personaje. **SVG editable** descarga la geometría vectorial del mismo cuadro, con sus grupos. El fondo de vista previa y la comparación no se exportan dentro del dibujo.

Las opciones A01 a A08 conservan las acciones anteriores. Las poses detenidas del rig siguen siendo P01 a P20. Las ilustraciones P01 a P40 de la carpeta `09_Catalogo_40_poses` tienen su propio catálogo.

## 3. Empezar por código

El estudio expone `FIXIE.engine`. Probá estas llamadas de a una en la consola del navegador:

```javascript
const rig = FIXIE.engine;
rig.play('D02', {loop: true, speed: 1});
rig.pause();
rig.renderAt('D02', 1.25);
rig.setIntensity(0.65);
```

Para pasar desde una actuación en curso a otra, con una transición de cuerpo completo:

```javascript
await rig.playAction('D06', {
  transitionSeconds: 0.35,
  loop: true,
  speed: 1
});
```

La transición interpola la posición del cuerpo y los objetivos de los pies. Cuando ambos movimientos tienen las botas apoyadas en el mismo lugar, las botas conservan su sitio durante la mezcla. Si se cancela con `rig.pause()`, la transición queda cancelada y no inicia otra reproducción al terminar.

Las secuencias que recorren las acciones completas también pueden usar la API existente:

```javascript
await rig.playSequence(['D02', 'D06', 'D08']);
```

Cada acción comienza y termina en el mismo apoyo. `setIntensity` admite valores de 0 a 1 y cambia la amplitud de cuerpo, brazos, mirada y pasos; conserva los parpadeos y la selección de expresión. El estudio ofrece 25 % a 100 %. La velocidad modifica el tiempo, sin aumentar los ángulos.

## 4. Integrar en una página propia

Insertá el SVG del personaje dentro de tu HTML. El maestro está en `02_Vector/FIXIE_F13_master.svg`; los SVG de `10_Rig_Dinamico/02_Cuadros` también son geometría editable. El controlador necesita el elemento `svg` dentro del documento.

Desde una página situada en `10_Rig_Dinamico`, cargá estos recursos locales, en este orden:

```html
<script src="../08_Animacion_por_codigo/fixie-engine.js"></script>
<script src="../08_Animacion_por_codigo/fixie-data.js"></script>
<script src="fixie-dynamics.js"></script>
<script src="fixie-actions.js"></script>
<script>
  const rig = FixieDynamics.createController(
    document.querySelector('svg'), FIXIE_DATA, FIXIE_ACTIONS
  );
  rig.renderAt('D01', 0);
  rig.play('D02', {loop: true});
</script>
```

El motor conserva los métodos de pose, expresión, manos, mirada, pausa, reproducción y exportación del SDK anterior. Cada controlador aísla sus IDs; se pueden usar dos personajes en una página.

La IK se aplica al muestrear las acciones dinámicas y sus transiciones. Las poses y los controles clásicos directos conservan su comportamiento FK. Para desplazar la cadera manteniendo los apoyos, editá `tracks.root_x` y `tracks.root_y` dentro de una acción dinámica.

Para exportar un cuadro:

```javascript
rig.renderAt('D10', 1.24);
const svgEditable = rig.getSVG();
const pngTransparente = await rig.exportPNG({
  width: 1080, height: 1350, background: 'transparent'
});
```

## 5. Apoyos y coordenadas

Los controles siguen usando el escenario de 1280 × 1600 unidades. X crece hacia la derecha de la imagen; Y crece hacia abajo. L y R son los lados anatómicos de Fixie: su lado R se ve a la izquierda en la vista frontal.

Los tobillos de reposo están en R `(499, 1319)` y L `(781, 1319)`. Las trayectorias de pies indican desplazamientos respecto de esos puntos. La cadera comienza ocho unidades más baja que en la postura rígida, para dejar una flexión pequeña de trabajo en las rodillas.

El controlador calcula la cadena cadera → rodilla → tobillo con las longitudes reales del SVG. Mantiene la misma rama de flexión y compensa el ángulo de tobillo para conservar la orientación de cada bota. No escala muslos, pantorrillas ni botas.

La ampliación usa estos límites locales para las piernas. Los controles de cabeza, torso y brazos conservan los límites del motor base.

| Control | Límite en grados |
|---|---|
| `hip_R`, `hip_L` | −40 a 40 |
| `knee_R`, `knee_L` | −90 a 35 |
| `ankle_R`, `ankle_L` | −60 a 60 |

En D01 a D08 los dos objetivos de pie quedan fijos. En D09 se levanta un pie mientras el otro queda en su punto; después cambian los apoyos. D10 mueve los dos pies durante el vuelo y absorbe la caída bajando la cadera después de apoyar.

La cámara usa un margen de `viewBox="-80 -70 1440 1800"`. Las coordenadas del esqueleto siguen siendo las mismas; ese margen permite que las manos barran los costados sin recortarse. Las exportaciones conservan su proporción.

## 6. Editar una acción

Las acciones están en `acciones.json`. Los canales usan listas de `[segundo, valor]`. Cada canal comienza en 0 y termina en `seconds`, con tiempos estrictamente crecientes. Las claves no necesitan coincidir entre articulaciones.

Ejemplo de una nueva acción corta con ambos pies apoyados:

```javascript
const miAccion = {
  kind: 'fixie-dynamic', id: 'D11',
  name: 'Mira y acompaña', seconds: 4, fps: 30,
  tracks: {
    root_x: [[0, 0], [0.6, 12], [2.7, -10], [4, 0]],
    root_y: [[0, 8], [0.8, 13], [2.6, 10], [4, 8]],
    body: [[0, 0], [0.7, 1.8], [2.8, -1.4], [4, 0]],
    head: [[0, 0], [0.9, -3], [3, 2.5], [4, 0]],
    gaze_x: [[0, 0], [0.3, 1], [2.2, -0.7], [4, 0]]
  }
};
rig.addAction(miAccion);
rig.play('D11');
```

Los canales omitidos conservan la postura de trabajo. Las piernas se calculan con IK; no se escriben `hip_*`, `knee_*` ni `ankle_*` dentro de `tracks`. Para una acción FK manual se puede seguir usando el formato del SDK anterior y `rig.addClip`.

Para levantar un pie, agregar `feet` con trayectorias de desplazamiento. Un Y negativo levanta el tobillo. El otro pie permanece apoyado si se omite su trayectoria:

```javascript
miAccion.feet = {
  L: {
    x: [[0, 0], [1, 12], [1.8, 0], [4, 0]],
    y: [[0, 0], [1, -20], [1.8, 0], [4, 0]]
  }
};
```

Cada pie también acepta `angle` en grados. Las acciones entregadas mantienen sus botas horizontales. Los estados opcionales `expressions` y `hands` usan `[tiempo, estado]`; cada estado de manos especifica R y L. `blinks` contiene intervalos `[inicio, fin]`.

Antes de crear un bucle, igualá sus valores de inicio y cierre. Acompañá un movimiento grande de la raíz con objetivos alcanzables para los pies. El solver informa los objetivos fuera de alcance y conserva las longitudes; los valores que excedan los límites de autoría se rechazan.

## 7. Calcular estados sin navegador

El módulo permite calcular estados en Node. Esto sirve para generar keyframes, preparar una integración o revisar trayectorias antes de dibujarlas:

```javascript
const D = require('./fixie-dynamics.js');
const fuente = require('../08_Animacion_por_codigo/fixie-data.js');
const acciones = require('./acciones.json');
const datos = D.prepareData(fuente);
const accion = D.normalizeAction(acciones.D02, datos);
const cuadro = D.sampleAction(accion, 1.25, datos, {intensity: 1});
console.log(cuadro.params, cuadro.motion.feet);
```

La misma acción, tiempo y amplitud producen el mismo estado; no se usa azar. El muestreo es independiente de cuántos cuadros se hayan reproducido antes. Esto permite buscar un instante, exportar por lotes y repetir un render.

## 8. Producción y revisión

Para una publicación, probá primero D01, D02, D03, D06 o D08. Para un momento de énfasis, usá D04 o D10. D09 muestra dos pasos en el lugar en vista frontal. La amplitud de 0,55 a 0,75 resulta útil al acompañar texto; 1 muestra toda la actuación diseñada.

Los MP4 tienen fondo marfil; los WebM VP9 y los PNG conservan transparencia. Los videos nativos se exportan a 1080 × 1350 y 30 fps, sin audio. La comparación dura doce segundos y muestra saludo, pasos y salto.

La prueba matemática revisa 19.240 estados en cuatro amplitudes, con muestreo a 120 Hz. La prueba de navegador revisa apoyos del SVG real, carcasas, encuadre, pausa, transiciones, cancelación y exportaciones. La revisión visual debe comprobar además el contacto entre piezas, el recorrido de las manos y la lectura de cada gesto.

El rig sigue siendo frontal y 2D. Las diez acciones tienen trayectorias diseñadas; las escenas de taller ilustradas del catálogo mantienen su uso como imágenes completas. Esta ampliación no convierte esas ilustraciones en articulaciones.
