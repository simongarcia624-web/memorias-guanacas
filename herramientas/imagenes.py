# Genera las imágenes de un video con Gemini en Vertex (16:9, 2K). Prompt = prefijo del tipo (motor/estilo.py) + prompt de la toma.
# Pedido: {"tipo":"imagenes","video":"<id>","nombres":[...opcional...],"rehacer":[...opcional...]}
# También sirve para miniaturas: {"tipo":"imagenes","video":"<id>","extra":[{"nombre","tipo","prompt"}]}
# Salida: medios/<id>/imagenes/<nombre>.jpg. Nunca rehace una existente salvo que esté en "rehacer".
import os, io, time, base64
import requests
from PIL import Image
from comun import video, medios, cabeceras, log, pedido, PROYECTO
from motor.estilo import PREFIJO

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


p = pedido(); vid = p["video"]; v = video(vid); carpeta = medios(vid, "imagenes")
tomas = {}
for s in v["secciones"]:
    for t in s["tomas"]:
        if t["tipo"] in ("C", "E", "H") and t.get("prompt"): tomas.setdefault(t["img"], t)
for t in p.get("extra", []): tomas[t["nombre"]] = dict(img=t["nombre"], tipo=t["tipo"], prompt=t["prompt"], **({"prefijo": t["prefijo"]} if t.get("prefijo") else {}))
nombres = p.get("nombres") or list(tomas)
rehacer = set(p.get("rehacer", []))
# En paralelo (IMG_PARALELO a la vez); ante el límite por minuto (429) generar() espera y reintenta.
from concurrent.futures import ThreadPoolExecutor


def hacer(n):
    try: _hacer(n)
    except Exception as e: log(vid, 'ERROR', repr(e)[:200])


def _hacer(n):
    ruta = os.path.join(carpeta, n + ".jpg")
    if os.path.exists(ruta) and n not in rehacer: return
    t = tomas[n]
    datos, m = generar(PREFIJO[t.get("prefijo", t["tipo"])] + "\n\n" + t["prompt"])
    if not datos: log(vid, "FALLO imagen", n); return
    Image.open(io.BytesIO(datos)).convert("RGB").save(ruta, quality=93); log(vid, "imagen", n, m)


with ThreadPoolExecutor(max_workers=int(os.environ.get("IMG_PARALELO", "4"))) as ex:
    for f in [ex.submit(hacer, n) for n in nombres + [x for x in rehacer if x not in nombres]]: f.result()
