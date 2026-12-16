param([string]$Modo = 'prueba')
# Hace el video en esta PC. Instala lo que falte la primera vez. No deja nada corriendo ni conectado al terminar.
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$VideoId = '06-colon-70-80'
$Carpeta = '06 - Un colon 70-80'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$raiz = Split-Path -Parent (Split-Path -Parent $aqui)
$trab = Join-Path $aqui 'trabajo'
$prog = Join-Path $aqui 'programas'
$salida = Join-Path $raiz "Videos\$Carpeta"
function Paso($t) { Write-Host ''; Write-Host "== $t" -ForegroundColor Cyan }
function Primero($rutas) { foreach ($r in $rutas) { if ($r -and (Test-Path $r)) { return $r } }; return $null }
function InstalarPrograma($id) {
  if (-not (Get-Command winget.exe -ErrorAction SilentlyContinue)) { throw "Falta winget (Instalador de aplicacion, en Microsoft Store)." }
  & winget.exe install --id $id -e --source winget --accept-package-agreements --accept-source-agreements | Out-Host
}
$codigo = 1
try {
  (Get-Process -Id $PID).PriorityClass = 'BelowNormal'
  Add-Type -Name Energia -Namespace Guanacas -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
  [void][Guanacas.Energia]::SetThreadExecutionState([uint32]2147483649)
  New-Item -ItemType Directory -Force $trab, $prog, $salida | Out-Null

  $ff = Join-Path $raiz 'Sistema\descargas\ffmpeg.exe'
  if (-not (Test-Path $ff)) { throw 'No encuentro ffmpeg.exe en Sistema\descargas' }

  $pys = @("$env:LOCALAPPDATA\Programs\Python\Python312\python.exe", "$env:ProgramFiles\Python312\python.exe")
  $venv = Join-Path $prog 'python'
  $py = Join-Path $venv 'Scripts\python.exe'
  if (-not (Test-Path (Join-Path $prog 'listo.txt'))) {
    Paso 'Primera vez: instalo Python y sus librerias (unos minutos)'
    $base = Primero $pys
    if (-not $base) { InstalarPrograma 'Python.Python.3.12'; $base = Primero $pys }
    if (-not $base) { throw 'No se pudo instalar Python 3.12' }
    if (-not (Test-Path $py)) { & $base -m venv $venv; if ($LASTEXITCODE) { throw 'No se pudo preparar Python' } }
    & $py -m pip install -q --disable-pip-version-check numpy opencv-python-headless pillow requests google-auth faster-whisper
    if ($LASTEXITCODE) { throw 'No se pudieron bajar las librerias de Python (revisa internet)' }
    Set-Content (Join-Path $prog 'listo.txt') 'ok'
  }

  # paquetes que deja Claude: se abren solo si son nuevos
  foreach ($z in Get-ChildItem (Join-Path $aqui 'paquetes') -Filter *.zip | Sort-Object Name) {
    $m = Join-Path $prog ($z.BaseName + '.abierto')
    $v = "$($z.Length) $($z.LastWriteTimeUtc.Ticks)"
    if (-not (Test-Path $m) -or (Get-Content $m -Raw).Trim() -ne $v) {
      Write-Host "Abriendo $($z.Name)..."
      & "$env:SystemRoot\System32\tar.exe" -xf $z.FullName -C $trab
      if ($LASTEXITCODE) { throw "No se pudo abrir $($z.Name)" }
      Set-Content $m $v
    }
  }

  $env:PATH = (Split-Path -Parent $ff) + ';' + $env:PATH
  $env:PYTHONUTF8 = '1'
  $env:HF_HUB_DISABLE_SYMLINKS_WARNING = '1'
  $env:GOOGLE_PROJECT = 'striped-antler-514119-v0'
  $her = Join-Path $trab 'herramientas'

  & $py (Join-Path $her 'revisar_google.py')
  if ($LASTEXITCODE) {
    Paso 'Entrar a Google (una sola vez)'
    $gcs = @("$env:LOCALAPPDATA\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd", "${env:ProgramFiles(x86)}\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd", "$env:ProgramFiles\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd")
    $gc = Primero $gcs
    if (-not $gc) { Write-Host 'Instalo el programa oficial de Google Cloud...'; InstalarPrograma 'Google.CloudSDK'; $gc = Primero $gcs }
    if (-not $gc) { throw 'No se pudo instalar Google Cloud' }
    Write-Host 'Se abre el navegador. Entra con la cuenta de Google que tiene el credito de prueba y acepta los permisos.' -ForegroundColor Yellow
    $ErrorActionPreference = 'Continue'
    & $gc auth application-default login --disable-quota-project
    $ErrorActionPreference = 'Stop'
    & $py (Join-Path $her 'revisar_google.py')
    if ($LASTEXITCODE) { throw 'Google no dio permiso. Revisa que sea la cuenta del credito de prueba.' }
  }

  Write-Host ''
  Write-Host 'Podes seguir usando la PC. Si cerras esta ventana, la proxima vez sigue desde donde quedo.' -ForegroundColor Yellow
  if ($Modo -eq 'prueba') { & $py (Join-Path $her 'hacer_video.py') $VideoId $salida prueba }
  else { & $py (Join-Path $her 'hacer_video.py') $VideoId $salida }
  $codigo = $LASTEXITCODE
  if ($codigo -eq 0) { Start-Process explorer.exe ('"' + $salida + '"') }
} catch {
  Write-Host ''
  Write-Host "ERROR: $($_.Exception.Message)" -ForegroundColor Red
  Write-Host 'Mandale a Claude una captura de esta ventana.' -ForegroundColor Red
} finally {
  try { [void][Guanacas.Energia]::SetThreadExecutionState([uint32]2147483648) } catch {}
}
exit $codigo
