# Transcribe con Whisper las tomas de voz de UNA sección y las compara con el guion.
# Uso: python revisar.py <video> <seccion>. Salida: medios/<id>/voz/<seccion>_t<k>.palabras.json y <seccion>.informe.json
import os, sys, json, re, glob, difflib, wave
import numpy as np
from faster_whisper import WhisperModel
from comun import video, medios

vid, sid = sys.argv[1], sys.argv[2]
sid, _, solo = sid.partition(":")   # "seccion:3" = solo la toma 3
sec = [s for s in video(vid)["secciones"] if s["id"] == sid][0]
carpeta = medios(vid, "voz")
m = WhisperModel("medium", device="cpu", compute_type="int8")
def norm(s): return re.sub(r"[^a-záéíóúñü ]", " ", s.lower()).split()
def difs(a, b): return [(op, a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes() if op != "equal"]
def malas(d): return sum(max(len(x), len(y)) for _, x, y in d)
def pasar(x, off=0, **kw):
    segs, _ = m.transcribe(x, language="es", beam_size=5, word_timestamps=True, **kw)
    return [{"w": w.word.strip(), "a": round(w.start + off, 3), "b": round(w.end + off, 3)} for s in segs for w in s.words]
informe = {}
for f in sorted(glob.glob(os.path.join(carpeta, f"{sid}_t{solo or '*'}.wav"))):
    n = os.path.basename(f)[:-4]
    w = wave.open(f); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = np.interp(np.arange(0, len(x), sr / 16000), np.arange(len(x)), x).astype(np.float32)
    txt = sec.get("texto_voz", sec["texto"]); a = norm(txt); ops = [("pista", pasar(x, initial_prompt=txt[:800]))]
    if malas(difs(a, norm(" ".join(p["w"] for p in ops[0][1])))) > 0.1 * len(a):
        ops.append(("sin_pista", pasar(x, vad_filter=True, condition_on_previous_text=False)))
    met, pal = min(ops, key=lambda o: malas(difs(a, norm(" ".join(p["w"] for p in o[1])))))
    d = difs(a, norm(" ".join(p["w"] for p in pal)))
    json.dump(pal, open(os.path.join(carpeta, n + ".palabras.json"), "w", encoding="utf-8"), ensure_ascii=False)
    informe[n] = {"segundos": round(len(x) / 16000, 1), "diferencias": [[op, " ".join(p), " ".join(q)] for op, p, q in d]}
    print(n, len(d), "diferencias", flush=True)
json.dump(informe, open(os.path.join(carpeta, sid + (f"_t{solo}" if solo else "") + ".informe.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
