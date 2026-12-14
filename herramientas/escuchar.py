# Transcribe el audio original de clips de archivo (para elegir los momentos [SUENA]).
# Pedido: {"tipo":"escuchar","video":"<id>","clips":["c2_jingle", ...]}
# Salida: medios/<id>/archivo/<clip>.escucha.json -> {"palabras":[{w,a,b}], "volumen":[rms cada 0,5 s]}
import os, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
from comun import medios, pedido, log

p = pedido(); vid = p["video"]; carpeta = medios(vid, "archivo")
m = WhisperModel(p.get("modelo", "medium"), device="cpu", compute_type="int8")
for c in p["clips"]:
    ruta = os.path.join(carpeta, c + ".mp4")
    if not os.path.exists(ruta): log(vid, "no existe", c); continue
    wav = "/tmp/_esc.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ruta, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    x = np.frombuffer(open(wav, "rb").read()[44:], np.int16).astype(np.float32) / 32768
    vol = [round(float(np.sqrt(np.mean(x[i:i + 8000] ** 2))), 4) for i in range(0, len(x), 8000)]
    segs, _ = m.transcribe(x, language="es", beam_size=5, word_timestamps=True)
    pal = [{"w": w.word.strip(), "a": round(w.start, 2), "b": round(w.end, 2)} for s in segs for w in s.words]
    json.dump({"palabras": pal, "volumen": vol}, open(os.path.join(carpeta, c + ".escucha.json"), "w", encoding="utf-8"), ensure_ascii=False)
    log(vid, "escuchado", c, " ".join(p["w"] for p in pal)[:300])
