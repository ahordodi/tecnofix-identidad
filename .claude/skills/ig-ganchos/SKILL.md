---
name: ig-ganchos
description: >-
  Ganchos para reels de TECNOFIX en español con voseo: 27 fórmulas, un puntaje que corre en
  esta máquina, y el método para probar variantes como reels de prueba (Trial Reels) de
  Instagram. Usala siempre que haya que escribir o elegir el primer segundo de un reel
  (lo que se dice y lo que se lee en pantalla), armar variantes de un reel para probar,
  o cuando pregunten "qué gancho le ponemos", "hacé otra versión del principio",
  "reel de prueba". Va antes de collage-vox o becario-reels: el guion arranca por acá.
---

# ig-ganchos

Adaptado al español y a TECNOFIX desde `ig-reel` de *instagram-agent-skill* (Jake
Schincariol, licencia MIT, ver `LICENCIA_ORIGEN.txt`). Del original quedan las fórmulas y la
lógica del puntaje; las palabras, los ejemplos y las reglas son de acá.

Un reel se decide en el primer segundo. El gancho de TECNOFIX se escribe dos veces:

- **Hablado:** la primera frase del guion, con etiqueta de ElevenLabs.
- **En pantalla:** la primera placa, de 6 palabras o menos, visible desde el cuadro 0.

## Las herramientas (corren solas, sin red)

```bash
S=.claude/skills/ig-ganchos
python3 -I $S/ganchos.py ganchos.txt                     # ranking, uno por línea
python3 -I $S/ganchos.py --gancho "¿Tu Play 3 se apaga a los 20 minutos?"
python3 -I $S/ganchos.py ganchos.txt --json
```

`ganchos.json` tiene las 27 fórmulas, cada una con plantilla, ejemplo, versión en pantalla,
para qué sirve, la trampa en la que cae y un `match` que la reconoce. La #27, *Pregunta de
síntoma* ("¿Tu consola suena como un avión?"), es la que usó casi todo TECNOFIX hasta ahora.

### Qué mide el puntaje (0 a 100)

| Control | Qué mira |
|---|---|
| LARGO | 5 a 12 palabras, unos 3 segundos a la velocidad de la voz de TECNOFIX (~3 palabras/s) |
| CONCRETO | equipo, pieza, marca, número o precio ("Play 3", "20 minutos", "joystick") |
| EN JUEGO | algo que se pierde o falla: apaga, gasta, no, nadie, ojo, error, solo… |
| ADELANTE | lo importante en las primeras 4 palabras, sin "hola", "bueno", "hoy", "en este video" |
| A QUIÉN | le habla al que mira: vos, tu, tenés, mirá |

Descalifica (−15 cada uno): saludar, presentar el video ("te voy a contar"), pedir que no
scrolleen, hashtag o emoji en el gancho.

FUERTE ≥ 70 sin ningún control bajo 55 · ZAFA ≥ 50 · FLOJO < 50.

**Lo que no hace:** no predice vistas. Sirve para tirar los ganchos malos (saludos, vacíos,
largos). Entre dos ganchos FUERTES decide el público: para eso están los reels de prueba.

## Cómo escribir el gancho

1. Leé el guion o la idea, y `ganchos.json`.
2. Elegí **3 fórmulas distintas** que de verdad le queden al tema (no tres versiones de la
   misma). Para cada una escribí la frase hablada y la placa en pantalla.
3. Corré `ganchos.py` y mostrale el ranking al usuario, con la fórmula de cada uno.
4. El guion se escribe sobre el que elija el usuario. Las reglas de siempre siguen: voseo,
   etiquetas de ElevenLabs, el guion se aprueba antes de producir, CTA "escribinos".

### Reglas

- **Nada inventado.** Ningún precio, plazo, porcentaje, temperatura ni dato de un cliente que
  no esté confirmado. Si la fórmula pide un número que no tenemos, queda `{{dato}}` y se le
  pregunta al usuario. Las fórmulas 5, 6, 19 y 23 casi siempre lo piden.
- **Sin presentación.** El reel arranca en la frase a la que llegarías en el segundo seis.
- **El gancho y la placa en el primer segundo**, no después de una pausa ni de un logo.
- **Lo que promete el gancho se muestra antes de la mitad del video.**
- **Una idea por reel.** Si el guion tiene dos, son dos reels.
- **No repetir siempre la misma fórmula.** Si los últimos reels arrancaron todos con
  "¿Tu…?", probá otra.

### Texto en pantalla

- 6 palabras o menos por placa, en mayúsculas, en la tipografía de la marca.
- **Zona segura** (1080×1920): la interfaz de Instagram tapa arriba (≈ y < 230), abajo
  (≈ y > 1450: texto de la publicación y audio) y la columna derecha (≈ 200 px: botones). El
  gancho y las palabras clave van dentro de esa caja. Las placas de abajo de todo de los
  reels Vox (por ejemplo, y ≈ 1790) pueden quedar tapadas: en los próximos, subirlas.

## Reels de prueba (Trial Reels)

Un reel de prueba se muestra primero solo a gente que no sigue la cuenta. Después de unos días
se ve cómo le fue y, si anduvo, se comparte con los seguidores desde Instagram. El ganador
pasa al perfil principal: **no se sube un video aparte para el principal.**

El método para TECNOFIX:

1. **2 o 3 variantes por reel, no 5.** Cambia solo el gancho (frase hablada + placa del
   cuadro 0 + portada). El resto del reel es igual.
2. **Producir las variantes es barato:**
   - en `collage-vox` se cambia el primer bloque (beat 0);
   - en ElevenLabs se genera solo la frase nueva y se pega delante del resto de la voz;
   - se re-renderiza.
   - Cada variante lleva su propia portada.
3. **Programar en Metricool** como `instagramData.type = "TRIAL_REEL"` y con
   `shareTrialAutomatically` en falso, así el usuario decide cuál comparte. **Confirmar con el
   usuario antes de programar**, como siempre.
   - **Horas:** la hora que se le pasa a Metricool es hora de Argentina. **Nunca la calcules
     con `date` del contenedor:** no tiene la zona de Argentina y da UTC. Usá
     `date -u -d '-3 hours'` o la `creationDate` que devuelve Metricool.
4. **Anotar cada variante** en `.claude/skills/ig-auditoria/registro.csv` (fecha, reel,
   variante, fórmula, gancho, duración). Sin ese registro, la auditoría no sabe qué gancho
   llevaba cada uno.
5. **A los 2 o 3 días**, correr `ig-auditoria`:
   - gana la mejor **tasa de vista a 3 s** (IGRE28) y la menor **tasa de salto** (IGRE30);
   - el desempate lo dan los compartidos y guardados por alcance.
   - El usuario comparte el ganador con los seguidores desde Instagram.
6. **Ojo con el público:** la prueba la ven no seguidores de cualquier lado. Sirve para medir
   qué gancho engancha, no para conseguir clientes de Villa Ángela.

## Entrega

```
GANCHOS (puntuados)
  100  FUERTE  #27 Pregunta de síntoma  "¿Tu Play 3 se apaga sola a los 20 minutos de juego?"
                                         en pantalla: ¿SE APAGA A LOS 20 MIN?
   94  FUERTE  #2  Orden negativa       "No soples el joystick. Así se limpia de verdad."
                                         en pantalla: NO LO SOPLES
   58  ZAFA    #11 Lista con favorito   "3 señales de que tu notebook necesita limpieza"
                                         en pantalla: 3 SEÑALES
```

Después de mostrar el ranking, recomendá uno o dos con el motivo, y esperá la elección del
usuario.
