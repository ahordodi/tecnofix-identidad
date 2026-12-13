# Esqueleto maestro 2.2 · integración y extensiones

## Qué se comparte

Todas las acciones pasan por maestro.cjs, los controles de la toma, lib/dibujo.cjs y rig.json. El motor ofrece una pose frontal libre y adaptadores para las acciones existentes. Los pivotes de los miembros parten de una única calibración. En la vista de marcha se aplican proyecciones propias. Las piernas sentadas y arrodilladas tienen apoyos dibujados para esa perspectiva. Un cambio grande de proporciones requiere revisar esos contactos y los objetos de taller. Los MOV y WebM ya exportados conservan el dibujo con el que se generaron.

| Archivo | Responsabilidad |
| --- | --- |
| rig.json | Calibración común de pivotes y medidas, proporciones y colores |
| maestro.cjs | API pública, límites, validación, claves y reproducción |
| catalogo.json | P01–P41, asociación de acciones y duración en cuadros |
| lib/dibujo.cjs | Piezas SVG, rotación de muñeca, expresiones, capas y composición |
| lib/manos.cjs | Siluetas de mano, dedos, sombras y herramientas |
| lib/acciones.cjs | Adaptador de las acciones parametrizadas anteriores |
| lib/fixie-data.js, lib/fixie-engine.js | Datos originales y cálculo base |
| lib/fixie-dynamics.js, lib/acciones.json | Trayectorias, cinemática inversa y acciones de referencia |
| lib/fixie-stickers.js | Biblioteca histórica de 24 gestos y cálculo de brazo |
| tools/build.cjs y tools/visor.html | Generación del visor sin conexión y el esquema de IA |
| fixie.cjs | Validación y exportación de archivos |

La carpeta lib incluye las dependencias internas necesarias. No hace falta instalar motores de versiones anteriores. Para cambios de dibujo cel trabajá sobre lib/dibujo.cjs. Los gráficos históricos de las bibliotecas de datos no son la fuente del sombreado final.

## Jerarquía y capas

- La transformación final coloca, rota y escala el personaje completo. La pelvis es la raíz local. El torso lleva cuello, cabeza, hombros y brazos.
- La función look aplica las señales compartidas de cabeza y ojos. El frontal dibuja piernas, pelvis, cuello, torso, brazos, cabeza y manos. Los ojos se eligen en la clave. Las manos libres se dibujan con pesos interpolados.
- pieces y arms construyen las piezas frontales una vez por dibujo. arm ensambla los dos lados y gloved aplica la escala de mano. La cinemática inversa de taller usa reach para llevar una mano al accesorio. Algunas poses proyectan el antebrazo para conservar el contacto.
- La función stride compone de atrás hacia adelante el brazo lejano, la pierna lejana, la pelvis, el acople de cintura, la pierna cercana y el torso. walkingLeg usa contact para alternar talón, planta, punta y fase aérea. El sombreado separa los dos lados.
- La función extra selecciona ajustes especializados. simple se ocupa de P08, P09, P11, P18, P26 y P28. stride controla P21–P24. shop controla P32–P35 y P37–P39. Las otras 24 entradas usan una acción D y ajustes de dibujo. D00 indica selección de adaptador, no una pose para el usuario.

## API de JavaScript

- F.preset('P21') crea una descripción válida para reproducir un movimiento. F.catalogo contiene los nombres y cuadros originales.
- F.validar(clip) controla forma, tipos, tiempos y rangos. F.preparar(clip) completa pistas y controla el cierre. Recorrelas con cuadro para verificar alcance. Volvé a preparar después de cada edición.
- toma.cuadro(i, ancho) devuelve texto SVG. El índice empieza en 0 y termina en toma.cuadros−1. toma.svg(t, ancho) sirve para evaluación continua de 0 a 1.
- F.alcanzar(lado, x, y, angulo, rama) calcula tres canales para libre. X local positiva apunta al pecho en ambos lados. Y positiva apunta abajo. El ángulo expresa la orientación local acumulada, en grados. La rama del codo es −1 o 1. El alcance predeterminado se encuentra entre 18 y 352 unidades. Comprobá también los límites de cada articulación con F.preparar. El ejemplo tools/crear_gesto.cjs resuelve una muñeca y la incorpora al JSON.
- Un objetivo de muñeca calculado así se cumple en la clave. Los ángulos intermedios se interpolan. Si la herramienta debe seguir una trayectoria exacta, calculá más claves o trabajá con reach en un adaptador.

