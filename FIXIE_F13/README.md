# Fixie F13 · Personaje de TECNOFIX

**F13 · Robusto es el modelo elegido.** Fixie se expresa con los dos sensores del visor, la cabeza, las manos y el cuerpo. Se mantienen los hombros anchos, las pantorrillas voluminosas y las botas grandes.

## Esqueleto maestro · v2.2

[Inicio y archivos](12_Esqueleto_maestro/README.md) · [Abrir estudio de animación](12_Esqueleto_maestro/ABRIR_FIXIE.html) · [Instrucciones para otra IA](12_Esqueleto_maestro/PARA_OTRA_IA.md)

[Corto de 30 segundos y guía del código](12_Esqueleto_maestro/corto/GUIA.md)

Para crear movimientos nuevos, descargá la carpeta **12_Esqueleto_maestro** y abrí el HTML que contiene. Incluye las 41 animaciones, la base libre y cuatro ejemplos. Para editar una toma, pegá o cargá su JSON. También podés usar el [motor en JavaScript](12_Esqueleto_maestro/MOTOR.md) y [exportar video con transparencia](12_Esqueleto_maestro/EXPORTACION.md).

## Fixie en video · v1.4

[Guía y archivos](11_Fixie_en_video/README.md) · [Catálogo animado](11_Fixie_en_video/CATALOGO_24.mp4) · [Agregar a un video](11_Fixie_en_video/FIXIE_EN_VIDEO.html)

Abrí **ABRIR_FIXIE.html** para explorar 28 poses y 24 ciclos. Para componer sobre una grabación, descargá **FIXIE_EN_VIDEO.html** y abrilo en la PC. Incluye la biblioteca completa de gestos.

## Movimiento dinámico · v1.3

El [rig dinámico](10_Rig_Dinamico/README.md) suma diez acciones con cambios de peso, apoyos calculados, movimientos desfasados de cuerpo, cabeza y muñecas, pasos en el lugar y un salto con amortiguación.

Abrí **`10_Rig_Dinamico/VER_RIG_DINAMICO.html`** para ver la versión histórica. Permite ajustar amplitud y velocidad, comparar con las acciones anteriores y exportar cuadros PNG transparentes o SVG editables.

![Comparación del movimiento anterior y el nuevo](10_Rig_Dinamico/COMPARACION_RIG_F13.gif)

- [Guía del rig dinámico y ejemplos de código](10_Rig_Dinamico/GUIA_RIG_DINAMICO.md).
- [Videos de las acciones nuevas](10_Rig_Dinamico/01_Videos).
- [Motor JavaScript de apoyos y movimiento](10_Rig_Dinamico/fixie-dynamics.js).

## Catálogo ilustrado de 40 poses · v1.2

Recreación de las cuatro láminas de referencia: **40 PNG transparentes individuales**, cuatro láminas y un PDF. Incluye saludos, gestos, caminata, carrera, salto, herramientas y escenas de taller.

- [Catálogo y lista de poses](09_Catalogo_40_poses/README.md).
- [PDF de cuatro páginas](09_Catalogo_40_poses/02_Catalogo/FIXIE_F13_Catalogo_40_poses.pdf).
- [Carpeta con los 40 PNG](09_Catalogo_40_poses/01_PNG).
- Visor local: **`09_Catalogo_40_poses/VER_CATALOGO.html`**. Permite buscar, elegir fondo de vista previa y descargar cada original.

![Catálogo ilustrado · P01 a P10](09_Catalogo_40_poses/02_Catalogo/FIXIE_F13_Catalogo_P01_P10.png)

Estas poses son imágenes completas para composición y animación por reemplazo. El rig frontal de 20 poses, sus SVG y el motor de articulaciones se conservan en sus carpetas. Los códigos P01–P40 de este catálogo pertenecen al espacio `catalogo40_ilustrado`; no sustituyen los códigos del rig anterior.

## Desarrollo del rig frontal

![Fixie F13 y sus gestos](04_Poses/FIXIE_F13_poses_ilustradas.png)

## Usarlo en la PC

