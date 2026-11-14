# Fixie F13 · Manual de personaje y animación

**TECNOFIX · Servicio técnico · Versión 1.1 · 14 de noviembre de 2026**

Fixie es el personaje masculino de TECNOFIX. Su modelo elegido es **F13 · Robusto**. Este manual define su aspecto, su personalidad, cómo expresa emociones y cómo preparar sus animaciones sin cambiarle las proporciones.

La guía específica para programar la actuación está en `08_Animacion_por_codigo/GUIA_ANIMACION_POR_CODIGO.md` y su PDF.

El paquete incluye referencias ilustradas, un maestro vectorial frontal, piezas separadas, controles de ojos y articulaciones, poses y ocho ciclos de animación 2D. El visor funciona sin conexión. Las vistas de perfil y espalda son referencias ilustradas para desarrollar otros ángulos; no constituyen un modelo 3D terminado.

## 01 · Empezar a usarlo

1. Descargá el repositorio completo y descomprimilo. Conservá la estructura de carpetas.
2. Abrí `FIXIE_F13/ABRIR_FIXIE.html` en Chrome, Edge o Firefox. No hace falta instalar Python para usar el visor.
3. Elegí una pose y una expresión. Para ver movimiento, elegí uno de los ocho ciclos y tocá Reproducir.
4. Podés detener un cuadro y descargarlo como PNG transparente o con fondo marfil.
5. Para editar un video directamente, usá los archivos de `06_Animacion`. Para componer sobre una foto, usá un PNG transparente.

Los MP4 llevan fondo marfil y no incluyen audio. Los WebM VP9 y las secuencias PNG llevan transparencia. Las secuencias están comprimidas en ZIP: hay que extraerlas antes de importarlas al editor.

El maestro SVG y las piezas sirven para animación por recortes y transformaciones en 2D. El paquete no incluye un proyecto de After Effects, Live2D, un esqueleto con cinemática inversa ni una malla 3D. Esos formatos requieren una preparación específica en el programa de destino.

## 02 · Quién es Fixie

Fixie es el compañero técnico que explica qué pasa con un equipo y acompaña el trabajo de TECNOFIX. Es tranquilo, atento, práctico y paciente. Se interesa por el problema, piensa antes de actuar y muestra satisfacción cuando logra resolverlo.

Su presencia debe transmitir confianza sin volverse solemne. Puede ser simpático y tener humor, pero no trata al cliente como si no entendiera ni se burla de una falla. El nombre se escribe **Fixie**, con inicial mayúscula; **FIXIE** puede usarse en títulos.

**Comportamientos propios:** escuchar, observar, señalar una información, explicar un paso, pensar, saludar, asentir y celebrar un resultado con moderación. Sus manos se sienten útiles y sus movimientos tienen algo de peso.

**Relación con la marca:** Fixie es el personaje de TECNOFIX, no reemplaza al nombre de la empresa ni al descriptor Servicio técnico. El logo R05 institucional mantiene su composición y sus ojos neutrales. Los cambios expresivos pertenecen al personaje animado.

Puede acompañar mantenimiento de computadoras, notebooks, impresoras y otros equipos, consejos, presentaciones de servicios, ventas y comunicación de eventos. No hace falta ponerle una herramienta en la mano para que se entienda su función.

## 03 · Identidad que se conserva

Estos rasgos identifican al F13 y se mantienen en cada pose:

- Cabeza ancha de esquinas redondeadas, cuatro tornillos, un visor azul y dos sensores marfil.
- Una sola aleta naranja sobre el lado izquierdo del personaje: en una vista frontal queda a la derecha de quien mira.
- Dos conectores laterales y un cuello de dos anillos.
- Hombros amplios con carcasas redondeadas, pecho ancho y panel naranja trapezoidal.
- Placa inferior del pecho con dos tornillos y cintura mecánica corta.
- Antebrazos grandes, muñecas articuladas y manos mecánicas.
- Muslos gruesos, mecanismos circulares en las rodillas, pantorrillas anchas y botas grandes con suela azul.

Cada mano tiene **tres dedos y un pulgar**. Según el ángulo y el cierre, un dedo puede quedar parcialmente oculto. No se agregan dedos para resolver una pose.

