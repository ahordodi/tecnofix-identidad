# Cómo animar a Fixie por código

## Elegí cuánto controlar

| Pedido | Base | Qué controla el JSON |
| --- | --- | --- |
| Saludar, celebrar, caminar, correr o usar una herramienta ya dibujada | P01 a P41 | Duración, colocación, giro, mirada y expresión |
| Diseñar una acción frontal propia | libre | Todo lo anterior más torso, pelvis, ambos brazos, manos y pies |
| Sostener un objeto nuevo, sentarse de otra forma o cambiar el paso | Extensión JS | Pivotes, dibujo y orden de capas, según MOTOR.md |

Los códigos P corresponden al catálogo. P41 es el paso extra en el lugar. Los códigos D son acciones internas de la versión anterior y no se usan en el JSON. Una base de catálogo recorre todo su ciclo. Si querés encadenar una explicación y un saludo, generá dos clips o secuenciá sus cuadros en tu aplicación. Revisá la posición de inicio y final de cada uno.

## Escribir una acción

Tomá como referencia la tabla completa de [canales, límites y valores iniciales](PARA_OTRA_IA.md). El archivo [clip.schema.json](clip.schema.json) usa JSON Schema 2020-12 para tipos y rangos. El motor controla también el orden, los extremos, el cierre y el alcance durante el muestreo.

**Ejercicio de actuación.** Abrí ejemplos/doble_ok.json. Primero se flexionan ambas piernas, bajan los ojos y se cierran las manos. A 0,30 del ciclo suben los pulgares. El pequeño descenso a 0,40 absorbe el movimiento. A 0,53 la cabeza se inclina. Al final los dedos se relajan y la pelvis vuelve a su altura inicial. Para afirmar con un solo brazo, eliminá todas las propiedades del otro brazo en todas las claves.

- Para un gesto destinado a un reel de 3 segundos, dividí el tiempo del gesto por 3. El instante 1,2 s corresponde a t=0.4.
- A 30 fps, 0,1 s son tres cuadros. Para un parpadeo breve usá tres claves en t=0.40, 0.43 y 0.46 si el clip dura tres segundos.
- La curva suave calcula r²(3−2r) entre dos claves consecutivas del mismo canal. La lineal mantiene velocidad constante. Los ojos y las herramientas cambian en la clave. Las manos libres interpolan los dedos durante un máximo de 0,55 s antes de alcanzarla. Una opción que dure menos de un cuadro puede no aparecer.
- Para un bucle se exportan N cuadros con t=i/N. Para una toma única se usa t=i/(N−1). El último cuadro de un bucle se conecta con el primero sin repetirlo. Si usás una pose de biblioteca con bucle falso, la reproducción termina al completar la acción de origen.
- Trabajá primero con el cuerpo y los apoyos. Añadí después mirada, dedos y parpadeo. Mantené la aleta en el lado original al cambiar de mano.

## Anatomía y apoyos

El origen de la escena está en la pelvis. El ancho normal es de 1420 unidades y el alto de 1775. La ventana se centra 36 unidades por encima del origen. P06 y P26 tienen más margen para la elevación de brazos y el vuelo. El SVG y el video se entregan en 4:5.

Los brazos usan cinemática directa. En cada lado, partí del hombro, girá el brazo, sumá la flexión del codo y después la rotación de muñeca. La mano y los accesorios siguen el último giro. El motor refleja el miembro según el lado anatómico. Para intercambiar un gesto de brazo, intercambiá sufijos R y L, conservá los ángulos locales y comprobá la orientación del pulgar. El signo de peso, giro, cabeza, miradaX y pieX se refiere a la pantalla.

Las piernas frontales usan cinemática inversa. Se define el objetivo del tobillo y el motor resuelve cadera, rodilla y orientación de bota. En ejemplos/paso.json, peso se vuelve negativo antes de subirPieL. El pie R soporta el cuerpo. La pelvis desciende cuando el otro pie toca el piso y luego recupera altura. Un objetivo válido en los extremos puede salirse del alcance a mitad de la interpolación. Probá todos los cuadros.

## Trasladar la caminata en un editor

Los ciclos P21 a P24 quedan centrados para superponerlos. Para desplazarlos, animá la posición X en el editor con velocidad lineal. Usá el ancho del lienzo completo después de escalarlo, incluyendo el margen transparente. Los factores corresponden a la escala interna 1, sin recortar.

| Ciclo | Segundos originales | Avance por repetición |
| --- | --- | --- |
| P21 y P22 | 2,4 | ancho × 1,1873 |
| P23 | 2,4 | ancho × 0,9169 |
| P24 | 2 | ancho × 2,1127 |

Con un lienzo de 540 px, P21 avanza unos 641 px en 2,4 s. Si usás escala interna 0,8, multiplicá ese recorrido por 0,8. Si cambiás la duración, conservá la distancia total. La vista previa del editor del proyecto reproduce el ciclo en el lugar.

## Ejemplos de integración

Ejecutá desde la carpeta del proyecto. Node.js permite generar un clip a partir de un objetivo de muñeca sin calcular a mano cada ángulo.

```bash
node tools/crear_gesto.cjs > gesto.json
node fixie.cjs validar gesto.json
node fixie.cjs svg gesto.json salidas 30
```

Para PowerShell antiguo, que puede redirigir texto a UTF-16, usá en cambio `node tools/crear_gesto.cjs | Set-Content -Encoding utf8 gesto.json`.

```js
const F = require('./maestro.cjs');
const clip = F.preset('P04');
clip.segundos = 3;
clip.claves = [{t:0},{t:0.4,cabeza:-6},{t:1,cabeza:0}];
const toma = F.preparar(clip);
const svg = toma.cuadro(30, 1080);
require('node:fs').writeFileSync('cuadro.svg', svg);
```

Para observar la transición entre claves, usá toma.estado(0.4). Devuelve los controles interpolados de entrada. Los movimientos internos de biblioteca se suman al dibujar. Para elegir el tamaño, indicá un ancho múltiplo de 4 entre 64 y 4320. El dibujo se escala proporcionalmente.

## Revisión de una toma

1. Silueta completa, manos legibles a tamaño de teléfono y aleta en su lugar.
2. Expresión coherente. Evitá el cambio de ojos en mitad de un parpadeo salvo que oculte la transición.
3. Compará el primer y el último cuadro y mirá tres repeticiones. No debería haber frenadas extrañas, vibración o saltos.
4. Revisá dedos, muñecas, cruce de piernas y unión de la cintura cuadro por cuadro. La pierna cercana tapa la pelvis y la lejana pasa detrás en la marcha.
5. Mirá el resultado sobre marfil, azul y damero. Usá una exportación transparente sobre una foto antes de publicar.
