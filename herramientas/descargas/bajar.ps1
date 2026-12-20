# Baja clips (o tramos de clips) de YouTube, Facebook, TikTok, etc. segun lista.txt
# Insiste solo: repite las vueltas hasta que esten todos (o hasta 15 vueltas), con esperas entre vueltas.
$ErrorActionPreference = 'Continue'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$ytdlp = Join-Path $aqui 'yt-dlp.exe'
$lista = Join-Path $aqui 'lista.txt'
if (-not (Test-Path $lista)) { Write-Host "No encuentro lista.txt en $aqui"; exit 1 }
Write-Host "Actualizando yt-dlp..."
& $ytdlp -U | Out-Null

# Deno (motor JavaScript oficial que yt-dlp necesita para YouTube). Se baja una sola vez desde el GitHub oficial de Deno.
$deno = Join-Path $aqui 'deno.exe'
if (-not (Test-Path $deno)) {
  Write-Host "Bajando Deno (una sola vez, desde github.com/denoland/deno)..."
  $zip = Join-Path $env:TEMP 'deno.zip'
  try {
    Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/denoland/deno/releases/latest/download/deno-x86_64-pc-windows-msvc.zip' -OutFile $zip
    Expand-Archive -Path $zip -DestinationPath $aqui -Force
    Remove-Item $zip -ErrorAction SilentlyContinue
  } catch { Write-Host "No pude bajar Deno: $_" }
}

# Leer la lista una vez
$carpeta = $null; $items = @()
foreach ($linea in Get-Content $lista -Encoding UTF8) {
  $l = $linea.Trim()
  if ($l -eq '' -or $l.StartsWith('#')) { continue }
  if ($l.ToLower().StartsWith('carpeta=')) { $carpeta = $l.Substring(8).Trim(); New-Item -ItemType Directory -Force -Path $carpeta | Out-Null; continue }
  if (-not $carpeta) { Write-Host "Falta la linea carpeta= al principio de lista.txt"; exit 1 }
  $p = $l.Split('|') | ForEach-Object { $_.Trim() }
  $items += ,@($carpeta, $p)
}

function Listo($carp, $nombre) {
  $f = Join-Path $carp ($nombre + '.mp4')
  return (Test-Path $f) -and ((Get-Item $f).Length -gt 20000)
}

$maxVueltas = 8
for ($vuelta = 1; $vuelta -le $maxVueltas; $vuelta++) {
  $faltan = @($items | Where-Object { -not (Listo $_[0] $_[1][0]) })
  if ($faltan.Count -eq 0) { break }
  Write-Host ""
  Write-Host "########## Vuelta $vuelta de $maxVueltas - faltan $($faltan.Count) ##########"
  foreach ($it in $faltan) {
    $carp = $it[0]; $p = $it[1]; $nombre = $p[0]; $url = $p[1]
    $destino = Join-Path $carp ($nombre + '.%(ext)s')
    $opts = @('--no-playlist', '-f', 'bv*[height<=1080]+ba/b', '--merge-output-format', 'mp4',
              '--retries', '10', '--fragment-retries', '20', '--retry-sleep', '5',
              '--socket-timeout', '30', '--sleep-requests', '4', '--sleep-interval', '10', '--max-sleep-interval', '25', '--ffmpeg-location', $aqui, '-o', $destino)
    if (Test-Path $deno) { $opts += @('--js-runtimes', ('deno:' + $deno)) }
    if ($p.Count -ge 4 -and $p[2] -ne '' -and $p[3] -ne '') {
      $opts += @('--download-sections', ('*' + $p[2] + '-' + $p[3]), '--force-keyframes-at-cuts')
    }
    Write-Host ""
    Write-Host "=== $nombre ==="
    $salida = & $ytdlp @opts $url 2>&1 | Tee-Object -Variable lineas | ForEach-Object { Write-Host $_ }
    if (($lineas | Out-String) -match "confirm you.re not a bot|HTTP Error 429|Too Many Requests") {
      Write-Host ""
      Write-Host "YouTube bloqueo la conexion por unas horas (cree que es un bot)."
      Write-Host "Cerra esta ventana y proba de nuevo mas tarde (esta noche o manana)."
      Write-Host "Seguir intentando ahora solo alarga el bloqueo. Lo que ya se bajo queda guardado."
      $listos = @($items | Where-Object { Listo $_[0] $_[1][0] }).Count
      Write-Host "Bajados hasta ahora: $listos de $($items.Count)."
      exit 2
    }
    Start-Sleep -Seconds 30
  }
  $quedan = @($items | Where-Object { -not (Listo $_[0] $_[1][0]) })
  if ($quedan.Count -gt 0 -and $vuelta -lt $maxVueltas) {
    $espera = [Math]::Min(180 * $vuelta, 900)
    Write-Host ""
    Write-Host "Quedan $($quedan.Count). Espero $espera s y vuelvo a intentar (no cierres la ventana)..."
    Start-Sleep -Seconds $espera
  }
}

$final = @($items | Where-Object { -not (Listo $_[0] $_[1][0]) })
Write-Host ""
Write-Host "Bajados: $($items.Count - $final.Count) de $($items.Count)."
if ($final.Count -gt 0) {
  Write-Host ("Despues de $maxVueltas vueltas no se pudieron bajar: " + (($final | ForEach-Object { $_[1][0] }) -join ', '))
} else {
  Write-Host "Estan todos. Ya podes avisarle a Claude: listo."
}
