---
name: ig-texto
description: >-
  Escribe y revisa el texto de una publicación de Instagram de TECNOFIX (el "caption"): lo que
  se ve antes del "… más", el cuerpo, un solo pedido ("escribinos"), las frases de búsqueda y
  hasta 5 hashtags. Corre un control que también marca precios, plazos, garantías o
  porcentajes sin confirmar. Usala siempre que haya que escribir el texto de un reel o un
  post, antes de programar algo en Metricool, o cuando pregunten por hashtags.
---

# ig-texto

Adaptado al español y a TECNOFIX desde `ig-caption` de *instagram-agent-skill* (Jake
Schincariol, licencia MIT, ver `LICENCIA_ORIGEN.txt`).

## La herramienta (corre sola, sin red)

```bash
python3 -I .claude/skills/ig-texto/texto.py texto.txt
python3 -I .claude/skills/ig-texto/texto.py texto.txt --claves "arreglo de joystick,drift"
python3 -I .claude/skills/ig-texto/texto.py texto.txt --json
```

Muestra el texto como lo muestra el feed: los primeros ~125 caracteres en una caja, y el
resto detrás del "… más". Después da cada control como OK, REVISAR o MAL, y un veredicto:
LISTO, REVISAR o ARREGLAR.

| Control | Qué mira |
|---|---|
| PRIMERA LÍNEA | que no arranque con hashtag, mención ni saludo, y que entre antes del corte |
| CONCRETO ARRIBA | un equipo, marca o número antes del "… más" |
| HASHTAGS | **5 como máximo** (tope de Instagram desde diciembre de 2025) y ninguno de relleno (#viral, #parati, #reels…) |
| LUGAR DE HASHTAGS | que ningún hashtag quede antes del corte |
| LINKS | en el texto no se pueden tocar: van en la bio o por mensaje |
| UN SOLO PEDIDO | uno solo; "seguinos y escribinos" son dos |
| ESCRIBINOS | el pedido de TECNOFIX es "escribinos" (regla de marca) |
| UBICACIÓN | que diga Villa Ángela |
| EMOJIS | como puntuación, no como decoración (más de 4 cada 100 caracteres es demasiado) |
| AFIRMACIONES | garantía, "el mejor", "más barato", plazos, gratis, precios, porcentajes, "original": todo eso se confirma con el usuario antes de publicar |
| BÚSQUEDA | que estén las frases con las que querés que te encuentren |

## Primero: ¿qué trabajo hace este texto?

- **Trabajo A: el reel ya tiene el gancho.** El texto no compite con el video. Arriba va el
  gancho en una línea o el pedido. Debajo, el contexto y las palabras que la gente busca.
  Es el caso de casi todos los reels de TECNOFIX.
- **Trabajo B: el texto es el contenido** (foto, carrusel). La primera línea es el gancho y
  sigue las reglas de `ig-ganchos`.

## La forma

```
Línea 1    menos de 125 caracteres. A: el gancho del reel en texto, o el pedido.
           B: el gancho. Sin saludo, sin hashtag, sin arrancar con un emoji.
Cuerpo     2 a 5 párrafos cortos con una línea en blanco entre cada uno. Acá van las
           frases de búsqueda, escritas como las escribiría una persona.
Pedido     uno: "¿Tu {equipo} {síntoma}? Escribinos y lo revisamos 📲"
Lugar      📍 Villa Ángela, Chaco
Hashtags   hasta 5, en la última línea, específicos: #TECNOFIX #VillaÁngela + 3 del tema.
```

## Hashtags

- Instagram permite **5 por publicación** desde diciembre de 2025. Además, hoy funcionan
  como etiqueta de tema y no traen alcance.
- Los de TECNOFIX: `#TECNOFIX #VillaÁngela` y 3 del tema (por ejemplo,
  `#Joystick #PlayStation #ServicioTecnico`).
- `#Chaco` entra solo si no hay un tercero mejor.
- Escribir siempre `#VillaÁngela` (con tilde), no a veces sí y a veces no.

## Frases de búsqueda

El buscador de Instagram lee el texto. La frase con la que alguien te buscaría ("arreglo de
joystick", "limpieza de notebook en Villa Ángela") va dentro de una oración normal, no como
hashtag. Pedile al usuario 2 o 3 frases, o proponelas, y pasalas con `--claves`.

## Pasos

1. Decidí si es trabajo A o B y decilo.
2. Escribí el borrador en voseo y con los datos que dio el usuario. Nada inventado.
3. Corré `texto.py` con las frases de búsqueda. Arreglá todo lo que salga MAL. Cada REVISAR
   se decide en voz alta: lo arreglás o explicás por qué queda.
4. Las AFIRMACIONES siempre se le muestran al usuario para que confirme.
5. Entregá el texto listo para copiar, y abajo:

```
TEXTO LISTO
trabajo:      A - el reel tiene el gancho
visible:      98 de 125 caracteres antes del corte
pedido:       uno, escribinos
hashtags:     5
búsqueda:     "arreglo de joystick" en la línea 3
afirmaciones: ninguna para confirmar
control:      LISTO
```

Nada se publica desde este skill. Para programarlo en Metricool, se le confirma al usuario.
