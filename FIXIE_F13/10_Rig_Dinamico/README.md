# Fixie F13 · Rig dinámico v1.3

**Movimiento de cuerpo completo con las piezas originales del F13.** La cadera cambia de peso, las rodillas y los tobillos sostienen los apoyos, y cabeza, brazos y muñecas llegan con tiempos diferentes.

![Comparación del rig anterior con el movimiento nuevo](COMPARACION_RIG_F13.gif)

## Abrirlo

Descargá o actualizá el repositorio y abrí **`FIXIE_F13/ABRIR_FIXIE.html`**. También podés usar **[`VER_RIG_DINAMICO.html`](VER_RIG_DINAMICO.html)** dentro de esta carpeta. El estudio incluye:

- Diez acciones nuevas, además de las ocho anteriores.
- Comparación simultánea con el movimiento anterior y el mismo encuadre.
- Controles de amplitud, velocidad, pausa y recorrido del tiempo.
- Descarga de PNG transparente y SVG vectorial editable del cuadro elegido.
- Las veinte poses y las doce expresiones del rig frontal.

En GitHub el HTML se muestra como código. Descargá el proyecto y abrilo localmente para usar los controles. Si el navegador tiene activada la preferencia de movimiento reducido, el estudio empieza pausado.

## Acciones nuevas

Todas duran cuatro segundos, vuelven a la postura de inicio y se pueden reproducir en bucle.

| Código | Acción | Desarrollo |
|---|---|---|
| D01 | Espera con balance | Cambios de peso pequeños, parpadeo y manos sueltas. |
| D02 | Saludo con impulso | Preparación de cuerpo, subida del brazo y onda de muñeca. |
| D03 | Explica con intención | Mirada previa, dos acentos y recuperación. |
| D04 | Celebra con rebote | Preparación y dos rebotes con las botas apoyadas. |
| D05 | Piensa y encuentra | Mirada, mano al mentón y acomodación del peso. |
| D06 | Presenta con ambas | Apertura de brazos con llegada desfasada. |
| D07 | Asiente con el cuerpo | Dos acentos de cabeza acompañados por torso y piernas. |
| D08 | Despedida cálida | Saludo más pequeño y cierre progresivo. |
| D09 | Pasos en el lugar | Dos pasos frontales alternos con un pie de apoyo. |
| D10 | Saltito con aterrizaje | Preparación, vuelo, apoyo y absorción del impacto. |

## Ver la mejora

- [Comparación de doce segundos en MP4](01_Videos/COMPARACION_RIG_F13.mp4): saludo, pasos y salto, antes y después.
- [Videos individuales](01_Videos): MP4 con fondo marfil y WebM VP9 transparente.
- [Cuadros de ejemplo en PNG y SVG nativo](02_Cuadros).
- [Guía de animación y ejemplos de código](GUIA_RIG_DINAMICO.md).
- [Guía en PDF](GUIA_RIG_DINAMICO.pdf).

El GIF y el video comparan las mismas piezas y el mismo encuadre; la diferencia está en los controles y los tiempos de movimiento. En pasos, la referencia anterior usa su acción de espera porque esa versión no tenía un paso equivalente.

## Archivos de código

[`fixie-dynamics.js`](fixie-dynamics.js) agrega apoyos por cinemática inversa, curvas por canal y transiciones al motor existente. [`acciones.json`](acciones.json) contiene la actuación editable; [`fixie-actions.js`](fixie-actions.js) permite cargarla sin `fetch` ni servidor. El motor base se conserva en `../08_Animacion_por_codigo`.

Las veinte poses del rig, las cuarenta ilustraciones del catálogo y las diez acciones dinámicas son recursos distintos. Esta ampliación anima las piezas del SVG frontal. Las carcasas, la cabeza y las botas conservan sus trazos y dimensiones; se giran y desplazan por sus articulaciones.

## Comprobaciones

- [Prueba matemática del motor](VALIDACION_MOTOR.json): apoyos, bucles, límites y transiciones.
- [Prueba del navegador](VALIDACION_NAVEGADOR.json): geometría, encuadre, reproducción y exportación.
- [Comprobación de videos](01_Videos/VALIDACION_VIDEOS.json): tamaño, cuadros, duración y transparencia decodificada.

Desde la raíz del proyecto:

```bash
node FIXIE_F13/10_Rig_Dinamico/tests_motor.cjs --report
python FIXIE_F13/10_Rig_Dinamico/herramientas/verificar_rig.py
```

## Reconstruir

El motor JavaScript funciona sin dependencias externas. Las herramientas de producción usan Python 3.11+, Playwright, Chromium y FFmpeg; la verificación de PNG usa Pillow y la guía PDF usa ReportLab. FFmpeg y Node deben estar en el PATH.

```bash
python -m pip install -r FIXIE_F13/10_Rig_Dinamico/herramientas/requirements.txt
python -m playwright install chromium
```

```bash
python FIXIE_F13/10_Rig_Dinamico/herramientas/construir_rig.py
python FIXIE_F13/10_Rig_Dinamico/herramientas/exportar_movimiento.py --all
python FIXIE_F13/herramientas/crear_manual.py --dynamic --source FIXIE_F13/10_Rig_Dinamico/GUIA_RIG_DINAMICO.md --output FIXIE_F13/10_Rig_Dinamico/GUIA_RIG_DINAMICO.pdf
```

La exportación crea MP4 y WebM a 1080 × 1350, 30 fps, cuadros SVG/PNG de ejemplo y la comparación. Para regenerar solo un movimiento:

```bash
python FIXIE_F13/10_Rig_Dinamico/herramientas/exportar_movimiento.py --only D02 --no-comparison
```

Los generadores reemplazan sus salidas. Guardá los cambios antes de regenerar si editaste un archivo a mano. El generador habitual `FIXIE_F13/herramientas/crear_visor.py` también abre esta versión nueva del estudio.
