# Genera la voz de las secciones de un video con Gemini TTS (crédito de Google Cloud).
# Pedido: {"tipo":"voz","video":"<id>","secciones":[...opcional...],"tomas":3}
# Salida: medios/<id>/voz/<seccion>_t<k>.wav (24 kHz). Nunca sobrescribe una toma existente.
import os, json, time, base64, wave
import numpy as np, requests
from comun import video, medios, cabeceras, log, pedido, RAIZ

URL = "https://texttospeech.googleapis.com/v1/text:synthesize"
SR = 24000


def sintetizar(texto, cfg):
    cuerpo = {"input": {"text": texto + " [long pause]", "prompt": cfg["estilo"]},
              "voice": {"languageCode": cfg.get("idioma", "es-US"), "name": cfg["nombre"], "modelName": cfg.get("modelo", "gemini-2.5-pro-tts")},
              "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": SR}}
    for i in range(6):
        try:
            r = requests.post(URL, headers=cabeceras(), json=cuerpo, timeout=180)
            if r.status_code == 200:
                d = base64.b64decode(r.json()["audioContent"]); d = d[44:] if d[:4] == b"RIFF" else d
                return np.frombuffer(d, np.int16).astype(np.float32) / 32768
            if r.status_code in (400, 401, 403, 404): raise RuntimeError(r.text[:400])
            print("  Google", r.status_code, r.text[:200], flush=True)
        except requests.RequestException as e: print("  conexión:", e, flush=True)
        time.sleep(8 * (i + 1))
    return None


def cortada(x):
    n = int(0.1 * SR)
    return len(x) < n * 10 or np.sqrt(np.mean(x[-n:] ** 2)) > 0.1 * np.sqrt(np.mean(x ** 2))


p = pedido(); vid = p["video"]; v = video(vid); cfg = v["voz"]
if "estilo" not in cfg: cfg["estilo"] = open(os.path.join(RAIZ, "motor", "voz_estilo.txt"), encoding="utf-8").read().strip()
quiero = set(p.get("secciones") or [s["id"] for s in v["secciones"]])
carpeta = medios(vid, "voz")
# En paralelo (VOZ_PARALELO tomas a la vez); el límite por minuto de Google lo absorben los reintentos de sintetizar().
from concurrent.futures import ThreadPoolExecutor


def hacer(sec, k):
    try: _hacer(sec, k)
    except Exception as e: log(vid, 'ERROR', repr(e)[:200])


def _hacer(sec, k):
    ruta = os.path.join(carpeta, f"{sec['id']}_t{k}.wav")
    for intento in range(3):
        x = sintetizar(sec.get("texto_voz", sec["texto"]), cfg)
        if x is not None and not cortada(x): break
        log(vid, sec["id"], "toma descartada (falló o salió cortada)"); x = None
    if x is None: return
    with wave.open(ruta, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    log(vid, sec["id"], f"toma {k}: {len(x) / SR:.1f} s")


trabajos = [(sec, k) for sec in v["secciones"] if sec["id"] in quiero for k in range(1, p.get("tomas", 3) + 1)
            if not os.path.exists(os.path.join(carpeta, f"{sec['id']}_t{k}.wav"))]
with ThreadPoolExecutor(max_workers=int(os.environ.get("VOZ_PARALELO", "6"))) as ex:
    for f in [ex.submit(hacer, s, k) for s, k in trabajos]: f.result()
