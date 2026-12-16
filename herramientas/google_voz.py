# Pide la voz a Gemini TTS (crédito de Google Cloud).
import os, json, time, base64, wave
import numpy as np, requests
from comun import cabeceras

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
            if r.status_code == 401 and i < 2: cabeceras(renovar=True); continue
            if r.status_code in (400, 401, 403, 404): raise RuntimeError(r.text[:400])
            print("  Google", r.status_code, r.text[:200], flush=True)
        except (requests.RequestException, ValueError, KeyError) as e: print("  conexión:", str(e)[:200], flush=True)
        time.sleep(8 * (i + 1))
    return None


def cortada(x):
    n = int(0.1 * SR)
    return len(x) < n * 10 or np.sqrt(np.mean(x[-n:] ** 2)) > 0.1 * np.sqrt(np.mean(x ** 2))