Fixie no tiene boca, nariz, cejas, pestañas, barba ni pupilas humanas. Sus emociones se leen mediante los sensores, la inclinación de la cabeza, las manos y el cuerpo. No usa ruedas ni propulsores: las versiones flotantes pertenecían a la exploración y no son el F13 elegido.

![Referencia frontal del F13](01_Referencia/FIXIE_F13_referencia_frontal.png)

## 04 · Proporciones y control de la forma

La referencia ilustrada conserva el aspecto del personaje elegido. El SVG es su adaptación técnica frontal: contornos nativos, piezas cerradas y uniones preparadas para girar. Las dos referencias se entregan juntas; el vector no debe usarse para justificar un nuevo diseño del personaje.

**La proporción del cuerpo se conserva mientras se anima.** Las pantorrillas y las botas tienen un volumen importante; afinarlas cambia la identidad. Los hombros son domos redondeados, no piezas puntiagudas. La cabeza mantiene su alto y su ancho, incluso cuando cambia la emoción.

En el rig frontal, el escenario mide **1280 × 1600 unidades**. El personaje queda centrado aproximadamente en x = 640. Una unidad del SVG equivale a un píxel al exportar a tamaño nativo. La figura ocupa aproximadamente y = 108 a y = 1500.

| Referencia del rig | Coordenada aproximada de escenario |
|---|---|
| Punta superior de la aleta | y = 108 |
| Corona de la carcasa | y = 174 |
| Base de la cabeza | y = 470 |
| Pivotes de hombros | y = 615 |
| Pivote del torso | y = 833 |
| Pivotes de caderas | y = 904 |
| Pivotes de rodillas | y = 1084 |
| Apoyo de las suelas | y ≈ 1500 |

Como referencia general, H es la altura desde la aleta al mentón: aproximadamente 362 unidades. La altura total es cercana a **3,84 H**. Para posiciones y transformaciones exactas, usar el SVG y `05_Rig_2D/pivotes_y_capas.json`.

Para ampliar o reducir al personaje, escalar el conjunto de forma uniforme. No modificar el ancho del pecho, el tamaño de los pies o la longitud de las piernas entre cuadros. Los hombros externos se sostienen sobre el torso; los brazos se articulan debajo de esas carcasas. Los paneles rígidos no se estiran como goma.

![Construcción del maestro](02_Vector/FIXIE_F13_construccion.png)

## 05 · Vistas y continuidad

La hoja de vistas muestra frente, tres cuartos, perfil y espalda. Sirve para comprender el volumen y para preparar ilustración de otros ángulos, nuevas animaciones o un futuro modelo 3D.

**Frente:** dos ojos, ambos conectores laterales, aleta a la derecha de la imagen, pecho naranja y placa inferior. **Tres cuartos:** se conserva el volumen del pecho y de las botas; el ojo lejano puede quedar más cerca del borde del visor por perspectiva. **Perfil:** la cabeza tiene profundidad, se ve principalmente el conector cercano y una porción del visor frontal. No aparece un ojo nuevo en el lateral.

**Espalda:** carcasa posterior sin visor ni ojos, un panel de servicio pequeño con ventilación, talones y piezas traseras de las piernas. La aleta sigue en el lado izquierdo de Fixie, por lo que queda a la izquierda de quien observa la espalda. El trapecio naranja del pecho no se imprime sobre la espalda.

No espejar toda la imagen para cambiar la dirección de un gesto: eso cambia el lado de la aleta. Para señalar hacia el otro lado, preparar el movimiento del otro brazo y orientar la mirada. Un giro real entre frente y espalda necesita dibujo adicional o un modelo con volumen; el rig frontal no genera ese giro automáticamente.

![Vistas del personaje](01_Referencia/FIXIE_F13_vistas.png)

## 06 · Materiales, colores y trazo

| Uso | Color | RGB |
|---|---|---|
| Contornos, visor y estructura | Azul tinta `#142C3A` | 20, 44, 58 |
| Carcasas y sensores | Marfil `#F7F4ED` | 247, 244, 237 |
| Aleta y panel de pecho | Naranja `#F08A25` | 240, 138, 37 |
| Interior de algunos mecanismos | Azul auxiliar `#244453` | 36, 68, 83 |
| Notas y guías, fuera del personaje | Gris `#5B6B73` | 91, 107, 115 |

