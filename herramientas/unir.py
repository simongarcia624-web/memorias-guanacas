# Une las partes, agrega la voz y deja: final.mp4 (calidad completa), vista_previa.mp4 (480p, para revisar) y hojas de contacto.
# Uso: python unir.py <video> <carpeta_con_partes> [render|prueba] [final|revision]
# "final" solo une (para publicar enseguida); "revision" hace la vista previa y las hojas después; sin nada, las dos cosas.
import os, sys, glob, subprocess
from comun import medios
from PIL import Image
vid, dirp = sys.argv[1], sys.argv[2]; r = medios(vid, sys.argv[3] if len(sys.argv) > 3 else "render")
que = sys.argv[4] if len(sys.argv) > 4 else ""
if que != "revision":
    partes = sorted(glob.glob(os.path.join(dirp, "**", "parte_*.mp4"), recursive=True), key=lambda f: os.path.basename(f))
    open("lista.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in partes))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-i", os.path.join(r, "audio.flac"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "alimiter=limit=0.84:level=false", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "final.mp4"], check=True)
    if que == "final": sys.exit(0)
os.makedirs("cuadros", exist_ok=True)   # una sola lectura del video para las dos salidas
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "final.mp4", "-filter_complex", "[0:v]scale=854:480,split[a][b];[b]fps=1/5,scale=320:180[c]",
                "-map", "[a]", "-map", "0:a", "-c:v", "libx264", "-crf", "30", "-preset", "veryfast", "-c:a", "aac", "-b:a", "64k",
                os.path.join(r, "vista_previa.mp4"), "-map", "[c]", "cuadros/c_%04d.jpg"], check=True)
fs = sorted(glob.glob("cuadros/*.jpg"))
for k in range(0, len(fs), 60):
    hoja = Image.new("RGB", (3200, 1080))
    for j, f in enumerate(fs[k:k + 60]): hoja.paste(Image.open(f), ((j % 10) * 320, (j // 10) * 180))
    hoja.save(os.path.join(r, f"hoja_{k // 60:02d}.jpg"), quality=80)
print("listo")
