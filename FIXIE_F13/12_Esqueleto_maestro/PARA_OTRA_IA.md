# Crear una animación para Fixie F13 de TECNOFIX

Este documento contiene las reglas de animación y el contrato del motor 2.2. Con él podés producir una acción nueva sin tener el dibujo ni el resto del proyecto.

## Instrucción para copiar junto con tu pedido

> Generá una animación para Fixie F13 según el formato de esta guía. Acción deseada [describí la situación]. Duración [segundos]. Se repite [sí o no]. Elemento al que mira o señala [ubicación en pantalla]. Entregá únicamente un objeto JSON válido, sin comentarios, Markdown ni código ejecutable. Mantené la silueta y el estilo actuales. Elegí una base de catálogo si ya existe la acción. Para una coreografía nueva de brazos y pies, usá libre. Revisá orden de tiempos, rangos, alcance, cierre y lado de cada mano. Si tenés el proyecto y podés ejecutar comandos, validá el archivo con node fixie.cjs validar y revisá los cuadros clave. Describí solamente las pruebas que hayas hecho si luego te pido un informe.

## Personaje

Robot de frente, marfil, con visor azul, dos ojos, aleta y pecho naranjas, sombreado cel y contornos gruesos. Expresá con los ojos, la cabeza y el cuerpo. Sin boca, cejas, nariz, ruedas, fuego ni propulsores. El motor ya dibuja a Fixie. Mantené las botas en apoyo y evitá tapar el visor con las manos. R significa derecha anatómica de Fixie, a la izquierda del espectador. L aparece a la derecha de la pantalla.

## Contrato exacto

- Objeto con version igual a 2, nombre de 1 a 90 caracteres, base, segundos entre 0.5 y 30, bucle booleano y claves. Solo curva es opcional, con valores suave o lineal.
- base vale "libre" para componer desde la postura de espera o un código "P01" a "P41" para reproducir el ciclo completo de biblioteca, con los cambios globales que agregues. Cada JSON lleva una sola base. El código de una pose no se puede escribir en una clave.
- claves contiene de 2 a 240 objetos. Cada uno lleva t, número de 0 a 1. Empezá en 0, terminá en 1 y usá orden estrictamente creciente. Tiempo real en segundos = t × segundos. Se genera a 30 cuadros por segundo. Usá punto decimal.
- Los canales se interpolan por separado desde el valor inicial. Si omitís un canal en una clave intermedia, el motor lo interpola hasta la siguiente clave que sí lo mencione. Para mantener una posición, repetí los mismos valores al inicio y al final de la pausa. Sin clave posterior se mantiene el último valor. Los ojos y herramientas se seleccionan en la clave. En libre, los dedos empiezan a moverse hasta 0,55 s antes para llegar al gesto en la clave. Para sostener uno, repetilo antes de la transición.
- En un bucle devolvé cada número a su valor inicial en t=1 y cada opción discreta a su estado inicial antes de 1. Una clave final vacía no restablece canales. Para parpadear, tres claves cercanas con 0, 1, 0. Para ojos felices, cambiá ojos a E03. Volvé a "base" antes del cierre si empezaste en "base".
- Para una expresión clara, anticipá 0.1–0.25 s, hacé el gesto, sostenelo y desacelerá. Diferí cabeza y manos dos o tres cuadros. Cada cambio de mano tendrá mejor lectura durante el movimiento, con un estado half o fist intermedio.

## Controles globales

Cada propiedad de la tabla se escribe directamente junto a t. Los ángulos son grados. El origen está en la cintura, X positiva hacia la derecha del espectador, Y positiva hacia abajo. El ancho habitual de la escena es 1420 unidades. Los límites individuales no garantizan que varias transformaciones juntas entren en pantalla.

| Clave | Límites | Valor inicial y uso |
| --- | --- | --- |
| x, y | −590 a 590, −700 a 700 | 0. Trasladan todo el personaje |
| escala | 0.25 a 1.25 | 1. Para dejar aire, 0.85 |
| inclinacion | −30 a 30 | 0. Rota el dibujo entero |
| cabeza | −25 a 25 | 0. Inclinación horaria positiva |
| giro, asentir | −1 a 1 | 0. Giro positivo mira a derecha y asentir positivo baja la cabeza |
| miradaX, miradaY | −2 a 2, −1 a 1 | 0. Desplazamiento pequeño de los ojos |
| parpadeo | 0 a 1 | 0. Un valor de 1 los cierra |
| ojos | base o E01 a E12 | base conserva la expresión del ciclo |

E01 neutral, E02 atento, E03 contento, E04 sorprendido, E05 pensando, E06 concentrado, E07 preocupado, E08 tranquilo, E09 orgulloso, E10 cansado, E11 guiño y E12 reposo. Usá comillas para los códigos.

## Controles exclusivos de la base libre

Reemplazá la S final de la tabla por R o L. Por ejemplo, codoL, pieXR y subirPieL. Ambas extremidades usan el mismo signo en los ángulos de los brazos. Un hombro positivo se abre hacia afuera. La rotación local de la mano se suma a hombro y codo. Con suma próxima a 180 la palma abierta apunta arriba. Con mano relaxed y suma próxima a cero los dedos cuelgan hacia abajo.