La ilustración de referencia tiene un acabado suave. El maestro 2D simplifica ese acabado en superficies limpias, sin cambiar el contorno previsto. En un mismo plano o ciclo se usa una sola versión de acabado; no alternar cuadros de la referencia ilustrada con cuadros del rig plano.

El naranja aparece en la aleta y en el pecho. Los ojos siguen siendo marfil. El visor permanece azul. No usar colores nuevos para representar cada emoción: el cambio se produce por forma y movimiento.

Los contornos exteriores del cuerpo tienen aproximadamente 9 unidades en el maestro. La cabeza usa un grosor equivalente cercano a ese valor; los detalles internos son más finos. Al escalar todo el personaje, escalar también el trazo. En tamaños pequeños se pueden omitir detalles secundarios en una versión preparada para ese uso, conservando siempre la silueta.

Los títulos, rótulos y textos de marca usan Space Grotesk. Las fuentes y su licencia están en `../TECNOFIX_R05/00_Guia_y_fuentes`. La anatomía del maestro no depende de una tipografía.

## 07 · Gramática de los ojos

Los ojos son dos sensores luminosos dentro de un visor fijo. En neutral son cápsulas verticales. Pueden acortarse, ensancharse moderadamente, inclinarse o convertirse en arcos para expresar alegría. El contorno del visor y la carcasa no cambian con la emoción.

Cada expresión es un estado de los dos ojos, no una cara nueva. Se conservan el color, la separación y el número de sensores. La mirada se desplaza como un conjunto pequeño dentro del visor; no se agregan pupilas que se muevan dentro de cada sensor.

El sistema trabaja con los ojos en coordenadas locales de la cabeza. En neutral sus centros están en x = 39 y x = 61, y = 44,7. Cada cápsula mide 5 × 12,8 unidades locales. La transformación a escenario tiene escala 5,25.

| Control | Uso previsto |
|---|---|
| Mirada horizontal | Hasta ±1,8 unidades locales |
| Mirada vertical | Hasta ±0,8 unidades locales |
| Inclinación del ojo | Estados definidos en el catálogo; normalmente dentro de ±12° |
| Parpadeo | Compresión vertical de ambos sensores, sin apagar el visor |
| Guiño | Un ojo comprimido durante un instante |

El recorte del visor protege sus límites. Aun así, se debe mirar el cuadro final: una expresión no debe parecer cortada por un borde. No llevar todos los controles a sus extremos a la vez.

Para cambiar de emoción, conviene hacer una transición breve o un parpadeo. Evitar saltar entre muchas expresiones mientras el cuerpo no hace nada. Una emoción necesita tiempo para leerse.

## 08 · Catálogo de expresiones

| Código | Estado | Ojos y acompañamiento del cuerpo |
|---|---|---|
| E01 | Neutral | Cápsulas verticales, cabeza nivelada y manos relajadas. |
| E02 | Atento | Sensores un poco más presentes y mirada dirigida; acompaña una explicación. |
| E03 | Contento | Dos arcos redondeados; hombros sueltos y una mano abierta o ambas. |
| E04 | Sorprendido | Sensores algo más anchos; un retroceso corto y recuperación. |
| E05 | Pensando | Asimetría leve e inclinación de cabeza; mano cerca del mentón. |
| E06 | Concentrado | Sensores más cortos, cuerpo estable, mirada al trabajo. |
| E07 | Preocupado | Inclinación leve hacia el centro; observa una dificultad sin entrar en pánico. |
| E08 | Tranquilo | Cápsulas algo más cortas; manos bajas y movimiento lento. |
| E09 | Orgulloso | Sensores firmes, pecho apenas elevado y un asentimiento. |
| E10 | Cansado | Sensores bajos y cortos; recurso de humor ocasional. |
| E11 | Guiño | Un sensor comprimido; complicidad breve, sin repetirlo en bucle. |
| E12 | Reposo | Dos trazos horizontales; pausa o reposo, no personaje averiado. |

Como punto de partida, sostener una expresión entre 0,6 y 2 segundos. La sorpresa puede ser más corta. El guiño dura aproximadamente 0,15 a 0,3 segundos. Un parpadeo común dura 4 a 6 cuadros a 24 fps. Estos valores se ajustan a la escena, no a cada palabra de una locución.

![Catálogo de expresiones](03_Expresiones/FIXIE_F13_expresiones.png)

## 09 · Lenguaje corporal y manos

