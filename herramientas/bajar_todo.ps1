<#
Trae a la PC todo lo que hay en GitHub: actualiza el proyecto y baja el material pesado a la carpeta Extras.
Se puede volver a correr: lo que ya esta completo no se baja otra vez. No borra ni pisa nada tuyo.

    powershell -ExecutionPolicy Bypass -File herramientas\bajar_todo.ps1
#>
$ErrorActionPreference = 'Continue'
$Carpeta = Split-Path $PSScriptRoot -Parent
$Repo = 'https://github.com/ahordodi/tecnofix-identidad'
$Extras = Join-Path $Carpeta 'Extras'
$curl = if ($env:OS -eq 'Windows_NT') { 'curl.exe' } else { 'curl' }
$partes = @(
  @{ Rama = 'fixie-2.2-medios'; Dir = 'Fixie_videos'; Que = 'videos transparentes de Fixie (1 GB)' },
  @{ Rama = 'reels-descarga'; Dir = 'Reels_captacion_editable'; Que = 'reels de captacion con el proyecto editable (90 MB)' }
)
function Extraer($zip, $dest) {
  if ($env:OS -eq 'Windows_NT') { & "$env:SystemRoot\System32\tar.exe" -xf $zip -C $dest } else { & unzip -q $zip -d $dest }
  return ($LASTEXITCODE -eq 0)
}
function Contar($p) { return @(Get-ChildItem -LiteralPath $p -Recurse -File -Force).Count }

$libre = (Get-Item -LiteralPath $Carpeta).PSDrive.Free
if ($libre -and $libre -lt 4GB) { Write-Host 'Hacen falta al menos 4 GB libres en el disco.' -ForegroundColor Yellow; exit 1 }

Write-Host 'Actualizando el proyecto ...' -ForegroundColor Cyan
& git -C $Carpeta pull --ff-only
$mal = 0
if ($LASTEXITCODE -ne 0) { $mal++; Write-Host 'El proyecto no se pudo actualizar. No fuerces nada: mandale una captura a Claude.' -ForegroundColor Yellow }

New-Item -ItemType Directory -Force $Extras | Out-Null
foreach ($p in $partes) {
  $fin = Join-Path $Extras $p.Dir
  if (Test-Path $fin) { Write-Host "Ya estaba: $fin" -ForegroundColor Green; continue }
  Write-Host "Bajando $($p.Que) ..." -ForegroundColor Cyan
  & git -C $Carpeta fetch --quiet --depth 1 --filter=blob:none origin $p.Rama
  $deben = @(& git -C $Carpeta ls-tree -r --name-only FETCH_HEAD).Count
  $zip = Join-Path $Extras "$($p.Rama).zip"; $tmp = Join-Path $Extras "_$($p.Rama)"
  & $curl -fL --retry 3 -o $zip "$Repo/archive/refs/heads/$($p.Rama).zip"
  if ($LASTEXITCODE -ne 0) { $mal++; Write-Host '  No se pudo bajar. Volve a correrlo mas tarde.' -ForegroundColor Yellow; continue }
  if (Test-Path $tmp) { Remove-Item -LiteralPath $tmp -Recurse -Force }
  New-Item -ItemType Directory -Force $tmp | Out-Null
  $ok = Extraer $zip $tmp
  $dentro = @(Get-ChildItem -LiteralPath $tmp -Directory)
  if (-not $ok -or $dentro.Count -ne 1 -or $deben -eq 0 -or (Contar $dentro[0].FullName) -ne $deben) {
    $mal++; Write-Host "  La descarga quedo incompleta. Volve a correrlo." -ForegroundColor Yellow; continue
  }
  Move-Item -LiteralPath $dentro[0].FullName -Destination $fin
  Remove-Item -LiteralPath $tmp -Recurse -Force; Remove-Item -LiteralPath $zip -Force
  Write-Host "  $deben archivos en $fin" -ForegroundColor Green
}

$poses = @(Get-ChildItem (Join-Path $Carpeta 'FIXIE_F13/09_Catalogo_40_poses/01_PNG') -Filter 'P*.png' -ErrorAction SilentlyContinue).Count
Write-Host "Poses de Fixie: $poses de 40"
if ($poses -ne 40) { $mal++ }
if ($mal -eq 0) { Write-Host 'Esta todo bajado.' -ForegroundColor Green } else { Write-Host 'Quedo algo pendiente: mandale una captura a Claude.' -ForegroundColor Yellow }
