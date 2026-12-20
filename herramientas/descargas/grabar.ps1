# Graba con OBS los tramos de lista.txt (misma lista que BAJAR_CLIPS): abre cada video en el navegador
# en el minuto justo, lo pone en pantalla completa, graba el tramo y guarda el archivo con su nombre.
$ErrorActionPreference = 'Stop'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$lista = Join-Path $aqui 'lista.txt'
$sinFin = 150   # segundos a grabar cuando la lista no dice "hasta"

function Seg($t) { if (-not $t) { return $null }; $s = 0; foreach ($x in $t.Split(':')) { $s = $s * 60 + [double]$x }; return $s }

# --- conexion con OBS (WebSocket, puerto 4455) ---
$ws = New-Object System.Net.WebSockets.ClientWebSocket
try { $ws.ConnectAsync([Uri]'ws://127.0.0.1:4455', [Threading.CancellationToken]::None).Wait() }
catch { Write-Host "No me pude conectar con OBS. Abri OBS y activa: Herramientas > Configuracion del servidor WebSocket > Activar (sin autenticacion)."; exit 1 }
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

# Fuente de captura de pantalla (la crea una sola vez)
$esc = (Pedir 'GetCurrentProgramScene' $null).responseData.currentProgramSceneName
$pant = (Pedir 'GetInputList' @{ inputKind = 'monitor_capture' }).responseData.inputs
if (-not $pant -or $pant.Count -eq 0) { $null = Pedir 'CreateInput' @{ sceneName = $esc; inputName = 'Pantalla'; inputKind = 'monitor_capture'; sceneItemEnabled = $true }; Start-Sleep 2 }

# --- lista ---
if (-not (Test-Path $lista)) { Write-Host "No encuentro lista.txt"; exit 1 }
$carpeta = $null; $items = @()
foreach ($linea in Get-Content $lista -Encoding UTF8) {
  $l = $linea.Trim(); if ($l -eq '' -or $l.StartsWith('#')) { continue }
  if ($l.ToLower().StartsWith('carpeta=')) { $carpeta = $l.Substring(8).Trim(); New-Item -ItemType Directory -Force -Path $carpeta | Out-Null; continue }
  $p = $l.Split('|') | ForEach-Object { $_.Trim() }; $items += ,@($carpeta, $p)
}
$teclas = New-Object -ComObject WScript.Shell
$hechos = 0; $total = $items.Count; $n = 0
foreach ($it in $items) {
  $n++; $carp = $it[0]; $p = $it[1]; $nombre = $p[0]; $url = $p[1]
  if ((Test-Path (Join-Path $carp "$nombre.mp4")) -or (Test-Path (Join-Path $carp "$nombre.mkv"))) { Write-Host "Ya esta: $nombre"; $hechos++; continue }
  if ($url -notmatch 'youtu') { Write-Host "Salteo (no es YouTube, va con BAJAR_CLIPS): $nombre"; continue }
  $desde = Seg $(if ($p.Count -ge 3) { $p[2] }); if (-not $desde) { $desde = 0 }
  $hasta = Seg $(if ($p.Count -ge 4) { $p[3] }); $dur = $(if ($hasta) { $hasta - $desde } else { $sinFin })
  $abrir = [Math]::Max(0, [int]$desde - 6)
  $sep = $(if ($url.Contains('?')) { '&' } else { '?' })
  Write-Host ""; Write-Host "=== $n de ${total}: $nombre ($([int]$dur) s) ==="
  Start-Process ($url + $sep + "t=" + $abrir + "s")
  Start-Sleep -Seconds 7
  $teclas.SendKeys('f')          # pantalla completa de YouTube
  Start-Sleep -Seconds 1
  $null = Pedir 'StartRecord' $null
  Start-Sleep -Seconds ([int]$dur + 8)
  $fin = Pedir 'StopRecord' $null
  Start-Sleep -Seconds 3
  $teclas.SendKeys('{ESC}'); Start-Sleep -Milliseconds 500; $teclas.SendKeys('^w')
  $archivo = $fin.responseData.outputPath
  if ($archivo -and (Test-Path $archivo)) {
    $ext = [IO.Path]::GetExtension($archivo)
    Move-Item -Force $archivo (Join-Path $carp ($nombre + $ext)); $hechos++; Write-Host "Guardado: $nombre$ext"
  } else { Write-Host "No encontre la grabacion de $nombre" }
  Start-Sleep -Seconds 3
}
Write-Host ""; Write-Host "Grabados: $hechos de $total. Avisale a Claude: listo."
