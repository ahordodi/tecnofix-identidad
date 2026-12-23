# Fixie F13 · Alerta en el taller

Guía de la animación por código · TECNOFIX · Motor 2.2

El corto dura **30 segundos** y tiene 900 cuadros a 30 fps, en formato 4:5 de 1080 × 1350. El MP4 muestra la escena completa. El MOV y el WebM contienen a Fixie aislado, con transparencia. Las tres salidas son mudas y vuelven al comienzo sin duplicar el último cuadro.

## Revisar y cambiar el movimiento

1. Descomprimí el proyecto y abrí `ABRIR_FIXIE.html` en Chrome o Edge. La primera opción es **Corto · Fixie · Alerta en el taller**.
2. Pausá y usá **Vista** para seguir la mano de Fixie que te interesa. La derecha de Fixie aparece a tu izquierda cuando mira de frente. Probá la reproducción a ¼× o avanzá con −1 y +1.
3. **Taller** activa o desactiva la computadora, el botón y el fondo. **Fondo** alterna los colores detrás del personaje. El zoom y el decorado solo afectan la vista. SVG y PNG guardan el personaje entero con transparencia.
4. Para una prueba rápida, cambiá un valor en **Movimiento**, pulsá **Probar animación** y elegí **Guardar JSON**. Guardá con otro nombre, por ejemplo `mi_toma.json`, antes de cambiar de movimiento.
5. Para trabajar en segundos, editá `corto/coreografia.cjs`. El archivo `corto/taller.json` se genera a partir de ese programa. Si editaste tu JSON en el visor, usá directamente tu archivo al exportar.

## Qué pasa en cada tramo

| Tiempo | Acción | Qué controlar |
| --- | --- | --- |
| 0–4 s | Saluda con la izquierda | La palma queda hacia cámara y la muñeca acompaña el vaivén |
| 4–8 s | Ve una alerta y da un paso lateral | El cuerpo carga el peso sobre una bota antes de levantar la otra |
| 8–12 s | Piensa y encuentra una pista | La mano derecha llega al mentón y deja los ojos visibles |
| 12–18 s | Pulsa el botón y sigue el diagnóstico | Mirá los cuadros 398 y 399. El toque se programó a los 13,28 s |
| 18–23 s | Presenta el resultado y levanta los pulgares | La derecha llega primero y la izquierda acompaña |
| 23–30 s | Festeja, vuelve al centro, agradece y se despide | Revisá la transición del cuadro 899 al 0 |

## Cómo se construye

| Archivo | Función |
| --- | --- |
| `corto/coreografia.cjs` | Define los movimientos por segundo y genera el JSON |
| `corto/taller.json` | Contiene las 180 claves que lee el visor y que puede editar otra IA |
| `maestro.cjs` | Valida límites, interpola las pistas y calcula la mezcla de gestos |
| `rig.json` | Fija proporciones, ejes, paleta y escala de las manos |
| `lib/dibujo.cjs` | Coloca el torso y las extremidades, resuelve apoyos y ensambla el SVG |
| `lib/manos.cjs` | Proyecta el pulgar y tres dedos según la apertura y el giro de la palma |
| `corto/escena.cjs` | Dibuja la notebook, el botón, el progreso, el piso y los destellos |
| `corto/render.cjs` | Convierte cada SVG de la escena a píxeles RGB y los envía a FFmpeg |
| `fixie.cjs` | Exporta al personaje en SVG, PNG, MOV y WebM |

### Cambiar un saludo

En `coreografia.cjs`, las letras R y L indican el lado anatómico de Fixie. El orden de los argumentos es segundo, hombro, codo, muñeca, gesto y elevación del hombro. Los ángulos se expresan en grados. Un gesto nulo mantiene la última indicación. Los canales numéricos se interpolan por separado.

```js
L(1.27,48,106,17,'open',13);
for(const [i,m] of [38,5,39,6,36,16].entries()){
  L(1.56+i*.29,47+2*(i%2),106,m,null,10+3*(i%2));
}
```

Para un saludo más sutil, reemplazá la lista por `[30,12,31,13,29,16]`. La cadencia se conserva. Para un saludo más lento, aumentá el intervalo de 0,29 s y acomodá también la próxima clave del brazo. Los tiempos de distintas pistas pueden coincidir. Dos escrituras en el mismo canal y segundo conservan el último valor.

