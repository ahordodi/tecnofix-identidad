<#
Prepara una PC con Windows para hacer los reels de TECNOFIX.

  Solo revisar (no cambia nada):
    powershell -ExecutionPolicy Bypass -File preparar_pc.ps1
  Revisar e instalar lo que falta (pregunta antes):
    powershell -ExecutionPolicy Bypass -File preparar_pc.ps1 -Instalar

La clave de ElevenLabs se escribe oculta en esta ventana y queda en las variables de tu usuario de Windows.
Nunca se muestra ni se guarda en el repo.
#>
param(
  [switch]$Instalar,
  # Si el archivo esta dentro del proyecto, usa ese proyecto, este en el disco que este.
  [string]$Carpeta = $(if (Test-Path (Join-Path $PSScriptRoot '../TECNOFIX_R05')) { Split-Path $PSScriptRoot -Parent } elseif ($env:TECNOFIX_REPO) { $env:TECNOFIX_REPO -replace '/', [IO.Path]::DirectorySeparatorChar } else { Join-Path $HOME 'tecnofix-identidad' })
)
$ErrorActionPreference = 'Continue'
$Repo = 'https://github.com/ahordodi/tecnofix-identidad'
$Rama = 'ccr-80fc0d87-l8e2ht'
$Fixie = Join-Path $Carpeta 'FIXIE_F13'
$RutaRepo = $Carpeta -replace '\\', '/'
$RutaRig = (Join-Path $Fixie 'herramientas') -replace '\\', '/'
$Modelo = 'sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'
$Cache = Join-Path (Join-Path $HOME '.cache') 'becario-reels'
# Python aparte con ruta corta: el paquete de ElevenLabs tiene nombres tan largos que no entra en la carpeta comun de Windows.
$Venv = Join-Path $HOME '.tecnofix-py'
$ModeloUrl = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$Modelo.tar.bz2"
$EnWindows = ($env:OS -eq 'Windows_NT')

function Hay($n) { return [bool](Get-Command $n -ErrorAction SilentlyContinue) }
function VarUsuario($n) {
  $v = [Environment]::GetEnvironmentVariable($n, 'User')
  if (-not $v) { $v = [Environment]::GetEnvironmentVariable($n, 'Process') }
  return $v
}
function PonerVar($n, $v) {
  [Environment]::SetEnvironmentVariable($n, $v, 'User')
  [Environment]::SetEnvironmentVariable($n, $v, 'Process')
}
function RefrescarPath {
  if ($EnWindows) {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
  }
}
# Python de verdad: el acceso directo de la Microsoft Store responde sin ser Python.
function BuscarPython {
  $c = @()
  foreach ($n in 'python', 'python3') { $g = Get-Command $n -ErrorAction SilentlyContinue; if ($g) { $c += $g.Source } }
  if ($env:LOCALAPPDATA) { foreach ($v in '313', '312') { $c += (Join-Path $env:LOCALAPPDATA "Programs\Python\Python$v\python.exe") } }
  foreach ($p in $c) {
    if (-not $p -or $p -like '*WindowsApps*' -or -not (Test-Path $p)) { continue }
    $v = & $p -c "import sys;print('%d.%d'%sys.version_info[:2])" 2>$null
    if ($v -and ([version]"$v" -ge [version]'3.12') -and ([version]"$v" -lt [version]'3.14')) { return $p }
  }
  return $null
}
function PythonReels {
  foreach ($p in (Join-Path $Venv 'Scripts\python.exe'), (Join-Path $Venv 'bin/python')) { if (Test-Path $p) { return $p } }
  return $null
}
function VersionNode {
  if (-not (Hay 'node')) { return 0 }
  $v = (& node -v 2>$null) -replace '^v', ''
  if ($v) { return [int]($v.Split('.')[0]) }
  return 0
}
function PaquetesFaltan($py) {
  if (-not $py) { return 'todos' }
  $t = "import importlib.util as u;print(' '.join(p for m,p in [('PIL','Pillow'),('numpy','numpy'),('cv2','opencv'),('scipy','scipy'),('soundfile','soundfile'),('sherpa_onnx','sherpa-onnx'),('elevenlabs','elevenlabs')] if u.find_spec(m) is None))"
  $r = & $py -c $t 2>$null
  if ($LASTEXITCODE -ne 0) { return 'todos' }
  return "$r".Trim()
}

