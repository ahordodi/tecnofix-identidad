# Fixie F13 · Animación por código · v1.1

**20 poses, 12 expresiones y ocho acciones**, con el mismo maestro corregido del F13.

La ampliación [Rig dinámico v1.3](../10_Rig_Dinamico/README.md) agrega diez acciones de cuerpo completo, apoyos de pies por IK y transiciones. El visor principal `ABRIR_FIXIE.html` usa esa ampliación; estos ejemplos y su formato JSON clásico conservan sus controles.
Abrí [ejemplos/01_basico.html](ejemplos/01_basico.html) en tu PC después de descargar el repositorio. Funciona sin conexión. En GitHub se ve el código del HTML; la vista interactiva se usa localmente.

- [Guía completa en PDF](GUIA_ANIMACION_POR_CODIGO.pdf).
- [Guía editable en Markdown](GUIA_ANIMACION_POR_CODIGO.md).
- [12 poses adicionales](../04_Poses/FIXIE_F13_poses_adicionales.png).
- [Editor de tiempos y JSON](ejemplos/02_linea_tiempo.html).
- [Secuencias y transiciones](ejemplos/03_secuencia.html).
- [Dos instancias independientes](ejemplos/04_dos_instancias.html).
- [Biblioteca JavaScript](fixie-engine.js), [datos del personaje](fixie-data.js) y [esquema JSON](clip.schema.json).
- [Acción editable de 4 segundos](ejemplos/C01_presentacion.json) y [escena de 12 segundos](ejemplos/C02_consejo_reel.json).
- [Ejemplo Python](ejemplos/animar_python.py) y [validador Node](ejemplos/validar_clip.cjs).
- [Informe de pruebas del código](VALIDACION_CODIGO.json).

En el visor principal podés probar desde la consola del navegador:

```javascript
const rig = FIXIE.engine;
rig.setPose('P12');
rig.play('A06', {loop: true});
rig.pause();
rig.renderAt('A06', 1.2);
```

Los métodos de pose y controles detienen la reproducción. Para que un gesto cambie durante una acción, escribirlo en su JSON. El motor conserva la geometría de las piezas rígidas y trabaja por giros, desplazamientos y reemplazos de ojos/manos.

Esta biblioteca base es frontal 2D y sus ocho acciones son gestos con pies plantados. JavaScript y Python calculan los mismos estados con los mismos tiempos y curvas. La IK y los pasos en el lugar se implementan en la ampliación JavaScript de la carpeta 10, que conserva la API clásica y la geometría del SVG.
