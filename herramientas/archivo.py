# Baja material REAL de archivo (videos y fotos) de cualquier enlace: YouTube, Facebook, TikTok, Instagram o una imagen directa.
# Pedido: {"tipo":"archivo","video":"<id>","clips":[{"nombre","url","desde":"mm:ss","hasta":"mm:ss"}],"fotos":[{"nombre","url"}]}
# Salida: medios/<id>/archivo/<nombre>.mp4 (sin audio, hasta 1080p) y <nombre>.jpg. Anota la fuente en fuentes.json.
import os, json, glob, subprocess
import requests
from comun import medios, log, pedido

p = pedido(); vid = p["video"]; out = medios(vid, "archivo")
ruta_f = os.path.join(out, "fuentes.json")
fuentes = json.load(open(ruta_f, encoding="utf-8")) if os.path.exists(ruta_f) else {}
for c in p.get("clips", []):
    dst = os.path.join(out, c["nombre"] + ".mp4")
    if os.path.exists(dst): continue
    cmd = ["yt-dlp", "-q", "--no-warnings", "-f", "bv*[height<=1080]/b", "-o", os.path.join(out, c["nombre"] + ".tmp.%(ext)s")]
    if c.get("desde"): cmd += ["--download-sections", f"*{c['desde']}-{c.get('hasta', 'inf')}", "--force-keyframes-at-cuts"]
    r = subprocess.run(cmd + [c["url"]], capture_output=True, text=True)
    tmp = glob.glob(os.path.join(out, c["nombre"] + ".tmp.*"))
    if r.returncode or not tmp: log(vid, "FALLO clip", c["nombre"], (r.stderr or r.stdout)[-300:]); continue
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp[0], "-an", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", dst])
    for f in tmp: os.remove(f)
    fuentes[c["nombre"]] = {k: c.get(k) for k in ("url", "desde", "hasta", "nota")}; log(vid, "clip", c["nombre"])
for f in p.get("fotos", []):
    dst = os.path.join(out, f["nombre"] + ".jpg")
    if os.path.exists(dst): continue
    try:
        r = requests.get(f["url"], timeout=60, headers={"User-Agent": "Mozilla/5.0"}); r.raise_for_status()
        from PIL import Image; import io
        Image.open(io.BytesIO(r.content)).convert("RGB").save(dst, quality=95)
        fuentes[f["nombre"]] = {"url": f["url"], "nota": f.get("nota")}; log(vid, "foto", f["nombre"])
    except Exception as e: log(vid, "FALLO foto", f["nombre"], str(e)[:200])
json.dump(fuentes, open(ruta_f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
