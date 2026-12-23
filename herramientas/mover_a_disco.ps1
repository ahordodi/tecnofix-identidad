<#
Copia el proyecto de TECNOFIX y a Fixie a otro disco, los vuelve a enlazar y actualiza las rutas de Windows.
No borra las carpetas originales.

    powershell -ExecutionPolicy Bypass -File mover_a_disco.ps1 -Destino H:\

Antes de correrlo, cerra Remote Control (Ctrl+C) para que nada cambie durante la copia.
#>
param(
  [Parameter(Mandatory = $true)][string]$Destino,
  [string]$Origen = $(if ($env:TECNOFIX_REPO) { $env:TECNOFIX_REPO } else { Join-Path $HOME 'tecnofix-identidad' })
)
$ErrorActionPreference = 'Continue'
function Frenar($m) { Write-Host $m -ForegroundColor Yellow; Write-Host 'Las carpetas originales siguen igual y las rutas no cambiaron.'; exit 1 }
function Medir($p) { $m = Get-ChildItem -LiteralPath $p -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum; return [pscustomobject]@{ Archivos = $m.Count; Bytes = [long]$m.Sum } }
function Copiar($a, $b) {
  if (Get-Command robocopy -ErrorAction SilentlyContinue) {
    & robocopy $a $b /E /COPY:DAT /DCOPY:DAT /XJ /R:2 /W:2 /MT:8 /NFL /NDL /NJH /NJS /NP | Out-Null
    return ($LASTEXITCODE -lt 8)
  }
  Copy-Item -LiteralPath $a -Destination $b -Recurse -Force; return $?
}
function Estado($p) {
  $r = & git -C $p status --porcelain 2>$null
  if ($LASTEXITCODE -ne 0) {
    # Un disco externo no guarda de quien es cada carpeta y Git lo rechaza: se autoriza solo esta.
    & git config --global --add safe.directory ($p -replace '\\', '/')
    $r = & git -C $p status --porcelain 2>$null
    if ($LASTEXITCODE -ne 0) { return 'ERROR' }
  }
  return (@($r) -join "`n")
}

$Origen = (Resolve-Path -LiteralPath $Origen -ErrorAction SilentlyContinue).Path
if (-not $Origen -or -not (Test-Path (Join-Path $Origen '.git'))) { Frenar 'No encuentro el proyecto en la carpeta de origen.' }
$OMain = Join-Path (Split-Path $Origen -Parent) 'tecnofix-main'
if (-not (Test-Path $Destino)) { Frenar "No encuentro $Destino. Fijate que el disco este conectado." }
$Destino = (Resolve-Path -LiteralPath $Destino).Path
$Nuevo = Join-Path $Destino 'tecnofix-identidad'
$NMain = Join-Path $Destino 'tecnofix-main'
if ($Nuevo -eq $Origen) { Write-Host 'El proyecto ya esta en ese lugar.'; exit 0 }
foreach ($p in $Nuevo, $NMain) { if (Test-Path $p) { Frenar "Ya existe $p. No la toco: revisala antes." } }

$pares = @(, @($Origen, $Nuevo)); if (Test-Path $OMain) { $pares += , @($OMain, $NMain) }
Write-Host 'Midiendo ...'
$med = @{}; $total = 0; foreach ($p in $pares) { $med[$p[0]] = Medir $p[0]; $total += $med[$p[0]].Bytes }
$libre = (Get-Item -LiteralPath $Destino).PSDrive.Free
Write-Host ("A copiar: {0:N1} GB. Libre en {1}: {2:N1} GB" -f ($total / 1GB), $Destino, ($libre / 1GB))
if ($libre -and $libre -lt ($total * 1.1 + 5GB)) { Frenar 'No alcanza el lugar (hace falta ademas un margen de 5 GB para los videos).' }

$antes = Estado $Origen
foreach ($p in $pares) {
  Write-Host "Copiando a $($p[1]) ..." -ForegroundColor Cyan
  if (-not (Copiar $p[0] $p[1])) { Frenar "Fallo la copia. Podes borrar $($p[1]) y volver a intentar." }
  $n = Medir $p[1]; $o = $med[$p[0]]
  if ($n.Archivos -ne $o.Archivos -or $n.Bytes -ne $o.Bytes) { Frenar "La copia no coincide: $($o.Archivos) archivos contra $($n.Archivos). Cerra Remote Control, borra $($p[1]) y volve a intentar." }
  Write-Host "  $($n.Archivos) archivos, coincide." -ForegroundColor Green
}

$despues = Estado $Nuevo
if ($despues -eq 'ERROR' -or $despues -ne $antes) { Frenar 'Git no ve igual la copia. No cambio las rutas: pasale una captura a Claude.' }
if (Test-Path $NMain) {
  # Enlace escrito a mano: "git worktree repair" elige la carpeta vieja mientras siga existiendo.
  $nombre = ([IO.File]::ReadAllText((Join-Path $NMain '.git')).Trim() -split '[\\/]')[-1]
  $ficha = Join-Path $Nuevo ".git/worktrees/$nombre"
  if (-not (Test-Path (Join-Path $ficha 'gitdir'))) { Frenar 'No encuentro el enlace de Fixie: pasale una captura a Claude.' }
  [IO.File]::WriteAllText((Join-Path $NMain '.git'), 'gitdir: ' + ($ficha -replace '\\', '/') + "`n")
  [IO.File]::WriteAllText((Join-Path $ficha 'gitdir'), ((Join-Path $NMain '.git') -replace '\\', '/') + "`n")
  if ((Estado $NMain) -eq 'ERROR') { Frenar 'No pude volver a enlazar a Fixie: pasale una captura a Claude.' }
  $donde = ("$(& git -C $NMain rev-parse --path-format=absolute --git-common-dir 2>$null)" -replace '\\', '/')
  if ($donde -ne ((Join-Path $Nuevo '.git') -replace '\\', '/')) { Frenar 'Fixie quedo enlazado a la carpeta vieja: pasale una captura a Claude.' }
}

[Environment]::SetEnvironmentVariable('TECNOFIX_REPO', ($Nuevo -replace '\\', '/'), 'User')
if (Test-Path (Join-Path $Nuevo 'FIXIE_F13/herramientas')) { [Environment]::SetEnvironmentVariable('FIXIE_RIG', ((Join-Path $Nuevo 'FIXIE_F13/herramientas') -replace '\\', '/'), 'User') }

Write-Host ''
Write-Host "Listo: el proyecto esta en $Nuevo" -ForegroundColor Green
Write-Host 'Las carpetas originales siguen en su lugar. Borralas recien cuando hayas probado la nueva.'
Write-Host 'En una ventana nueva de PowerShell:'
Write-Host "  cd `"$Nuevo`""
Write-Host '  claude remote-control --chrome'