La mirada anticipa la acción. Fixie primero mira un contenido, luego orienta apenas la cabeza y finalmente lo señala o lo presenta con la mano. Así se entiende su intención sin necesitar una boca.

Una inclinación corta de cabeza indica atención. La pausa con una mano bajo el mentón indica que está pensando. La palma abierta presenta información o acompaña al cliente. El índice mecánico señala un detalle concreto. El puño cerrado es una mano recogida o un acento de esfuerzo, no un gesto de amenaza.

Hay cuatro dibujos de mano: **relajada, abierta, señalando y cerrada**. La jerarquía permite reemplazar el dibujo en la muñeca. Para un agarre específico alrededor de un objeto, preparar una mano y una superposición apropiadas para ese objeto; no deformar la mano relajada hasta convertirla en otra cosa.

Los hombros se sienten anchos y estables. El torso se inclina poco. Las manos y la cabeza aportan la mayor parte de la actuación. Al detener un gesto, dar unos cuadros de asentamiento para que las piezas parezcan tener peso. No mover todos los mecanismos al mismo tiempo ni hacer temblar los paneles.

La preocupación se combina con una solución o una explicación. La celebración es breve y amable. Cuando una escena tiene un problema técnico, el personaje observa y ayuda; no golpea el equipo ni lo usa como objeto de comedia destructiva.

## 10 · Biblioteca de poses

| Código | Pose | Aplicación |
|---|---|---|
| P01 | Neutral | Presentación, espera y referencia para volver al estado base. |
| P02 | Saludo | Entrada a un video, bienvenida o cierre cercano. |
| P03 | Explica | Consejo, paso de un procedimiento o presentación de un servicio. |
| P04 | Señala | Indicar un texto o una zona en la parte superior derecha de la composición. |
| P05 | Piensa | Diagnóstico, pregunta o pausa antes de mostrar una respuesta. |
| P06 | Celebra | Reparación terminada o resultado positivo. |
| P07 | Preocupado | Presentar un síntoma o una dificultad de forma moderada. |
| P08 | Reposo | Pausa y final de una secuencia tranquila. |
| P09 | Escucha | Recibir una consulta. |
| P10 | Asiente | Acompañar una afirmación. |
| P11 | Presenta a izquierda | Presentar un contenido a la izquierda de la imagen. |
| P12 | Presenta con ambas | Abrir una explicación con ambas manos. |
| P13 | Señala a izquierda | Indicar una zona superior izquierda. |
| P14 | Señala abajo | Acompañar un contenido inferior. |
| P15 | Observa arriba | Dirigir los sensores hacia arriba. |
| P16 | Acompaña | Gesto tranquilo de apoyo. |
| P17 | Listo para trabajar | Actitud firme con las manos recogidas. |
| P18 | Pregunta | Invitar a pensar una respuesta. |
| P19 | Mira a derecha | Atender un contenido a la derecha. |
| P20 | Despedida | Cierre amable. |

Las poses se entregan individualmente en SVG y PNG transparente. Los SVG contienen el personaje completo con su jerarquía, de modo que se pueden ajustar sin recortar de nuevo la figura. La hoja ilustrada permite revisar el aspecto; la hoja del rig muestra la aplicación de los controles frontales.

![Poses ilustradas del personaje](04_Poses/FIXIE_F13_poses_ilustradas.png)

## 11 · Movimiento y ritmo

Fixie se mueve con intención. No flota ni rebota constantemente: las botas pesan y apoyan. En los ocho ciclos entregados los pies permanecen en su lugar y la actuación sucede principalmente en brazos, cabeza, ojos y torso.

Una acción breve tiene tres momentos: preparación, gesto y asentamiento. A 24 fps, una preparación puede ocupar 4 a 8 cuadros, un gesto 8 a 16 y un asentamiento 6 a 10. Son pautas de actuación, no una obligación para todas las acciones.

La entrada y la salida de un giro son suaves. El motor del visor interpola con `3u² − 2u³`, que evita arrancar y detenerse de golpe. Los cambios de dibujo de los ojos y las manos son reemplazos de estado; en producción con más detalle se pueden agregar dibujos intermedios.

El movimiento de espera es pequeño: variación leve de cabeza y torso, sin escalar el pecho para simular respiración humana. Para asentir se inclina la cabeza unos grados, hace una pausa corta y vuelve. Una celebración puede elevar ambos brazos, pero no cambia el tamaño del cuerpo.

