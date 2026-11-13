# Fixie F13 · Personaje de TECNOFIX

**F13 · Robusto es el modelo elegido.** Fixie se expresa con los dos sensores del visor, la cabeza, las manos y el cuerpo. Se mantienen los hombros anchos, las pantorrillas voluminosas y las botas grandes.

![Fixie F13 y sus gestos](04_Poses/FIXIE_F13_poses_ilustradas.png)

## Usarlo en la PC

Descargá el repositorio completo, descomprimilo y abrí **[ABRIR_FIXIE.html](ABRIR_FIXIE.html)** con doble clic. El visor permite cambiar expresiones, poses, reproducir cuatro ciclos y descargar PNG transparentes. Funciona sin conexión y no necesita Python.

GitHub muestra el código del HTML; para usarlo hay que descargarlo junto al proyecto y abrirlo localmente.

## Documentos y archivos

- [Manual completo en PDF](MANUAL_FIXIE_F13.pdf).
- [Manual editable en Markdown](MANUAL_FIXIE_F13.md).
- [Referencia frontal ilustrada](01_Referencia/FIXIE_F13_referencia_frontal.png) y [vistas del personaje](01_Referencia/FIXIE_F13_vistas.png).
- [Maestro vectorial frontal](02_Vector/FIXIE_F13_master.svg): geometría SVG nativa, con grupos nombrados.
- [Doce expresiones](03_Expresiones/FIXIE_F13_expresiones.png) y [ocho poses del rig](04_Poses/FIXIE_F13_poses.png).
- [Pivotes y jerarquía](05_Rig_2D/pivotes_y_capas.json) y [23 piezas SVG/PNG](05_Rig_2D/piezas).
- [Cuatro ciclos de animación](06_Animacion): espera, saludo, explica y celebra; 4 segundos cada uno, a 24 fps y 1080 × 1350.
- [Prompts y continuidad para Higgsfield y otras herramientas](07_Produccion/PROMPTS_Y_GUIA_IA.md).
- [Resultado de las comprobaciones técnicas](07_Produccion/VALIDACION.json).

Los **MP4** tienen fondo marfil. Los **WebM VP9 y las secuencias PNG ZIP** conservan transparencia para componer sobre fotos y videos. Las secuencias contienen 96 cuadros numerados; hay que extraerlas e importarlas a 24 fps.

## Alcance del paquete

El maestro es la adaptación técnica frontal de la referencia F13. Se conservaron las proporciones del cuerpo al preparar el rig; las piezas rígidas mantienen su geometría entre poses. Las manos y los sensores tienen estados intercambiables. La lámina ilustrada conserva el acabado de referencia; el vector usa superficies planas para producción 2D.

El rig usa articulaciones jerárquicas y pivotes. No incluye IK, caminata, archivo de After Effects/Live2D ni una malla 3D. Las vistas ilustradas orientan el desarrollo de otros ángulos; el visor no genera una rotación 3D.

## Regenerar — opcional

Se necesita Python 3.11+, las dependencias de `herramientas/requirements.txt`, Chromium y FFmpeg con H.264/VP9. Si se usa Chromium gestionado por Playwright, instalarlo con `python -m playwright install chromium`. También se puede indicar el navegador con `--chromium`.

Desde la raíz del repositorio:

```bash
python FIXIE_F13/herramientas/fixie_f13.py --build
python FIXIE_F13/herramientas/crear_laminas.py
python FIXIE_F13/herramientas/crear_visor.py
python FIXIE_F13/herramientas/exportar.py --assets --videos
python FIXIE_F13/herramientas/crear_manual.py
python FIXIE_F13/herramientas/validar.py
```

Los generadores reemplazan sus salidas. Guardar los cambios antes de regenerar si se editaron manualmente. Las referencias ilustradas se conservan; no se vuelven a generar por IA al reconstruir el paquete.
