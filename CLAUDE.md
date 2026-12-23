# TECNOFIX: cómo se trabaja en este repo

Servicio técnico de computadoras y consolas en Villa Ángela, Chaco (Argentina). Instagram @tecno_fixva.
Hablarle al usuario en español de Argentina, con voseo y sin tecnicismos. Estado y pendientes: `TRASPASO_SESION.md`. Rama de trabajo: `ccr-80fc0d87-l8e2ht`. **El repo es público.**

## Reglas de los reels (las vigentes; si otro archivo dice otra cosa, vale esto)
1. **Primero el guion** con etiquetas de ElevenLabs, y **esperar la aprobación** antes de generar la voz o el video.
2. **Gancho en el primer segundo.** Nunca empezar con un saludo.
3. Hasta 1 minuto. 1080x1920, 30 fps, máxima calidad, audio a 48 kHz.
4. **Escuchar la voz con `herramientas/oir_voz.py` antes de armar el video** y otra vez en el video terminado. Pausa clara entre "antes" y "después".
5. Sin espacios vacíos en pantalla. **Fotos reales enteras, sin recortar**, y las del taller en su color real.
6. Fixie F13 solo en momentos clave: sin boca, nariz ni cejas; visor; aleta y pecho naranjas visibles. **Nunca redibujarlo con IA.**
7. Alternar estilos visuales. Al usuario le gusta más el collage (Vox) que el 3D.
8. **No repetir música.** Usadas: Arcade Aroma, Cute Happy Background Music, Holiday Funk, electro_hip_hop_beat_fs719540, Outside the Box fs790954, Melodic Synths fs330830. El usuario puede crear música con Flow Music.
9. Usar las ilustraciones del usuario, animadas por partes, con proporciones reales y la misma perspectiva entre piezas que se tocan.
10. El cierre dice **"escribinos"**. Nada de precios, plazos, garantías ni servicios sin confirmar.
11. Marcar las publicaciones como hechas con IA. Hasta 5 hashtags. La portada tiene que funcionar también en 4:5.
12. Tipografía Space Grotesk. Tinta #142C3A, naranja #F08A25, marfil #F7F4ED.

## Reglas de trabajo
- **Evaluar cada herramienta antes de instalarla** y contarle al usuario qué hace, qué pide y qué licencia tiene.
- Publicar, programar o gastar créditos: solo con su confirmación.
- No pedir claves por chat ni escribirlas en archivos. No abrir ni mostrar `.env`. No usar `git clean` ni borrar archivos sin seguimiento.
- Descargas en una carpeta temporal, nunca directo en el proyecto. Subir solo versiones finales (el repo ya pesa mucho).
- Hora de Argentina: UTC menos 3.

## Por dónde empezar
- Collage: skill `collage-vox` (`preparar.sh carpeta`, después `ESCENA=<módulo> VOZ=voz.wav python3 render.py`). El tablero con fotos es `corchoscene.py`.
- Otros estilos: skill `estilos-reel` (incluye `desarme-pc`, el 3D propio).
- Voz: `python3 herramientas/generar_voz.py guion.txt voz.mp3 --voz Vihan`. Mezcla: `bash herramientas/mezclar_reel.sh video.mp4 musica.mp3 final.mp4 0.36`. Ritmo: `python3 herramientas/revisar_ritmo.py final.mp4`. Audio: skill `earshot`.
- Ganchos, texto y análisis de Instagram: skills `ig-ganchos`, `ig-texto`, `ig-perfil`, `ig-auditoria` (`registro.csv` lleva la cuenta de lo publicado).
- **Fixie tiene 40 poses** (P01 a P40) y está completo en este repo, en `FIXIE_F13/`.
  - Poses quietas, PNG sin fondo: `FIXIE_F13/09_Catalogo_40_poses/01_PNG/`. Índice con imágenes: `VER_CATALOGO.html` en esa carpeta.
  - Poses animadas: `FIXIE_F13/12_Esqueleto_maestro/` (41 movimientos), `node fixie.cjs png P28 carpeta`.
  - `FIXIE_F13/04_Poses/` es la versión anterior, con 20 poses: no usarla en piezas nuevas (la usan reels viejos y el rig 2D).
- Material: `TECNOFIX_R05/11_Objetos`, `12_Texturas_y_modelos`, `13_Sonidos`. Cada reel terminado: `TECNOFIX_R05/09_Publicaciones/REEL_*/`.
- **Material pesado, solo en la PC:** carpeta `Extras/` (no se sube a GitHub). `Fixie_videos/` tiene los movimientos de Fixie en MOV y WebM transparentes; `Reels_captacion_editable/`, los proyectos editables. Se baja con `herramientas/bajar_todo.ps1`; en la nube está en las ramas `fixie-2.2-medios` y `reels-descarga`.
- **En una PC con Windows:** `herramientas/preparar_pc.ps1` revisa qué falta y lo instala con permiso del usuario. Los scripts de Python se corren con `$HOME\.tecnofix-py\Scripts\python.exe` (Python aparte con ruta corta) en lugar de `python3`, y los `.sh` se corren con Git Bash.
