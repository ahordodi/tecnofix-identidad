# Estilos, subtítulos y transiciones

## Estilos de serie

`"estilo": "nube"` en el plan. Todas las escenas funcionan con todos los estilos, porque usan los colores por su
función (fondo, acento, tarjeta…) y no por su nombre.

| Estilo | Aspecto | Fondo | Acento | Letra del título | Va bien para |
|---|---|---|---|---|---|
| `nube` (por defecto) | suave: tarjetas blancas con sombra difusa y luces que se mueven | lavanda claro | índigo | Manrope | tecnología, apps, divulgación |
| `noche` | suave, oscuro | azul casi negro | verde lima | Space Grotesk | IA, programación, temas «premium» |
| `menta` | marcado: borde grueso y sombra dura, con grano | menta | rosa | Bricolage Grotesque | estilo de vida, consejos, educación |
| `limon` | marcado, muy llamativo | amarillo | azul eléctrico | Anton (condensada) | listas, retos, humor |
| `pizarra` | marcado, oscuro | verde pizarra | amarillo | Archivo Black | finanzas, estudios, datos |

**Estilos TECNOFIX** (paleta de marca: tinta #142C3A, marfil #F7F4ED, naranja #F08A25), cada uno con un *motivo* de
fondo que se mueve despacio. Alternarlos entre reels para que el perfil no se vea repetido:

| Estilo | Aspecto | Fondo y motivo | Letra del título | Va bien para |
|---|---|---|---|---|
| `tinta` | suave, oscuro | azul tinta, sin motivo (el de los primeros reels) | Space Grotesk | presentación, general |
| `plano` | marcado | azul de plano técnico con cuadrícula y cotas | Chakra Petch | explicativos técnicos, cómo funciona algo |
| `circuito` | suave, oscuro | verde placa con pistas y pulsos naranjas | Chakra Petch | hardware, componentes, SSD, RAM |
| `taller` | marcado, claro | panel perforado de taller | Archivo Black | cómo trabajamos, antes y después |
| `naranja` | marcado, muy llamativo | naranja de marca con franjas diagonales | Barlow Condensed | ofertas, avisos, listas rápidas |
| `marfil` | suave, claro | marfil con semitono naranja en los bordes | Rubik | consejos de cuidado, preguntas frecuentes |

`"motivo"` también se puede cambiar en un estilo propio: `plano`, `circuito`, `perforado`, `rayas`, `puntos` o `ninguno`.

Familias: **suave** entra con fundidos (`"suave"`) y **marcado** con cortes secos (`"corte"`), salvo que el plan
diga otra cosa.

## Estilo propio (colores o fuentes de marca)

Parte de uno de serie y cambia solo lo que haga falta:

```json
"estilo": {
  "base": "nube",
  "colores": { "fondo": "#EBDDC6", "fondo2": "#E2D1B5", "manchas": ["#F4E9D8", "#FFE3C9", "#FFFFFF"],
               "acento": "#FF7A1A", "acentoTexto": "#FFFFFF", "texto": "#0E1B33" },
  "fuentes": { "titulo": { "archivo": "fuentes/archivo-black-latin-400-normal.woff2", "peso": 400 } },
  "escalaTitulo": 1
}
```

Colores que se pueden cambiar (todos `#RRGGBB`):

| Color | Dónde se ve |
|---|---|
| `fondo`, `fondo2` | degradado del fondo |
| `manchas` | 3 luces que se mueven despacio por el fondo (familia suave) |
| `texto`, `suave` | texto principal y secundario sobre el fondo |
| `acento`, `acentoTexto` | palabras clave, botones, detalles, y el texto encima del acento |
| `tarjeta`, `tarjetaTexto` | tarjetas y su texto |
| `linea` | separadores y huecos vacíos |
| `oscuro`, `oscuroTexto` | paneles oscuros (código, ventanas) |
| `borde` | bordes y sombras duras (familia marcado) |
| `exito`, `error` | verde de acierto y rojo de fallo |

Reglas para que se lea bien:
- `acentoTexto` tiene que contrastar con `acento`: blanco sobre colores oscuros o intensos (azul, morado, rojo,
  verde oscuro); texto oscuro sobre amarillos, limas, naranjas y colores claros. El blanco sobre un naranja como
  #FF7A1A contrasta poco (2,6:1); si la marca lo usa así a propósito, respétalo, pero díselo al usuario.
- `texto` tiene que contrastar con `fondo`, y `tarjetaTexto` con `tarjeta`.
- El resumen avisa de cualquier pareja por debajo de 3:1.
- Si el usuario solo da un color de marca, úsalo como `acento` y deja el resto del estilo base que mejor pegue:
  si pide algo oscuro, `noche` (suave, azul noche) va con casi cualquier color; `pizarra` (verde pizarra, con
  bordes) va mejor con amarillos y cremas. Si pide algo claro, `nube` o `menta`.
- Después de cambiar colores, mira la hoja de contacto: es donde se ve si algo no contrasta.

**Fuentes** incluidas (en `public/fuentes`, licencia OFL): Anton 400, Archivo 600/800, Archivo Black 400,
Bricolage Grotesque 800, Caveat 700 (letra a mano), DM Sans 600/800, Inter 600/800, JetBrains Mono 400/700,
Manrope 600/800, Space Grotesk 700. Los archivos se llaman `fuentes/<nombre>-latin-<peso>-normal.woff2`.
Para otra fuente: copia su `.woff2` a `public/fuentes/` y pon su ruta en `fuentes`. Las condensadas (como Anton)
necesitan `"escalaTitulo": 1.1` o más.

`fuentes` admite `titulo` (una), `texto` (lista de pesos, p. ej. 600 y 800), `mano` (una) y `mono` (lista).
`grano` (0–1) es la textura de papel de la familia marcada.

## Subtítulos

`"subtitulos"` en el plan:

- **`"linea"`** (por defecto): una línea centrada en la parte de abajo, palabra a palabra; cada grupo de palabras
  clave va en una caja del color de acento. Es el estilo de la mayoría de reels que funcionan.
- **`"bloque"`**: hasta 3 líneas arriba a la izquierda, con las palabras clave en color de acento. Deja la escena
  más pequeña. Va bien con frases largas o reels de mucho texto.
- **`"no"`**: sin subtítulos (vídeos con música y textos en pantalla).

Las frases con `"sinSubtitulos": true` no los llevan (el gancho, cuando el titular ya dice lo mismo).

## Transiciones

`"transicion"` en el plan (para todas) o `"entrada"` en una frase:

- `"corte"`: cambio seco en el fotograma en que empieza la frase. El más dinámico.
- `"suave"`: fundido corto con desenfoque. Más elegante.
- `"semitono"`: puntos del color de acento que tapan la pantalla y la destapan con la escena nueva. Úsalo 1–3 veces
  por reel para marcar cambios de bloque (del gancho al desarrollo, antes del final). Más, cansa.

## Casos de taller con fotos y animación técnica

Para una reparación documentada, también está el módulo [Reels de captación](../../../../TECNOFIX_R05/09_Publicaciones/REELS_Captacion/README.md). Usa su propio plan de montaje en Node. Conservá los planes Remotion previos.

- **Falla en uso**. Fondo tinta, síntoma reconocible desde el primer fotograma, un dato del cliente, detalle real con lupa, explicación de la causa y comparación de la pieza.
- **Aviso frecuente**. Fondo marfil, pregunta sobre el error habitual, consecuencia visible, esquema sencillo y procedimiento del taller.
- Usá Anton para el titular y Space Grotesk para la lectura. Enfatizá con naranja. El movimiento muestra una causa, revela un detalle o señala la acción siguiente. Mantené visible el dato que querés que te manden.
- Para probar dos aperturas, cambiá únicamente el titular inicial. Usá la misma portada, el mismo cuerpo y el mismo cierre para aislar el cambio. Registrá a los siete días consultas pertinentes por mil cuentas alcanzadas y trabajos confirmados.
