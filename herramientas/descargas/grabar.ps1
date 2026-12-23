# Graba con OBS los tramos de YouTube de lista.txt usando el navegador interno de OBS (fuente de navegador).
# No usa tu navegador, ni el mouse ni el teclado: podes seguir usando la PC mientras graba.
$ErrorActionPreference = 'Stop'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$lista = Join-Path $aqui 'lista.txt'
$sinFin = 150   # segundos a grabar cuando la lista no dice "hasta"
$antes = 4      # segundos de margen antes del tramo
$despues = 4    # segundos de margen despues del tramo
$espera = 240   # segundos que se espera a que terminen los anuncios antes de recargar el video
$intentos = 3   # veces que se prueba cada clip

# La carpeta "Memorias Guanacas" puede estar en otra PC o en otra ruta: se usa la que contiene a este script (Sistema\descargas\..\..)
$raiz = Split-Path -Parent (Split-Path -Parent $aqui)
function Ubicar($r) { if ($r -match '[\\/]Memorias Guanacas[\\/](.+)$') { return (Join-Path $raiz $Matches[1]) }; return $r }
function Seg($t) { if (-not $t) { return $null }; $s = 0; foreach ($x in $t.Split(':')) { $s = $s * 60 + [double]$x }; return $s }
function IdVideo($u) { if ($u -match '(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})') { return $Matches[1] }; return $null }