function Revisar {
  $py = BuscarPython
  $faltan = PaquetesFaltan (PythonReels)
  $soxr = $false
  if (Hay 'ffmpeg') { $soxr = [bool]((& ffmpeg -hide_banner -version 2>$null) -match 'enable-libsoxr') }
  $chrome = $false
  foreach ($b in $env:ProgramFiles, ${env:ProgramFiles(x86)}, $env:LOCALAPPDATA) {
    if ($b -and (Test-Path (Join-Path $b 'Google\Chrome\Application\chrome.exe'))) { $chrome = $true }
  }
  $ramaOk = $false
  if ((Hay 'git') -and (Test-Path (Join-Path $Carpeta '.git'))) { $ramaOk = ((& git -C $Carpeta rev-parse --abbrev-ref HEAD 2>$null) -eq $Rama) }
  $sharp = Test-Path (Join-Path $Fixie '12_Esqueleto_maestro/node_modules/sharp')
  $l = @()
  $l += [pscustomobject]@{ Id = 'git';     Ok = (Hay 'git');                Que = 'Git (baja el proyecto)' }
  $l += [pscustomobject]@{ Id = 'node';    Ok = ((VersionNode) -ge 22);     Que = 'Node.js 22 o mas nuevo (videos 3D y Fixie)' }
  $l += [pscustomobject]@{ Id = 'python';  Ok = [bool]$py;                  Que = 'Python 3.12 o 3.13 (collage y voz)' }
  $l += [pscustomobject]@{ Id = 'ffmpeg';  Ok = $soxr;                      Que = 'ffmpeg completo (arma y mezcla los videos)' }
  $l += [pscustomobject]@{ Id = 'chrome';  Ok = $chrome;                    Que = 'Google Chrome' }
  $l += [pscustomobject]@{ Id = 'claude';  Ok = (Hay 'claude');             Que = 'Claude Code' }
  $l += [pscustomobject]@{ Id = 'repo';    Ok = $ramaOk;                    Que = "Proyecto TECNOFIX en $Carpeta" }
  $l += [pscustomobject]@{ Id = 'main';    Ok = (Test-Path (Join-Path $Fixie '09_Catalogo_40_poses/01_PNG/P40_reverencia.png')); Que = 'Fixie con sus 40 poses' }
  $l += [pscustomobject]@{ Id = 'sharp';   Ok = $sharp;                     Que = 'Complemento para animar a Fixie (sharp)' }
  $d = "Paquetes de Python en $Venv"; if ($faltan) { $d += " (faltan: $faltan)" }
  $l += [pscustomobject]@{ Id = 'paquetes'; Ok = (-not $faltan);            Que = $d }
  $l += [pscustomobject]@{ Id = 'modelo';  Ok = (Test-Path (Join-Path (Join-Path $Cache $Modelo) 'encoder.int8.onnx')); Que = 'Reconocedor que revisa la voz (470 MB)' }
  $vars = ((VarUsuario 'TECNOFIX_REPO') -eq $RutaRepo) -and ((VarUsuario 'FIXIE_RIG') -eq $RutaRig) -and (VarUsuario 'PYTHONUTF8')
  $l += [pscustomobject]@{ Id = 'vars';    Ok = [bool]$vars;                Que = "Rutas de Windows apuntando a $Carpeta" }
  $l += [pscustomobject]@{ Id = 'clave';   Ok = [bool](VarUsuario 'ELEVENLABS_API_KEY'); Que = 'Clave de ElevenLabs (genera la voz)' }
  return $l
}
function Mostrar($l) {
  Write-Host ''
  foreach ($x in $l) {
    if ($x.Ok) { Write-Host '  [ OK  ] ' -ForegroundColor Green -NoNewline } else { Write-Host '  [FALTA] ' -ForegroundColor Yellow -NoNewline }
    Write-Host $x.Que
  }
  Write-Host ''
}
function Winget($id) {
  Write-Host "Instalando $id ..." -ForegroundColor Cyan
  & winget install --id $id -e --source winget --accept-source-agreements --accept-package-agreements
  RefrescarPath
}

Write-Host 'TECNOFIX: revision de la PC' -ForegroundColor Cyan
RefrescarPath
$lista = @(Revisar)
Mostrar $lista
$falta = @($lista | Where-Object { -not $_.Ok } | ForEach-Object { $_.Id })
if ($falta.Count -eq 0) { Write-Host 'Esta todo listo.' -ForegroundColor Green; exit 0 }
if (-not $Instalar) { Write-Host 'No se cambio nada. Para instalar lo que falta, volve a correrlo agregando  -Instalar'; exit 0 }
if (-not $EnWindows) { Write-Host 'La instalacion es solo para Windows.'; exit 1 }
$r = Read-Host 'Instalo lo que figura como FALTA? (S/N)'
if ($r -notmatch '^[sS]') { Write-Host 'No se cambio nada.'; exit 0 }