Descargá el repositorio completo, descomprimilo y abrí **[ABRIR_FIXIE.html](ABRIR_FIXIE.html)** con doble clic. El visor permite cambiar expresiones y poses, reproducir las acciones clásicas y dinámicas y descargar PNG transparentes o SVG editables. Funciona sin conexión y no necesita Python.

GitHub muestra el código del HTML; para usarlo hay que descargarlo junto al proyecto y abrirlo localmente.

## Animar por código

La ampliación v1.1 suma **12 poses nuevas, 20 en total**, ocho acciones y un motor JavaScript reutilizable. Incluye [guía de código PDF](08_Animacion_por_codigo/GUIA_ANIMACION_POR_CODIGO.pdf), [Markdown](08_Animacion_por_codigo/GUIA_ANIMACION_POR_CODIGO.md), [ejemplos ejecutables](08_Animacion_por_codigo/README.md) y un editor de keyframes JSON.

## Documentos y archivos

- [Manual completo en PDF](MANUAL_FIXIE_F13.pdf).
- [Manual editable en Markdown](MANUAL_FIXIE_F13.md).
- [Referencia frontal ilustrada](01_Referencia/FIXIE_F13_referencia_frontal.png) y [vistas del personaje](01_Referencia/FIXIE_F13_vistas.png).
- [Maestro vectorial frontal](02_Vector/FIXIE_F13_master.svg): geometría SVG nativa, con grupos nombrados.
- [Doce expresiones](03_Expresiones/FIXIE_F13_expresiones.png) y [20 poses del rig](04_Poses/FIXIE_F13_catalogo_20_poses.png).
- [Pivotes y jerarquía](05_Rig_2D/pivotes_y_capas.json) y [23 piezas SVG/PNG](05_Rig_2D/piezas).
- [Ocho ciclos de animación](06_Animacion): espera, saludo, explica, celebra, piensa, presenta, asiente y despedida; 4 segundos cada uno, a 24 fps y 1080 × 1350.
- [Prompts y continuidad para Higgsfield y otras herramientas](07_Produccion/PROMPTS_Y_GUIA_IA.md).
- [Resultado de las comprobaciones técnicas](07_Produccion/VALIDACION.json).

A01 a A04 incluyen secuencias PNG ZIP; para los nuevos ciclos se pueden generar desde el código.

Los **MP4** tienen fondo marfil. Los **WebM VP9 y las secuencias PNG ZIP** conservan transparencia para componer sobre fotos y videos. Las secuencias contienen 96 cuadros numerados; hay que extraerlas e importarlas a 24 fps.

## Alcance del paquete

El maestro es la adaptación técnica frontal de la referencia F13. Se conservaron las proporciones del cuerpo al preparar el rig; las piezas rígidas mantienen su geometría entre poses. Las manos y los sensores tienen estados intercambiables. La lámina ilustrada conserva el acabado de referencia; el vector usa superficies planas para producción 2D.

El rig usa articulaciones jerárquicas y pivotes. La ampliación de la carpeta 10 agrega IK de piernas, pasos frontales en el lugar y un salto corto. Las vistas ilustradas orientan el desarrollo de otros ángulos; el visor no genera una rotación 3D. El paquete no incluye un archivo de After Effects/Live2D ni una malla 3D.

## Regenerar — opcional

Se necesita Python 3.11+, las dependencias de `herramientas/requirements.txt`, Chromium y FFmpeg con H.264/VP9. Si se usa Chromium gestionado por Playwright, instalarlo con `python -m playwright install chromium`. También se puede indicar el navegador con `--chromium`.

Desde la raíz del repositorio:

```bash
python FIXIE_F13/herramientas/fixie_f13.py --build
python FIXIE_F13/herramientas/crear_laminas.py
python FIXIE_F13/herramientas/crear_visor.py
python FIXIE_F13/herramientas/crear_ejemplos_codigo.py
python FIXIE_F13/herramientas/exportar.py --assets --videos
python FIXIE_F13/herramientas/crear_manual.py
python FIXIE_F13/herramientas/validar.py
```

Los generadores reemplazan sus salidas. Guardar los cambios antes de regenerar si se editaron manualmente. Las referencias ilustradas se conservan; no se vuelven a generar por IA al reconstruir el paquete.