# --- fotos bajadas con el navegador: linea "#fotos=mg11_*.jpg" en lista.txt -> se mueven a <carpeta>\fotos ---
if (Test-Path $lista) {
  $patron = $null; $carpFotos = $null
  foreach ($linea in Get-Content $lista -Encoding UTF8) {
    $l = $linea.Trim()
    if ($l.ToLower().StartsWith('#fotos=')) { $patron = $l.Substring(7).Trim() }
    if (-not $carpFotos -and $l.ToLower().StartsWith('carpeta=')) { $carpFotos = Join-Path (Ubicar $l.Substring(8).Trim()) 'fotos' }
  }
  if ($patron -and $carpFotos) {
    New-Item -ItemType Directory -Force -Path $carpFotos | Out-Null
    $origenes = @((Join-Path $env:USERPROFILE 'Descargas'), (Join-Path $env:USERPROFILE 'Downloads'))
    try { $origenes += [Environment]::ExpandEnvironmentVariables((Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders').'{374DE290-123F-4565-9164-39C4925E467B}') } catch { }
    foreach ($o in ($origenes | Where-Object { $_ } | Select-Object -Unique)) {
      if (-not (Test-Path $o)) { continue }
      foreach ($f in @(Get-ChildItem -Path $o -Filter $patron -File)) {
        $destino = Join-Path $carpFotos ($f.Name -replace ' \(\d+\)', '')
        if (Test-Path $destino) {
          $rep = Join-Path $carpFotos '_repetidas'; New-Item -ItemType Directory -Force -Path $rep | Out-Null
          Move-Item -Force -LiteralPath $f.FullName -Destination (Join-Path $rep $f.Name)
        } else { Move-Item -LiteralPath $f.FullName -Destination $destino }
      }
    }
    Write-Host "Fotos en la carpeta: $(@(Get-ChildItem -Path $carpFotos -File).Count)"
  }
}

# --- conexion con OBS ---
$ws = New-Object System.Net.WebSockets.ClientWebSocket
try { $ws.ConnectAsync([Uri]'ws://127.0.0.1:4455', [Threading.CancellationToken]::None).Wait() }
catch { Write-Host "No me pude conectar con OBS. Abri OBS y activa: Herramientas > Configuracion del servidor WebSocket > Habilitar (sin autenticacion)."; exit 1 }
function Enviar($o) {
  $b = [Text.Encoding]::UTF8.GetBytes((ConvertTo-Json $o -Depth 8 -Compress))
  $ws.SendAsync((New-Object 'ArraySegment[byte]' -ArgumentList @(,$b)), [Net.WebSockets.WebSocketMessageType]::Text, $true, [Threading.CancellationToken]::None).Wait()
}
function Recibir {
  $buf = New-Object byte[] 65536; $ms = New-Object IO.MemoryStream
  do { $r = $ws.ReceiveAsync((New-Object 'ArraySegment[byte]' -ArgumentList @(,$buf)), [Threading.CancellationToken]::None).Result; $ms.Write($buf, 0, $r.Count) } while (-not $r.EndOfMessage)
  return ([Text.Encoding]::UTF8.GetString($ms.ToArray()) | ConvertFrom-Json)
}
function Pedir($tipo, $datos) {
  $id = [guid]::NewGuid().ToString()
  $d = @{ requestType = $tipo; requestId = $id }; if ($datos) { $d.requestData = $datos }
  Enviar @{ op = 6; d = $d }
  while ($true) { $m = Recibir; if ($m.op -eq 7 -and $m.d.requestId -eq $id) { return $m.d } }
}
$hola = Recibir
if ($hola.d.authentication) { Write-Host "OBS tiene contrasena. En Herramientas > Configuracion del servidor WebSocket destilda 'Habilitar autenticacion' y volve a probar."; exit 1 }
Enviar @{ op = 1; d = @{ rpcVersion = 1; eventSubscriptions = 0 } }; $null = Recibir

# true si el reproductor esta tapado (magenta): esta cargando, hay un anuncio o el video ya termino
function Tapado {
  $r = Pedir 'GetSourceScreenshot' @{ sourceName = $fuente; imageFormat = 'bmp'; imageWidth = 16; imageHeight = 16 }
  if (-not $r.responseData.imageData) { return $null }
  $b = [Convert]::FromBase64String(($r.responseData.imageData -replace '^data:[^,]*,', ''))
  $ini0 = [BitConverter]::ToInt32($b, 10); $an = [BitConverter]::ToInt32($b, 18); $al = [Math]::Abs([BitConverter]::ToInt32($b, 22)); $bpp = [int]([BitConverter]::ToInt16($b, 28) / 8)
  $fila = [int]([Math]::Floor(($an * $bpp + 3) / 4) * 4); $tapados = 0; $total = 0
  foreach ($y in 3, 8, 12) { foreach ($x in 3, 8, 12) {
    $i = $ini0 + [int]($y * $al / 16) * $fila + [int]($x * $an / 16) * $bpp; $total++
    if ($b[$i] -gt 200 -and $b[$i + 1] -lt 70 -and $b[$i + 2] -gt 200) { $tapados++ }
  } }
  return ($tapados -eq $total)
}
# espera hasta que Tapado valga $valor; devuelve $false si se acaba el tiempo
function Esperar($valor, $segundos) {
  $limite = (Get-Date).AddSeconds($segundos)
  while ((Get-Date) -lt $limite) { if ((Tapado) -eq $valor) { return $true }; Start-Sleep -Milliseconds 150 }
  return $false
}

# --- si una corrida anterior se corto, OBS pudo quedar grabando ---
if ((Pedir 'GetRecordStatus' $null).responseData.outputActive) { Write-Host "OBS habia quedado grabando de antes: lo detengo."; $null = Pedir 'StopRecord' $null; Start-Sleep -Seconds 2 }

# --- preparar OBS: escena propia 1920x1080 con una fuente de navegador ---
$escena = 'MG Clips'; $fuente = 'MG Navegador'
$null = Pedir 'SetVideoSettings' @{ baseWidth = 1920; baseHeight = 1080; outputWidth = 1920; outputHeight = 1080 }
$escenas = (Pedir 'GetSceneList' $null).responseData.scenes | ForEach-Object { $_.sceneName }
if ($escenas -notcontains $escena) { $null = Pedir 'CreateScene' @{ sceneName = $escena } }
$escenaAnterior = (Pedir 'GetCurrentProgramScene' $null).responseData.currentProgramSceneName
$null = Pedir 'SetCurrentProgramScene' @{ sceneName = $escena }
$ajustes = @{ url = 'about:blank'; width = 1920; height = 1080; reroute_audio = $true; fps = 30; css = 'body{margin:0;background:#000;overflow:hidden}' }
$fuentes = (Pedir 'GetInputList' @{ inputKind = 'browser_source' }).responseData.inputs | ForEach-Object { $_.inputName }
if ($fuentes -notcontains $fuente) { $null = Pedir 'CreateInput' @{ sceneName = $escena; inputName = $fuente; inputKind = 'browser_source'; inputSettings = $ajustes; sceneItemEnabled = $true } }
else { $null = Pedir 'SetInputSettings' @{ inputName = $fuente; inputSettings = $ajustes } }
$null = Pedir 'SetInputMute' @{ inputName = $fuente; inputMuted = $false }

# silenciar microfono y sonidos de Windows mientras graba (se restauran al final)
$memoria = Join-Path $aqui '_silenciados.txt'
$silenciados = @(); if (Test-Path $memoria) { $silenciados = @(Get-Content $memoria -Encoding UTF8 | Where-Object { $_ }) }
foreach ($tipo in 'wasapi_output_capture', 'wasapi_input_capture') {
  foreach ($e in (Pedir 'GetInputList' @{ inputKind = $tipo }).responseData.inputs) {
    if (-not (Pedir 'GetInputMute' @{ inputName = $e.inputName }).responseData.inputMuted) {
      $null = Pedir 'SetInputMute' @{ inputName = $e.inputName; inputMuted = $true }; $silenciados += $e.inputName
    }
  }
}

if ($silenciados.Count) { $silenciados | Set-Content $memoria -Encoding UTF8 }

# --- lista ---
if (-not (Test-Path $lista)) { Write-Host "No encuentro lista.txt"; exit 1 }
$carpeta = $null; $items = @()
foreach ($linea in Get-Content $lista -Encoding UTF8) {
  $l = $linea.Trim(); if ($l -eq '' -or $l.StartsWith('#')) { continue }
  if ($l.ToLower().StartsWith('carpeta=')) { $carpeta = Ubicar $l.Substring(8).Trim(); New-Item -ItemType Directory -Force -Path $carpeta | Out-Null; continue }
  $p = $l.Split('|') | ForEach-Object { $_.Trim() }; $items += ,@($carpeta, $p)
}
$yt = @($items | Where-Object { IdVideo $_[1][1] })
$hechos = 0; $n = 0; $fallas = @()
try {
  foreach ($it in $yt) {
    $n++; $carp = $it[0]; $p = $it[1]; $nombre = $p[0]; $id = IdVideo $p[1]
    $control = Join-Path $carp '_control'; New-Item -ItemType Directory -Force -Path $control | Out-Null
    $ok = Join-Path $control "$nombre.ok"
    $viejos = @(Get-ChildItem -Path $carp -File | Where-Object { $_.BaseName -eq $nombre -and $_.Extension -in '.mp4', '.mkv' })
    if ($viejos.Count) {
      if (Test-Path $ok) { Write-Host "Ya esta: $nombre"; $hechos++; continue }
      $apartados = Join-Path $carp '_con_anuncios'; New-Item -ItemType Directory -Force -Path $apartados | Out-Null
      foreach ($x in $viejos) { Move-Item -Force -LiteralPath $x.FullName -Destination (Join-Path $apartados $x.Name) }
    }
    $desde = Seg $(if ($p.Count -ge 3) { $p[2] }); if (-not $desde) { $desde = 0 }
    $hasta = Seg $(if ($p.Count -ge 4) { $p[3] }); $dur = $(if ($hasta) { $hasta - $desde } else { $sinFin })
    $ini = [int][Math]::Max(0, $desde - $antes); $fin = [int]($desde + $dur + $despues)
    Write-Host ""; Write-Host "=== $n de $($yt.Count): $nombre ($([int]($fin - $ini)) s) ==="
    $bien = $false
    for ($k = 1; $k -le $intentos -and -not $bien; $k++) {
      $dirUrl = "https://simongarcia624-web.github.io/memorias-guanacas/reproductor.html?v=$id&start=$ini&end=$fin&r=$([guid]::NewGuid().ToString('N').Substring(0, 8))"
      $null = Pedir 'SetInputSettings' @{ inputName = $fuente; inputSettings = @{ url = $dirUrl } }
      if (-not (Esperar $true 30)) { Write-Host "  no cargo el reproductor (intento $k)"; continue }
      Write-Host "  esperando a que empiece el video (si hay anuncio, no se graba)..."
      if (-not (Esperar $false $espera)) { Write-Host "  no empezo el video (intento $k)"; continue }
      $null = Pedir 'StartRecord' $null; $reloj = [Diagnostics.Stopwatch]::StartNew()
      Write-Host "  grabando"
      $esperado = $fin - $ini
      if (-not (Esperar $true ([Math]::Min(5, $esperado / 2)))) {
        $null = Pedir 'SaveSourceScreenshot' @{ sourceName = $fuente; imageFormat = 'jpg'; imageFilePath = (Join-Path $control "$nombre.jpg"); imageWidth = 640 }
        $null = Esperar $true ($esperado + 15)
      }
      $seg = $reloj.Elapsed.TotalSeconds
      $res = Pedir 'StopRecord' $null
      Start-Sleep -Seconds 3
      $archivo = $res.responseData.outputPath
      if (-not $archivo -or -not (Test-Path $archivo)) { Write-Host "  no encontre la grabacion (intento $k)"; continue }
      $ext = [IO.Path]::GetExtension($archivo)
      # la cuenta puede quedar corta si el video termina antes de "hasta" + margen
      if ($seg -lt ($esperado - $despues - 3)) {
        Write-Host "  quedo corto: $([int]$seg) de $([int]$esperado) s (intento $k)"
        $apartados = Join-Path $carp '_con_anuncios'; New-Item -ItemType Directory -Force -Path $apartados | Out-Null
        Move-Item -Force $archivo (Join-Path $apartados ("$nombre" + "_corto$k" + $ext)); continue
      }
      Move-Item -Force $archivo (Join-Path $carp ($nombre + $ext)); Set-Content -Path $ok -Value ([int]$seg)
      $hechos++; $bien = $true; Write-Host "  Guardado: $nombre$ext"
    }
    $null = Pedir 'SetInputSettings' @{ inputName = $fuente; inputSettings = @{ url = 'about:blank' } }
    if (-not $bien) { $fallas += $nombre }
  }
} finally {
  foreach ($s in $silenciados) { $null = Pedir 'SetInputMute' @{ inputName = $s; inputMuted = $false } }
  if (Test-Path $memoria) { Remove-Item $memoria }
  $null = Pedir 'SetCurrentProgramScene' @{ sceneName = $escenaAnterior }
}
Write-Host ""
Write-Host "Grabados: $hechos de $($yt.Count) clips de YouTube."
if ($fallas.Count) { Write-Host ("Fallaron: " + ($fallas -join ', ')) }
$otros = $items.Count - $yt.Count; if ($otros -gt 0) { Write-Host "Los $otros que no son de YouTube se bajan con BAJAR_CLIPS.bat." }
Write-Host "Avisale a Claude: listo."