| Clave | Límites | Inicial |
| --- | --- | --- |
| peso | −100 a 100 | 0, mueve la pelvis en X con pies fijos |
| flexion | 0 a 170 | 8, baja la pelvis y flexiona rodillas |
| torso | −18 a 18 | 0, gira sobre la cintura |
| hombroS | −75 a 115 | 26 |
| codoS | −155 a 155 | −16 |
| munecaS | −100 a 100 | 0 |
| elevarS | −20 a 35 | 0, sube el hombro |
| manoS | opciones debajo | relaxed |
| pieXS | −135 a 135 | 0, desplaza el tobillo en X |
| subirPieS | 0 a 210 | 0, levanta el tobillo |
| puntaS | −35 a 35 | 0, giro horario de bota |

Usá tres dedos y un pulgar por mano. El motor ya refleja el brazo izquierdo. En un saludo con dedos arriba, open muestra la palma y el pulgar apunta al centro. Para apoyar la mano sobre el pecho elegí touch, con el dorso visible. En reposo usá relaxed. Antes de cambiar a thumb o point, usá half durante el giro. Para teclear o tocar la pantalla, empleá las bases P37 y P32, que sincronizan los dedos con el objeto.

El motor admite relaxed relajada, half semicerrada, fist puño, open palma abierta, offer presenta, touch contacto, think pensar, thumb pulgar arriba, point señala, wrench llave y driver destornillador. Usalas como cadenas. Para señalar a la derecha de pantalla probá hombroL=50, codoL=110, munecaL=−24, manoL="point". Para mostrar aprobación probá hombroR=38, codoR=105, munecaR=35, manoR="thumb".

Si el motor informa pie fuera de alcance, aumentá flexion, reducí peso o acercá el pie al centro. Como prueba conservadora, para cada lado calculá dx = (−36 para R o +36 para L) + pieXS − peso y dy = 415 − subirPieS − flexion. Mantené la distancia √(dx² + dy²) entre 55 y 416 unidades, incluidos los cuadros intermedios. Antes de levantar una pierna trasladá el peso sobre la otra. Con una bota apoyada mantené punta en cero.

## Ejemplo funcional para modificar

```json
{
  "version": 2, "nombre": "Confirmación", "base": "libre", "segundos": 2.4, "bucle": true,
  "claves": [
    {"t":0},
    {"t":0.12,"flexion":24,"manoR":"half","hombroR":39,"codoR":8},
    {"t":0.30,"flexion":9,"manoR":"thumb","hombroR":38,"codoR":105,"munecaR":35,"ojos":"E03","cabeza":-5},
    {"t":0.46,"asentir":0.69},
    {"t":0.61,"asentir":0,"hombroR":38,"codoR":105,"munecaR":35},
    {"t":0.72,"manoR":"half","ojos":"base"},
    {"t":0.87,"manoR":"relaxed","hombroR":31,"codoR":0,"munecaR":0},
    {"t":1,"flexion":8,"cabeza":0,"hombroR":26,"codoR":-16}
  ]
}
```

## Biblioteca que admite controles globales

- P01 · Neutral · 4.4 s
- P02 · Saludo · 2.6 s
- P03 · Explica · 3.2 s
- P04 · Señala · 2.8 s
- P05 · Piensa · 3.6 s
- P06 · Celebra · 2.4 s
- P07 · Preocupado · 3 s
- P08 · Reposo · 3.6 s
- P09 · Escucha · 3 s
- P10 · Asiente · 2 s
- P11 · Presenta a la izquierda · 3.2 s
- P12 · Presenta con ambas manos · 3 s
- P13 · Señala a la izquierda · 2.8 s
- P14 · Señala abajo · 2.6 s
- P15 · Mira hacia arriba · 2.6 s
- P16 · Acompaña · 3.2 s
- P17 · Listo para trabajar · 2.6 s
- P18 · Pregunta · 2.8 s
- P19 · Mira a la derecha · 2.4 s
- P20 · Despedida · 3.4 s
- P21 · Camina con pie izquierdo · 2.4 s
- P22 · Camina con pie derecho · 2.4 s
- P23 · Paso corto · 2.4 s
- P24 · Corre · 2 s
- P25 · Salta · 2.2 s
- P26 · Aterriza · 2.4 s
- P27 · Pulgar arriba · 2.2 s
- P28 · Llave inglesa · 3 s
- P29 · Destornillador · 2.8 s
- P30 · Idea · 2.4 s
- P31 · Sorpresa · 2 s
- P32 · Revisa la tablet · 3.6 s
- P33 · Inspecciona · 3.4 s
- P34 · Cansado · 3.6 s
- P35 · Disculpa · 3 s
- P36 · ¡Arreglado! · 2.4 s
- P37 · En la computadora · 4 s
- P38 · Carga el equipo · 3.6 s
- P39 · Conecta el cable · 3.4 s
- P40 · Reverencia · 2.8 s
- P41 · Pasos en el lugar · 2.4 s

Si una solicitud requiere una herramienta nueva, un giro completo de cámara o una pieza que todavía no existe, explicá la limitación antes de proponer código. Para extender el dibujo pedí los archivos del proyecto y consultá MOTOR.md. No inventes propiedades en el JSON.
