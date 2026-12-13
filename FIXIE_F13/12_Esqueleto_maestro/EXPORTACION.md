# Exportación y control de calidad

## Requisitos por tarea

| Tarea | Instalar |
| --- | --- |
| Probar JSON y descargar un cuadro en PNG o SVG | Chrome o Edge, con ABRIR_FIXIE.html |
| Generar secuencias SVG o validar tomas | Node.js 22.12 o posterior, recomendado 24 |
| Generar secuencias PNG | Node.js y sharp |
| Generar MOV y WebM con transparencia | Node.js, sharp y FFmpeg con qtrle y libvpx-vp9 |

Para Windows podés obtener [Node.js](https://nodejs.org/) y [FFmpeg](https://ffmpeg.org/download.html) desde sus páginas oficiales. Agregá la carpeta bin de FFmpeg al PATH y abrí otra terminal. También podés definir la variable FFMPEG con la ruta al ejecutable. Para ver y probar los movimientos no hace falta instalar estas herramientas.

## Preparar la carpeta

Descomprimí el proyecto. Abrí una terminal en la carpeta que contiene fixie.cjs. Estos comandos se pueden ejecutar en PowerShell o Bash. La instalación descarga sharp desde npm. Se probó el paquete en Linux con Node 24 y FFmpeg 7.1.5.

```bash
node --version
npm install --include=optional
node -p "require('sharp').versions.sharp"
ffmpeg -version
node tools/test.cjs
node tools/verificar_pasos.cjs
```

Si PowerShell bloquea npm.ps1, usá npm.cmd en ese comando. El exportador lee los JSON en UTF-8. Los nombres de archivo de salida derivan del archivo de entrada, no del título del movimiento.

## Exportar

```bash
node fixie.cjs lista
node fixie.cjs validar ejemplos/doble_ok.json
node fixie.cjs video ejemplos/doble_ok.json
node fixie.cjs video P21 salidas
node fixie.cjs json P04 salidas
node fixie.cjs png ejemplos/paso.json salidas 42
node fixie.cjs svg ejemplos/aviso.json salidas
```

El último número opcional de png o svg es el cuadro individual, empezando desde 0. Omitilo para generar toda la secuencia. La carpeta por defecto es salidas. El modo video escribe los dos formatos y comprueba si hay píxeles visibles en el borde. Los archivos con el mismo nombre se reemplazan. Guardá las pruebas que quieras conservar con nombres distintos. Las rutas con espacios deben ir entre comillas.

Para usar un JSON de otra IA, guardalo como mi_gesto.json en la carpeta, verificá los controles y generá el video.

```bash
node fixie.cjs validar mi_gesto.json
node fixie.cjs video mi_gesto.json salidas
```

Para exportar los 41 movimientos del catálogo en Windows PowerShell usá el siguiente bucle. Reservá al menos 1,5 GB libres.

```powershell
foreach ($numero in 1..41) {
    $pose = "P{0:00}" -f $numero
    node fixie.cjs video $pose salidas
    if ($LASTEXITCODE -ne 0) { throw "Falló $pose" }
}
```

En Bash usá esta variante.

```bash
for codigo in P{01..41}; do node fixie.cjs video "$codigo" salidas || break; done
```

## Usar en un reel

Los clips son mudos, de 1080 × 1350 a 30 fps. MOV utiliza QuickTime Animation con alfa sin pérdida. WebM utiliza VP9 con alfa y ocupa menos espacio. Colocá a Fixie en una pista sobre tu grabación. Conservá las proporciones y elegí un tamaño que deje ver la reparación. Si un reproductor muestra negro, probá ambos formatos sobre un fondo de color en el editor. Algunos decodificadores omiten la transparencia del WebM. El MP4 de muestra sirve para revisión.

Este comando crea un MP4 vertical con un fondo de prueba y el personaje centrado. Usá una sola línea.

```bash
ffmpeg -f lavfi -i color=c=0x29465f:s=1080x1920:r=30 -c:v libvpx-vp9 -i salidas/Fixie_doble_ok.webm -filter_complex "[0:v][1:v]overlay=(W-w)/2:(H-h)/2:shortest=1" -c:v libx264 -pix_fmt yuv420p salidas/prueba.mp4
```

## Problemas frecuentes

| Síntoma | Qué revisar |
| --- | --- |
| La IA entrega texto además del objeto | Pegá solamente desde la primera llave hasta la última y quitá bloques Markdown |
| Canal no permitido | Los brazos, manos y pies requieren base libre. Los códigos P admiten los controles globales |
| Pie fuera de alcance | Aumentá flexion o reducí peso y el desplazamiento del tobillo cerca del cuadro indicado |
| La mano aparece de golpe | Introducí half o fist de transición y seleccioná open o thumb cuando el brazo ya esté levantado |
| No cierra el bucle | Repetí los valores iniciales al final. Restablecé ojos y manos antes de t=1 |
| Toque del borde | Reducí escala en t=0 y revisá el clip en todos los fondos. Un valor de 0.85 da margen |
| El visor muestra la versión anterior del código | Ejecutá node tools/build.cjs y volvé a abrir el HTML |
| La exportación se corta | Comprobá espacio, permisos sobre salidas y que FFmpeg incluya ambos códecs |