## Modificar la anatomía

En rig.json, las distancias de referencia del brazo y antebrazo son 167 y 185. Los vectores del muslo y la tibia frontales son [−24,180] y [−12,235]. La marcha usa 182 y 233 unidades de proyección, ligadas a las longitudes verticales frontales. Los valores de la sección marcha controlan anchura y profundidad de apoyo en tres cuartos. No intercambies los lados para P22. Su fase está desplazada medio ciclo respecto de P21.

Para probar una corrección compartida, cambiá levemente manos.escala o cabeza.escala, reiniciá Node y regenerá el visor. Revisá P01, P02, P21, P24, P32, P37, P39 y libre antes de conservarla. Si ajustás longitudes, revisá las metas de manos y pies. Los accesorios y los apoyos de rodilla en P37 y P39 pueden requerir retoque en seatedLeg o shop.

## Mano y orientación

La mano de referencia es la derecha de Fixie. Tiene tres dedos y un pulgar. Con los dedos hacia arriba, el pulgar aparece en +X si se ve la palma y en −X si se ve el dorso. El brazo izquierdo refleja el conjunto una sola vez. Al bajar el brazo con el dorso visible, el pulgar queda hacia la cadera. En articulada, la rotación de la palma depende del gesto. Al girar de canto se proyectan las posiciones de los dedos con seno y coseno. El ángulo del antebrazo sigue una pista independiente. En la reverencia una mano se superpone a la otra de forma intencional.

En lib/manos.cjs, open muestra la palma y touch muestra el dorso. Las vistas typing y grasp dependen de los accesorios del taller. P32 oculta la punta del índice al tocar la pantalla del lado de Fixie. P37 alterna la flexión de los dedos con la altura de cada muñeca. El visor encuentra el origen local de cada grupo SVG por el atributo data-mano. Al revisar un objeto, controlá el contacto también en la vista de cuerpo completo.

## Agregar una mano o herramienta

1. Dibujá la pieza en coordenadas locales de la muñeca. El origen coincide con el puño. En lib/manos.cjs partí de la función tool o de una mano existente. Conservá el orden palma, accesorio y dedos cuando la herramienta esté agarrada.
2. Agregá la opción a manos en maestro.cjs y su caso en arm dentro de lib/dibujo.cjs. Evitá reflejar la cabeza o el personaje completo.
3. Para un accesorio compartido entre manos, tomá como modelo shop en P32 y P38. Definí la transformación del objeto, calculá las dos muñecas desde esa referencia y dibujá las falanges encima.
4. Añadí una prueba JSON, actualizá la guía para IA, ejecutá node tools/build.cjs y volvé a probar el editor y las exportaciones.

## Crear más movimientos

Para una acción nueva con los canales disponibles, guardá un JSON en ejemplos y ejecutá node tools/build.cjs. Quedará en el selector al abrir de nuevo ABRIR_FIXIE.html. Si necesitás un canal nuevo, definí su tipo y valor inicial en maestro.cjs, aplicalo en lib/dibujo.cjs y documentalo. Los controles globales afectan todas las bases. Los controles de libre solo se aceptan en esa base.

No edites directamente el HTML generado. El constructor vuelve a empaquetar las dependencias locales y los ejemplos. El campo de entrada interpreta JSON. No acepta expresiones de JavaScript. Si una IA entrega un programa en vez de datos, revisá el código antes de ejecutarlo.

## Pruebas de las manos

Ejecutá `node tools/test.cjs` para comprobar que cada cuadro tenga una muñeca R y una L. Si tenés instalado sharp, ejecutá `node tools/verificar_manos.cjs` para comparar las dos máscaras de opacidad en todos los cuadros de la biblioteca y de los ejemplos. La prueba trabaja a escala reducida para detectar intersecciones y admite el cruce de P40. Si agregás otro gesto con las manos juntas, revisalo antes de añadir una excepción. Para evaluar la dirección de los pulgares y el contacto con los objetos, usá el seguimiento de cada mano en el visor a ¼×.