Un desplazamiento caminando requiere trabajar contactos, transferencia de peso y recorrido. El paquete entrega ciclos de actuación de pie; **no incluye un ciclo de caminata o carrera**. Para crear uno, plantar cada pie durante su apoyo y animar la raíz respecto de esos contactos. El rig no resuelve esa restricción automáticamente.

## 12 · Ciclos entregados

| Archivo base | Acción | Duración | Cuadros | Formatos |
|---|---|---|---|---|
| A01_espera | Espera con microgestos y parpadeos | 4 s | 96 | MP4, WebM, PNG ZIP |
| A02_saludo | Levanta la mano, saluda y vuelve | 4 s | 96 | MP4, WebM, PNG ZIP |
| A03_explica | Presenta con una mano abierta | 4 s | 96 | MP4, WebM, PNG ZIP |
| A04_celebra | Eleva los brazos y se asienta | 4 s | 96 | MP4, WebM, PNG ZIP |
| A05_piensa | Pausa de diagnóstico | 4 s | 96 | MP4, WebM |
| A06_presenta | Presenta con ambas manos | 4 s | 96 | MP4, WebM |
| A07_asiente | Escucha y asiente | 4 s | 96 | MP4, WebM |
| A08_despedida | Cierra con un saludo | 4 s | 96 | MP4, WebM |

A01 a A04 incluyen las secuencias PNG ZIP originales. Para A05 a A08 se pueden generar con el exportador. Las ocho acciones están renderizadas a **1080 × 1350, 24 fps, sin audio**. Los ocho terminan volviendo a neutral, de modo que se pueden encadenar o repetir. El último instante equivalente al estado inicial es el cuadro inicial del siguiente ciclo; no se agrega un cuadro final duplicado.

**MP4:** H.264, fondo marfil, útil para vista previa y una publicación con esa composición. No conserva transparencia. **WebM:** VP9 con canal alfa, útil en editores y sistemas que admitan ese formato. Algunos reproductores muestran el área transparente en negro. **PNG ZIP:** 96 PNG RGBA numerados de `0000.png` a `0095.png`; al importarlos como secuencia, indicar 24 fps.

La secuencia PNG es la alternativa para conservar transparencia cuando el editor no admite WebM con alfa. En un editor que sólo permita imágenes estáticas, usar una pose PNG o exportar un cuadro desde el visor.

## 13 · Rig 2D, capas y pivotes

`05_Rig_2D/FIXIE_F13_rig.svg` contiene geometría vectorial nativa organizada en grupos nombrados. No es un PNG dentro de un SVG. `pivotes_y_capas.json` describe **15 nodos de transformación**, sus padres, posiciones locales, ángulos de reposo y reflejos anatómicos. También incluye los pivotes de reposo expresados en coordenadas de escenario.

La raíz parte de (97, 75). De ella dependen las dos piernas y el conjunto superior. El torso gira alrededor de su unión con la cintura. De él dependen brazos y cabeza. Cada brazo contiene un antebrazo y una mano; cada pierna contiene una pantorrilla y un pie.

**L / R son lados anatómicos:** el brazo R de Fixie se ve a la izquierda en una vista frontal. Parte de la geometría está reflejada para formar el lado opuesto. Por eso un giro local positivo no siempre se percibe con la misma dirección en la imagen. Para reproducir el rig, respetar el orden `translate → rotate → scale` y el campo `reflection_x` del JSON.

Los valores de los controles son ángulos absolutos del nodo dentro de su sistema local, no incrementos respecto de la pose neutral. La fuente de esos valores es `07_Produccion/controles.json`. El visor y los exportadores usan los mismos estados y tiempos.

Las carcasas de hombro están separadas de la cadena móvil del brazo y se sostienen sobre el torso. Las placas se superponen sobre las uniones. No separar las piezas hasta dejar huecos entre mecanismos. El recorte del visor limita los ojos, sin deformar la cabeza.

![Pivotes del personaje](05_Rig_2D/FIXIE_F13_pivotes.png)

## 14 · Llevarlo a un programa de animación

Para editar el dibujo, abrir el maestro SVG en Inkscape y usar su panel de capas y objetos. Los grupos conservan nombres de producción. Para construir una animación en otro editor, se puede usar el SVG si el programa importa su estructura correctamente, o importar las **23 piezas PNG** de `05_Rig_2D/piezas`.

