# Genera una imagen con Gemini en Vertex (16:9, 2K).
import os, io, time, base64
import requests
from comun import cabeceras, PROYECTO

ESPERA = 12
MODELOS = ["gemini-3.1-flash-image", "gemini-3-pro-image", "gemini-3.1-flash-image"]


def generar(prompt):
    cuerpo = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
              "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "16:9", "imageSize": "2K"}}}
    for m in MODELOS:
        url = f"https://aiplatform.googleapis.com/v1/projects/{PROYECTO}/locations/global/publishers/google/models/{m}:generateContent"
        for intento in range(5):
            try:
                r = requests.post(url, headers=cabeceras(), json=cuerpo, timeout=240)
                if r.status_code == 200:
                    for c in r.json().get("candidates") or []:
                        for part in (c.get("content") or {}).get("parts") or []:
                            if "inlineData" in part: return base64.b64decode(part["inlineData"]["data"]), m
                    continue                                                    # respondió sin imagen: pedir de nuevo
                if r.status_code == 401: cabeceras(renovar=True); continue
                if r.status_code not in (408, 429) and r.status_code < 500:
                    print("  ", m, r.status_code, r.text[:200], flush=True); break
            except (requests.RequestException, ValueError) as e: print("   conexión:", str(e)[:150], flush=True)
            time.sleep(ESPERA * (intento + 1))                                  # límite por minuto o corte: esperar y reintentar
    return None, None
