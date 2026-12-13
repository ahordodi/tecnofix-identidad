---
name: ig-auditoria
description: >-
  Auditoría de lo que TECNOFIX ya publicó en Instagram con los datos de Metricool: qué reels
  funcionaron de verdad (múltiplo sobre la mediana de la cuenta, vista a 3 segundos, saltos,
  tiempo promedio, compartidos y guardados por alcance), qué fórmula de gancho tenían y qué
  dejar de hacer. También elige el ganador de los reels de prueba. Usala cuando pregunten
  "qué está funcionando", "por qué este reel no anduvo", "mirá las estadísticas", "cuál de
  las pruebas ganó", o antes de planear los próximos reels.
---

# ig-auditoria

Idea de `ig-audit` de *instagram-agent-skill* (Jake Schincariol, licencia MIT, ver
`LICENCIA_ORIGEN.txt`). El script es nuevo y lee directo los datos de Metricool.

La única fuente honesta de qué le funciona a TECNOFIX son sus propios reels. Todo lo demás,
incluidas las reglas de `ig-ganchos`, es una suposición previa.

## 1. Traer los datos de Metricool

Usá `getAnalyticsDataByMetrics`:

- **brandId:** `8126051`
- **from / to:** con `-03:00`
- **métricas:** **exactamente estas y en este orden**, porque el script las lee por posición:

```
IGRE02 fecha y hora (UTC)    IGRE03 texto        IGRE06 url
IGRE11 alcance               IGRE23 vistas       IGRE21 compartidos
IGRE12 guardados             IGRE07 comentarios  IGRE10 likes
IGRE24 tiempo medio (s)      IGRE26 duración     IGRE27 retención
IGRE28 vista a 3 s (%)       IGRE30 salto antes de 3 s (%)
```

Guardá la respuesta tal cual (`{"rows": [...]}`) en un JSON del scratchpad y corré:

```bash
python3 -I .claude/skills/ig-auditoria/auditoria.py /ruta/metricool_reels.json
python3 -I .claude/skills/ig-auditoria/auditoria.py /ruta/metricool_reels.json --json
```

- **Cuáles deja afuera:** los reels con menos de 30 vistas o de menos de 2 días van a
  "todavía sin datos" (se cambia con `--min-vistas` y `--dias-min`).
- **Hora:** el script pasa la hora de UTC a la de Argentina.
- **Lo que Metricool no da:** seguidores nuevos por reel ni porcentaje de no seguidores. Si
  hace falta, se le pide al usuario una captura de las estadísticas del reel en Instagram.

## 2. El registro de ganchos

`registro.csv` (en esta carpeta) anota cada reel con estos campos:

| Campo | Qué es |
|---|---|
| `fecha` | fecha de Argentina |
| `reel` | nombre del reel |
| `variante` | A, B, C en los reels de prueba |
| `prueba` | si / no |
| `formula` | id de `ig-ganchos` |
| `gancho` | la frase hablada |
| `duracion_s` | duración en segundos |
| `url` | link del reel |

Cómo se usa:

- **Agregar una fila** cada vez que se produce un reel o una variante. La `url` se completa
  cuando ya está publicado.
- **Cómo cruza:** el script une por url, o si no hay, por fecha cuando hay un solo reel ese
  día.
- **Si falta el reel en el registro:** toma la primera línea del texto de la publicación como
  gancho y la clasifica con `ganchos.json`. En ese caso lo avisa, porque no es lo mismo que la
  frase hablada.

## 3. Qué se mira (y qué no)

Las vistas solas son el número menos útil: dependen de cuánta gente ya sigue la cuenta.

| Métrica | Cómo | Qué dice |
|---|---|---|
| **Múltiplo** | vistas / mediana de vistas de la cuenta | si fue un éxito de verdad o un día normal |
| **Vista a 3 s** (IGRE28) | % que miró más de 3 segundos | **la nota del gancho** |
| **Salto** (IGRE30) | % que se fue antes de 3 s | lo mismo, del otro lado |
| **Tiempo medio / duración** | IGRE24 / duración | si el medio del reel sostuvo |
| **Compartidos ‰** | compartidos cada 1000 de alcance | la señal más fuerte: alguien puso su nombre |
| **Guardados ‰** | guardados cada 1000 de alcance | si fue útil |

Se ordena por múltiplo y compartidos, no por vistas.

## 4. Buscar el patrón

Con los mejores y los peores lado a lado, buscá qué los separa, aunque al usuario no le guste:

1. **Vista a 3 s.** Si los de arriba y los de abajo difieren acá, el problema es el gancho y
   nada más.
2. **Fórmula de gancho.** Casi todo TECNOFIX usa la #27 (*Pregunta de síntoma*). Si siempre es
   la misma, no hay con qué comparar: proponé otra fórmula en el próximo reel de prueba.
3. **Tema:** consolas, notebooks, impresoras, consejos o explicaciones.
4. **Formato:** trabajo real con fotos, explicación estilo Vox o Fixie.
5. **Duración:** menos de 30 s, de 30 a 45 s, más de 45 s.
6. **Día y hora:** lo último, y solo si lo demás no muestra nada. Casi nunca es la causa.

Decí la conclusión como afirmación con la evidencia al lado y con cuánta confianza. Con 7
reels no hay patrón firme: es una pista, y hay que decirlo.

**La diferencia que ahorra meses:**

- Un reel con vistas y sin consultas ni seguidores no es un mal reel: es un problema de
  **perfil** (ir a `ig-perfil`).
- Un reel sin vistas es un problema de **gancho** (ir a `ig-ganchos`).

## 5. Reels de prueba: elegir el ganador

- **Cuándo:** a los 2 o 3 días de publicadas las variantes, corré la auditoría.
- **Cómo se decide:** gana la mejor vista a 3 s. Si la diferencia es menor a 5 puntos, es
  empate y desempatan los compartidos y guardados ‰.
- **Qué hacer después:**
  - el usuario comparte el ganador con los seguidores desde Instagram;
  - anotá en el registro cuál ganó, agregando "ganador" al campo `variante`.

## Entrega

```
AUDITORÍA · 7 reels · 15/11 a 11/12 · mediana 608 vistas

ARRIBA
  3.4x  joystick PS5    3s 50%  medio 13.4/43 s  comp 1.8‰  #27
  2.4x  limpieza PS3    3s 42%  medio  9.2/60 s  comp 3.6‰  guard 4.5‰  #27
ABAJO
  0.8x  impresora       3s 26%  salto 74%                    #27

LO QUE DICEN LOS DATOS (n=7, pista, no regla)
1. ...
HACER MÁS: ...
DEJAR DE HACER: ...
PROBAR: ...
```

Después, esas conclusiones van a `ig-ganchos` (qué fórmulas probar) y a la planificación de
los próximos reels.
