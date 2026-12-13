---
name: ig-perfil
description: >-
  Puntúa el perfil de Instagram de TECNOFIX (@tecno_fixva) sobre 100 con una rúbrica de 12
  puntos pensada para un taller local, y reescribe lo que pierde puntos: campo de nombre,
  bio, dirección y horario, botones de contacto, fijados, destacadas y grilla. Usala cuando
  pidan "revisá el perfil", "mejorá la bio", "por qué no nos siguen", o cuando la auditoría
  muestre reels con alcance y pocos seguidores nuevos.
---

# ig-perfil

Adaptado a un taller local desde `ig-profile` de *instagram-agent-skill* (Jake Schincariol,
licencia MIT, ver `LICENCIA_ORIGEN.txt`).

El perfil no es una vidriera para pasear. Es la pantalla donde alguien que vio **un** reel
decide en tres segundos tres cosas:

- ¿Hay más de esto?
- ¿Es para mí?
- ¿Me queda cerca?

Para TECNOFIX, la tercera pesa tanto como las otras dos.

## Qué se necesita

- **Datos:** no hay que entrar a Instagram en nombre del usuario ni pedirle la contraseña.
  Se le pide una captura de la parte de arriba del perfil y de las dos primeras filas de la
  grilla. Si no, que pegue estos datos:
  - el campo de nombre y el @;
  - la bio y adónde lleva el link;
  - los botones que aparecen;
  - los nombres de las historias destacadas;
  - qué está fijado.
- **Contexto (no reemplaza la captura):** también se puede leer
  `TECNOFIX_R05/09_Publicaciones/` y lo que Metricool tiene programado.

## Puntuar

Leé `rubrica.json`: 12 puntos que suman 100, cada uno con cómo se ve completo y cómo suele
fallar.

- Puntuá cada punto, mostrá la tabla y el total.
- **Sé honesto:** la mayoría de los perfiles quedan entre 30 y 50 en la primera pasada.
- **Lo que no se ve en la captura** (horario, si contestan WhatsApp) se marca "sin dato" y se
  pregunta. No se inventa.

```
PERFIL  41/100

  campo de nombre       4/12  "TECNOFIX" solo, sin lo que hacen
  bio, primera línea    6/12  dice "servicio técnico" pero no qué arreglan
  dirección y horario   3/10  dice Villa Ángela, sin horario
  fijados               0/10  nada fijado
  ...
```

## Reescribir, en este orden

Arreglá de lo que más puntos pierde a lo que menos. Una cosa por vez: el usuario tiene que
ir a cambiar cada campo a mano.

1. **Campo de nombre (30 caracteres).** Lo que busca la gente:
   - `TECNOFIX | Service PC y consolas`
   - `TECNOFIX · Reparación PC Villa Ángela`
   - Contá los caracteres y dá 3 opciones.
2. **Bio, primera línea.** Qué arreglan y dónde.
3. **Bio, el resto.** Cómo empezar ("Escribinos por WhatsApp…") y una sola prueba (un
   trabajo, Fixie). Sin precios, plazos ni garantías que no estén confirmados.
4. **Dirección, zona y horario.** Cuál es la dirección real y si quieren mostrarla lo decide
   el usuario. No la completes por tu cuenta.
5. **Los tres fijados.** Tres trabajos distintos:
   - el mejor caso real (por ejemplo, la PS3 que se apagaba);
   - el que mejor explica qué hacen (la presentación con Fixie);
   - el más útil (un consejo, o el del drift).
   Elegilos con los números de `ig-auditoria`, no a ojo.
6. **Destacadas.** De 4 a 6: Trabajos, Antes y después, Cómo trabajamos, Ubicación,
   Opiniones. Si hacen falta portadas nuevas, se hacen con la paleta (Tinta, Naranja, Marfil),
   Space Grotesk y Fixie.
7. **Grilla.** Las portadas de los reels se eligen, no se dejan en el primer cuadro: 2 a 4
   palabras y el equipo a la vista. Revisá que entren en el recorte 4:5 de la grilla.

## Entrega

- La tabla de puntaje.
- Los textos nuevos, listos para copiar y en orden de prioridad, con la cuenta de caracteres:
  - campo de nombre: 30 como máximo;
  - bio: 150 como máximo.
- Volvé a puntuar con los cambios y mostrá la diferencia honesta. Si queda en 82 y no en 98,
  es 82. Decí qué falta para el resto: casi siempre una grilla, el hábito de las historias y
  un fijado que todavía no existe. Nada de eso se resuelve reescribiendo.

Este skill no cambia nada en Instagram: cada campo lo edita el usuario.
