# Baja clips (o tramos de clips) de YouTube, Facebook, TikTok, etc. segun lista.txt
$ErrorActionPreference = 'Continue'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$ytdlp = Join-Path $aqui 'yt-dlp.exe'
$lista = Join-Path $aqui 'lista.txt'
if (-not (Test-Path $lista)) { Write-Host "No encuentro lista.txt en $aqui"; exit 1 }
Write-Host "Actualizando yt-dlp..."
& $ytdlp -U | Out-Null
$carpeta = $null; $ok = 0; $mal = @()
foreach ($linea in Get-Content $lista -Encoding UTF8) {
  $l = $linea.Trim()
  if ($l -eq '' -or $l.StartsWith('#')) { continue }
  if ($l.ToLower().StartsWith('carpeta=')) { $carpeta = $l.Substring(8).Trim(); New-Item -ItemType Directory -Force -Path $carpeta | Out-Null; continue }
  if (-not $carpeta) { Write-Host "Falta la linea carpeta= al principio de lista.txt"; exit 1 }
  $p = $l.Split('|') | ForEach-Object { $_.Trim() }
  $nombre = $p[0]; $url = $p[1]
  $destino = Join-Path $carpeta ($nombre + '.%(ext)s')
  if (Test-Path (Join-Path $carpeta ($nombre + '.mp4'))) { Write-Host "Ya existe: $nombre"; $ok++; continue }
  $opts = @('--no-playlist', '-f', 'bv*[height<=1080]+ba/b', '--merge-output-format', 'mp4',
            '--ffmpeg-location', $aqui, '-o', $destino)
  if ($p.Count -ge 4 -and $p[2] -ne '' -and $p[3] -ne '') {
    $opts += @('--download-sections', ('*' + $p[2] + '-' + $p[3]), '--force-keyframes-at-cuts')
  }
  Write-Host ""
  Write-Host "=== $nombre ==="
  & $ytdlp @opts $url
  if ($LASTEXITCODE -eq 0) { $ok++ } else { $mal += $nombre }
}
Write-Host ""
Write-Host "Listo: $ok bajados."
if ($mal.Count -gt 0) { Write-Host ("No se pudieron bajar: " + ($mal -join ', ')) }