Las piezas comparten un lienzo transparente de 1280 × 1600. Importarlas sin recortar y alinearlas por sus centros conserva su posición de reposo. Luego ajustar los puntos de anclaje según el JSON, manteniendo el dibujo quieto al mover el anclaje, y establecer los padres de cada pieza.

No apilar el brazo completo sobre el antebrazo completo: las piezas exportadas aíslan cada segmento. Las carcasas de hombro se entregan aparte. Para cambiar una mano, conservar el pivote de muñeca y su transformación. Los SVG de manos en la raíz de `05_Rig_2D` son dibujos locales para intercambiar; no son piezas de lienzo completo.

En After Effects, Moho u otro programa, la importación y el vínculo de padres dependen de sus herramientas. No se entrega una conversión automática a sus formatos nativos. Para una composición inmediata, importar una secuencia PNG o un WebM compatible, sin reconstruir el rig.

Para animación 3D, el modelador necesita desarrollar una malla coherente con las vistas, materiales, huesos, límites de articulación, pesos y controles de sensores. La hoja ilustrada sirve como referencia visual, no como plano dimensional de profundidad. El rig 2D frontal no sustituye ese trabajo.

## 15 · Formatos para publicaciones y videos

Los PNG nativos del personaje y de sus piezas llevan transparencia. Al componer sobre una foto, dar suficiente contraste entre el contorno azul y el fondo. Si la foto es muy oscura o tiene mucho detalle, reservar una zona limpia o usar una placa marfil que forme parte del diseño de la publicación.

En un Reel de **1080 × 1920**, colocar a Fixie con espacio para el título, los subtítulos y los controles de la aplicación. Como punto de partida, dejar unos 160 px arriba, 320 px abajo y 100 px en el lateral derecho para información esencial; verificar la vista previa de la publicación porque la interfaz puede variar.

En una publicación de **1080 × 1350**, usar un gesto que acompañe un solo mensaje principal. P04 puede señalar un título; P03 funciona con una lista corta. No tapar el visor con texto ni colocar una descripción sobre la aleta.

Para actuar como personaje completo conviene darle, como punto de partida, al menos 280 px de altura en una pieza de 1080 px. A tamaños menores, usar un encuadre de cabeza o una versión preparada con menos detalle. Revisar siempre si los ojos se leen en la pantalla de un teléfono.

Para reencuadrar un ciclo, mantener la proporción. La conversión de 4:5 a 9:16 no consiste en estirar al robot. Usar el video dentro de una composición más alta o volver a renderizar en el tamaño deseado desde el código.

## 16 · Locución, sonidos y relato

Fixie puede acompañar una locución externa, textos o una voz propia. Al no tener boca, no necesita sincronización labial. Las pausas, las miradas y los gestos se coordinan con las ideas de la locución, no con cada sílaba.

La voz, si se elige, debe sonar cercana y clara para un público argentino. No se define un actor ni se entrega una voz sintética en este paquete. Los ejemplos de audio son indicaciones de dirección, no archivos de sonido incluidos.

Los sonidos mecánicos pueden ser leves: un servo corto al levantar la mano o un tono suave para marcar una solución. Evitar una sucesión permanente de pitidos que compita con la explicación. En una escena de atención, el mensaje técnico debe seguir siendo lo principal.

Un relato corto puede seguir esta secuencia: Fixie observa un síntoma, piensa, presenta un paso útil y cierra con un gesto tranquilo. Las afirmaciones sobre tiempos, garantías, precios o resultados se completan con datos reales del servicio.

## 17 · Producción con IA y continuidad

Usar como referencia de imagen el frontal de F13 y, si la herramienta admite varias, la hoja de vistas o la pose correspondiente. Dar una sola acción principal por toma. Bloquear la cámara al principio facilita revisar si se conserva el personaje.

La descripción debe pedir la misma cabeza, hombros anchos, antebrazos grandes, pantorrillas anchas y botas grandes. Las expresiones cambian sólo los dos sensores y la actuación corporal. Para una toma de saludo, no pedir además que camine, gire, levante una notebook y cambie de ropa.

