# Arma la línea de tiempo del video y la guarda: medios/<id>/render/plan.json, audio.wav, palabras.json, subtitulos.srt
# Uso: python armar_video.py <video> [partes] [render|prueba]   -> imprime la lista de partes para el render en paralelo (JSON)
# Con "prueba" arma solo las secciones de video.json["prueba"] (intro + un punto) en medios/<id>/prueba/, sin tocar render/.
import os, sys, json
from comun import RAIZ, video, medios
from motor.armado import armar, guardar_audio

vid = sys.argv[1]; partes = int(sys.argv[2]) if len(sys.argv) > 2 else 10
carpeta = sys.argv[3] if len(sys.argv) > 3 else "render"
v = video(vid)
if carpeta == "prueba": v["secciones"] = [x for x in v["secciones"] if x["id"] in v["prueba"]]
elegida = json.load(open(os.path.join(RAIZ, "videos", vid, "voz_elegida.json"), encoding="utf-8"))
m = medios(vid); out = medios(vid, carpeta)
plan, audio, total, pal = armar(v, elegida, m)
json.dump({"total": total, "plan": plan}, open(os.path.join(out, "plan.json"), "w"), ensure_ascii=False)
json.dump(pal, open(os.path.join(out, "palabras.json"), "w", encoding="utf-8"), ensure_ascii=False)
guardar_audio(audio, os.path.join(out, "audio.wav"))
# en la rama medios solo entra un archivo de menos de 100 MB: se guarda en FLAC (sin pérdida) y se borra el WAV
import subprocess
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(out, "audio.wav"), "-c:a", "flac", os.path.join(out, "audio.flac")], check=True)
os.remove(os.path.join(out, "audio.wav"))

# subtítulos exactos del guion (frases de hasta ~42 caracteres)
def hms(t): h = int(t // 3600); mi = int(t % 3600 // 60); s = t % 60; return f"{h:02d}:{mi:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
bloques = []
for sid, ws in pal.items():
    cur = []
    for i, w in enumerate(ws):
        if cur and w[1] - cur[-1][2] > 1.0:          # pausa larga (p. ej. un momento de sonido): cerrar el bloque
            bloques.append(cur); cur = []
        cur.append(w)
        if len(" ".join(x[0] for x in cur)) > 38 or w[0][-1] in ".?!…":
            bloques.append(cur); cur = []
    if cur: bloques.append(cur)
lin = []
for n, b in enumerate(bloques):
    fin = b[-1][2] + 0.4
    fin = max(fin, b[0][1] + 0.5)
    if n + 1 < len(bloques): fin = min(fin, bloques[n + 1][0][1] - 0.05)
    lin.append(f"{n + 1}\n{hms(b[0][1])} --> {hms(fin)}\n{' '.join(x[0] for x in b)}\n")
open(os.path.join(out, "subtitulos.srt"), "w", encoding="utf-8").write("\n".join(lin))

# partes alineadas a cuadros (30 fps)
paso = round(total / partes * 30) / 30
print(json.dumps([{"i": i, "desde": round(i * paso, 4), "hasta": round(min(total, (i + 1) * paso), 4)} for i in range(partes)]))
