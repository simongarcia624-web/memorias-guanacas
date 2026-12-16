# Genera una imagen con Gemini en Vertex (16:9, 2K).
import os, io, time, base64
import requests
from comun import cabeceras, PROYECTO

MODELOS = ["gemini-3.1-flash-image", "gemini-3-pro-image", "gemini-3.1-flash-image"]


def generar(prompt):
    cuerpo = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
              "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "16:9", "imageSize": "2K"}}}
    for m in MODELOS:
        url = f"https://aiplatform.googleapis.com/v1/projects/{PROYECTO}/locations/global/publishers/google/models/{m}:generateContent"
        for intento in range(3):
            r = requests.post(url, headers=cabeceras(), json=cuerpo, timeout=240)
            if r.status_code == 200:
                for c in r.json().get("candidates", []):
                    for part in c.get("content", {}).get("parts", []):
                        if "inlineData" in part: return base64.b64decode(part["inlineData"]["data"]), m
                break
            if r.status_code == 429: time.sleep(15 * (intento + 1)); continue   # límite por minuto: esperar y reintentar
            print("  ", m, r.status_code, r.text[:200], flush=True); break
    return None, None
