# Tecnofix · Fixie F13 · Esqueleto maestro 2.2

**Para animar hoy**, abrí [ABRIR_FIXIE.html](ABRIR_FIXIE.html) en Chrome o Edge. Funciona localmente y contiene el motor, 41 movimientos, cuatro ejemplos editables y la plantilla Libre. Si lo descargaste de GitHub, abrí el archivo descargado en el navegador.

**[Guía del corto de 30 segundos](corto/GUIA.md)** · El visor inicia con la toma «Alerta en el taller». Desactivá **Taller** para aislar al personaje.

**Para revisar las manos**, elegí una mano de Fixie en **Vista**. La cámara sigue su muñeca incluso al cruzar el pecho. Probá P02 para el saludo, P07 para el contacto en el pecho, P27 para el pulgar, P32 para la tablet y P37 para el tecleo. SVG y PNG siempre exportan el cuadro completo. La versión 2.2 acepta los mismos archivos JSON de versión 2.

## Primera animación con otra IA

1. Adjuntá [PARA_OTRA_IA.md](PARA_OTRA_IA.md) a la otra IA. Si acepta varios archivos, agregá [clip.schema.json](clip.schema.json) y la carpeta [ejemplos](ejemplos/).
2. Pedile una acción concreta. Por ejemplo, «Fixie busca una falla a ambos lados, mira arriba y guiña un ojo al descubrirla. Cuatro segundos en bucle. Devolvé solo el JSON para Fixie 2».
3. Pegá la respuesta en **Movimiento** y elegí **Probar animación**. Si recibiste un archivo, usá **Abrir JSON**. Un error mantiene la última animación válida. Podés pasarle a la IA el mensaje junto con el JSON.
4. Revisá a velocidad normal y a ¼×. Usá −1 y +1 para estudiar manos y apoyos. Cambiá el fondo. **Guardar JSON** conserva el texto válido, mientras que **SVG** y **PNG** descargan el cuadro de la vista activa. Guardá antes de cambiar de clip o pulsar Restaurar.
5. Para obtener video transparente seguí [EXPORTACION.md](EXPORTACION.md). El visor sirve para probar, pausar y extraer cuadros. Los videos se generan con el exportador.

## Qué usar según la tarea

| Quiero | Archivo |
| --- | --- |
| Crear un movimiento con instrucciones de texto | [Guía para otra IA](PARA_OTRA_IA.md) |
| Ajustar trayectorias, manos, apoyos o ritmos | [Guía de animación por código](ANIMACION.md) |
| Cambiar la anatomía, sumar una herramienta o programar una acción | [Arquitectura y extensión](MOTOR.md) |
| Exportar MOV, WebM, PNG o SVG y comprobar errores | [Exportación y control](EXPORTACION.md) |
| Ver valores admitidos o nombres de poses | [Esquema](clip.schema.json) y [catálogo](catalogo.json) |
| Generar claves con JavaScript | [Ejemplo ejecutable](tools/crear_gesto.cjs) |

Los JSON contienen valores de movimiento. El código dibuja el personaje a partir de sus piezas originales. Las modificaciones se aplican cuando volvés a generar los cuadros. El proyecto es autónomo, de modo que podés copiar esta carpeta entera a otra PC sin instalar las versiones anteriores de Fixie.

Los archivos de video se entregan aparte para que puedas compartir el código sin cargar cientos de megabytes. Conservá la carpeta completa junto con los JSON que apruebes.