$ids = @{ git = 'Git.Git'; node = 'OpenJS.NodeJS.LTS'; python = 'Python.Python.3.13'; ffmpeg = 'Gyan.FFmpeg'; chrome = 'Google.Chrome'; claude = 'Anthropic.ClaudeCode' }
$prog = @('git', 'node', 'python', 'ffmpeg', 'chrome', 'claude' | Where-Object { $falta -contains $_ })
if ($prog.Count -gt 0) {
  if (Hay 'winget') { foreach ($p in $prog) { Winget $ids[$p] } }
  else { Write-Host 'No esta winget. Instala "Instalador de aplicacion" desde Microsoft Store y volve a correr esto.' -ForegroundColor Yellow }
}

if (Hay 'git') {
  if (-not (Test-Path $Carpeta)) {
    Write-Host 'Bajando el proyecto (unos 1,1 GB) ...' -ForegroundColor Cyan
    & git clone --filter=blob:none -b $Rama $Repo $Carpeta
  } elseif (-not ($lista | Where-Object { $_.Id -eq 'repo' }).Ok) {
    Write-Host "La carpeta $Carpeta ya existe pero no esta en la rama de trabajo. No la toco: revisala con Claude." -ForegroundColor Yellow
  }
  if ((Test-Path (Join-Path $Carpeta '.git')) -and -not (Test-Path (Join-Path $Fixie '09_Catalogo_40_poses'))) {
    Write-Host 'Bajando a Fixie (unos 320 MB) ...' -ForegroundColor Cyan
    & git -C $Carpeta pull --ff-only
  }
}

$py = BuscarPython
if ($py) {
  $dir = Split-Path $py -Parent
  $pu = [Environment]::GetEnvironmentVariable('Path', 'User')
  if (-not (($env:Path -split ';') -contains $dir)) { [Environment]::SetEnvironmentVariable('Path', "$dir;$dir\Scripts;$pu", 'User'); RefrescarPath }
  $req = Join-Path $Carpeta 'herramientas/requisitos_pc.txt'
  if ((PaquetesFaltan (PythonReels)) -and (Test-Path $req)) {
    Write-Host "Instalando los paquetes de Python en $Venv ..." -ForegroundColor Cyan
    if (-not (PythonReels)) { & $py -m venv --system-site-packages $Venv }
    $pv = PythonReels
    if ($pv) { & $pv -m pip install -r $req }
  }
}

$esq = Join-Path $Fixie '12_Esqueleto_maestro'
if ((Hay 'npm.cmd') -and (Test-Path $esq) -and -not (Test-Path (Join-Path $esq 'node_modules/sharp'))) {
  Write-Host 'Instalando el complemento de Fixie ...' -ForegroundColor Cyan
  Push-Location $esq
  & npm.cmd install --include=optional --no-fund --no-audit
  Pop-Location
}

if (-not (Test-Path (Join-Path (Join-Path $Cache $Modelo) 'encoder.int8.onnx'))) {
  Write-Host 'Bajando el reconocedor de voz (470 MB) ...' -ForegroundColor Cyan
  New-Item -ItemType Directory -Force $Cache | Out-Null
  $tar = Join-Path $Cache 'modelo.tar.bz2'
  & curl.exe -fL -o $tar $ModeloUrl
  if ($LASTEXITCODE -eq 0) { & "$env:SystemRoot\System32\tar.exe" -xjf $tar -C $Cache; if ($LASTEXITCODE -eq 0) { Remove-Item $tar } }
}

if (Test-Path $Carpeta) { PonerVar 'TECNOFIX_REPO' $RutaRepo }
if (Test-Path (Join-Path $Fixie 'herramientas')) { PonerVar 'FIXIE_RIG' $RutaRig }
PonerVar 'PYTHONUTF8' '1'

if (-not (VarUsuario 'ELEVENLABS_API_KEY')) {
  Write-Host 'Clave de ElevenLabs: se crea en elevenlabs.io, tu perfil, API Keys. No se ve mientras la pegas.'
  $s = Read-Host 'Pegala aca (o Enter para dejarla para despues)' -AsSecureString
  if ($s.Length -gt 0) {
    $b = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($s)
    try { PonerVar 'ELEVENLABS_API_KEY' ([Runtime.InteropServices.Marshal]::PtrToStringBSTR($b)).Trim() } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b) }
  }
}

Write-Host 'Revision final' -ForegroundColor Cyan
$lista = @(Revisar)
Mostrar $lista
if (@($lista | Where-Object { -not $_.Ok }).Count -eq 0) { Write-Host 'Esta todo listo.' -ForegroundColor Green }
else { Write-Host 'Si algo sigue en FALTA, cerra esta ventana, abri otra y volve a correrlo. Si insiste, pasale una captura a Claude.' }
Write-Host 'Para empezar, en una ventana nueva:'
Write-Host "  cd `"$Carpeta`""
Write-Host '  claude remote-control --chrome'