- `cuerpo(s,peso,flexion,torso)` desplaza la pelvis, flexiona las piernas y gira el torso.
- `mira(s,cabeza,giro,asentir,miradaX,miradaY,ojos)` orienta la cabeza y el visor. Hacé que los ojos anticipen la acción.
- `pie(s,lado,x,y,angulo)` cambia la meta de la bota. Un valor de altura positivo la levanta. Si la pierna queda fuera de alcance, acortá el paso o aumentá la flexión.
- `en(s,datos)` añade cualquier canal de la base libre. El tiempo normalizado del JSON equivale a segundos divididos por 30 en este corto.

### Evitar giros extraños

La orientación del brazo en pantalla y la vista de la palma son controles distintos. En la base libre, la dirección local de la mano es la suma de hombro, codo y muñeca. Para una mano levantada buscá una suma cercana a 180°. Para bajarla, volvé cerca de 0°. El motor refleja una sola vez el lado L.

El motor decide la vista de `point` y `fist` por el ángulo en la clave de destino. En ese gesto se mantiene aunque el brazo cruce el umbral de 65°. La función `dedos` prepara cada cambio durante el menor de dos intervalos, 0,55 s o el 85 % del tiempo entre claves de mano. La función `articulada` usa esos pesos para ajustar la apertura, la longitud proyectada y la posición del pulgar. Los agarres de herramientas usan piezas específicas y cambian en la clave.

Para señalar, separá la preparación y la extensión del índice. Probá `half` al levantar el codo y `point` cuando el brazo esté orientado. Repetí el mismo gesto para sostenerlo. Evitá pasar de un extremo de muñeca al otro en pocos cuadros. Si cambiás el instante del toque, ajustá también `toque`, la ventana `click` y la posición del botón en `escena.cjs`. Los efectos están sincronizados por segundos. Al modificar solo el JSON, los objetos conservan su trayectoria original.

## Regenerar y exportar

Usá Node.js 22.12 o superior y FFmpeg con libx264, qtrle y libvpx-vp9. Abrí una terminal dentro de la carpeta que contiene `maestro.cjs` y `package.json`. En Windows podés usar PowerShell. Si FFmpeg no está en el PATH, configurá la variable de entorno `FFMPEG` con la ruta del ejecutable.

```sh
npm install --include=optional
ffmpeg -version
node corto/coreografia.cjs
node tools/build.cjs
node fixie.cjs validar corto/taller.json
node corto/render.cjs corto/taller.json salidas
node fixie.cjs video corto/taller.json salidas
```

El primer render crea `salidas/Fixie_taller.mp4` con la escena. El segundo genera `Fixie_taller.mov` y `Fixie_taller.webm` con alfa. Para superponer a Fixie en una edición, importá el MOV en una pista superior. Algunos reproductores muestran el área transparente en negro. Comprobá el alfa colocando una capa de color debajo.

Si descargaste `mi_toma.json` desde el visor, copialo al lado de `maestro.cjs` y ejecutá estos comandos. Usá otra carpeta de salida para conservar el MP4 anterior.

```sh
node fixie.cjs validar mi_toma.json
node corto/render.cjs mi_toma.json prueba
node fixie.cjs video mi_toma.json prueba
```

## Control de calidad

```sh
node tools/test.cjs
node tools/verificar_giros.cjs
node tools/verificar_manos.cjs
node tools/verificar_pasos.cjs
```

La prueba de giros mide el cambio angular entre cuadros en la imagen, incluida la rotación de los grupos padre. Las referencias de esta entrega son 9,71° como máximo en el corto y 14,71° en la biblioteca y los ejemplos. Los límites de regresión de 11° y 16° corresponden a estas tomas a 30 fps. La prueba de máscaras busca cruces entre las manos y admite la reverencia P40. La orientación visual del pulgar y el contacto con un objeto requieren revisar la imagen. Si rediseñás la toma, revisá también las expectativas de duración y cierre de los tests.

## Para continuar con otra IA

Adjuntá `PARA_OTRA_IA.md`, esta guía, `corto/taller.json` y `clip.schema.json`. Para cambiar objetos o sincronía, adjuntá también los programas de la carpeta `corto`.

> Partí de la toma de Fixie F13 con base libre y versión JSON 2. Conservá el cuerpo entero, 30 fps, los apoyos y el cierre del bucle. Modificá solo el tramo que te indique. Elegí el lado anatómico de cada brazo, anticipá la mirada y suavizá el giro de la palma. Entregá el JSON completo para cargar en el visor. Indicá por separado si hay que mover algún efecto de la escena.