Los textos de TECNOFIX, subtítulos y datos de contacto se componen después en el editor. Así se conserva su tipografía y se evitan letras inventadas. La imagen generada se revisa contra el modelo antes de publicarse: las herramientas de video pueden cambiar dedos, tornillos, aletas o proporciones durante el movimiento.

`07_Produccion/PROMPTS_Y_GUIA_IA.md` incluye un prompt base, ejemplos de escenas y una lista breve de revisión. Los prompts son portables y no suponen controles específicos de una versión de Higgsfield. No se entrega una animación generada dentro de una cuenta de ese servicio.

## 18 · Revisar antes de usar y mantener el proyecto

Verificar primero el personaje detenido en neutral: ancho de cabeza, pecho, pantorrillas y botas. Después revisar la acción. Los cambios de encuadre no deben disimular cambios de anatomía. Una extremidad que se mueve conserva el tamaño de sus carcasas y la posición de sus uniones.

Comprobar que siguen existiendo dos sensores, una sola aleta y tres dedos más pulgar por mano, aunque algunos se oculten por perspectiva. Revisar manos, bordes del visor, cruces entre placas, apoyo de pies y margen del encuadre. En un ciclo, comparar el primer instante con el comienzo de la siguiente repetición.

La validación técnica comprueba archivos, transparencia, integridad de las secuencias, transformaciones, vínculos del visor y consistencia de las piezas rígidas. No reemplaza la revisión visual de una escena nueva.

Guardar nuevas versiones con un identificador de acción y versión, por ejemplo `FIXIE_F13_saludo_v02`. Si se cambia la anatomía base, actualizar maestro, piezas, pivotes, poses, expresiones, visor y renders en la misma revisión. No modificar únicamente un PNG final.

El repositorio contiene las fuentes y las salidas. Para actualizar la copia de la PC, usar Fetch/Pull en GitHub Desktop o `git pull`. El historial conserva el desarrollo; las opciones de exploración descartadas no forman parte del modelo de producción.

## 19 · Inventario y regeneración

| Carpeta o archivo | Contenido |
|---|---|
| `ABRIR_FIXIE.html` | Visor autónomo de ojos, poses y ocho ciclos; exporta PNG. |
| `01_Referencia` | Frontal ilustrado, vistas y lámina donde se eligió F13. |
| `02_Vector` | Maestro nativo SVG/PNG y hoja de construcción. |
| `03_Expresiones` | Doce cabezas expresivas en SVG/PNG y lámina conjunta. |
| `04_Poses` | 20 poses del rig en SVG/PNG y poses ilustradas. |
| `05_Rig_2D` | Rig, 23 piezas por segmento, cuatro manos, pivotes y jerarquía. |
| `06_Animacion` | Ocho MP4, ocho WebM con alfa, cuatro secuencias PNG ZIP y cuadros de muestra. |
| `07_Produccion` | Controles, tiempos, prompts y resultado de validación. |
| `08_Animacion_por_codigo` | Guía, motor JavaScript, JSON de acciones, ejemplos HTML y Python. |
| `herramientas` | Código para construir, renderizar, documentar y verificar. |

Para regenerar se necesita Python 3.11 o posterior. El dibujo vectorial no necesita paquetes externos. El PDF usa ReportLab; el render usa Playwright con Chromium; los videos usan FFmpeg con los codificadores H.264 y VP9. Las dependencias Python están en `herramientas/requirements.txt`.

Desde la raíz del repositorio, después de instalar esas herramientas:

```text
python FIXIE_F13/herramientas/fixie_f13.py --build
python FIXIE_F13/herramientas/crear_laminas.py
python FIXIE_F13/herramientas/crear_visor.py
python FIXIE_F13/herramientas/crear_ejemplos_codigo.py
python FIXIE_F13/herramientas/exportar.py --assets --videos
python FIXIE_F13/herramientas/crear_manual.py
python FIXIE_F13/herramientas/validar.py
```

Para renderizar sólo un ciclo: `python FIXIE_F13/herramientas/exportar.py --videos --only A02`. Para un tamaño vertical, agregar `--width 1080 --height 1920`. Esa operación reemplaza las salidas del ciclo seleccionado; guardar una copia antes si se quiere conservar ambos encuadres.

El visor se genera con sus datos integrados, por eso funciona sin un servidor. El exportador técnico usa un servidor temporal limitado a localhost para automatizar el navegador. No publica archivos ni necesita una cuenta externa.
