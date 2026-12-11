# Anima imágenes ya generadas con Veo (Vertex): tomas con "animar": true en video.json.
# Pedido: {"tipo":"animar","video":"<id>","nombres":[...opcional...],"segundos":6}
# Salida: medios/<id>/animadas/<img>.mp4 (sin audio, 1080p). Nunca rehace una existente.
import os, time, base64
import requests
from concurrent.futures import ThreadPoolExecutor
from comun import video, medios, cabeceras, log, pedido, PROYECTO

LOC = "us-central1"; MODELOS = ["veo-3.1-fast-generate-001", "veo-3.0-fast-generate-001"]
def url(m, acc): return f"https://{LOC}-aiplatform.googleapis.com/v1/projects/{PROYECTO}/locations/{LOC}/publishers/google/models/{m}:{acc}"


def animar(img, prompt, seg):
    b = base64.b64encode(open(img, "rb").read()).decode()
    cuerpo = {"instances": [{"prompt": prompt, "image": {"bytesBase64Encoded": b, "mimeType": "image/jpeg"}}],
              "parameters": {"aspectRatio": "16:9", "durationSeconds": seg, "generateAudio": False, "resolution": "1080p",
                             "sampleCount": 1, "personGeneration": "allow_all"}}
    for m in MODELOS:
        for intento in range(3):
            r = requests.post(url(m, "predictLongRunning"), headers=cabeceras(), json=cuerpo, timeout=120)
            if r.status_code == 429: time.sleep(40); continue
            if r.status_code != 200: print("  ", m, r.status_code, r.text[:200], flush=True); break
            op = r.json()["name"]
            for _ in range(60):
                time.sleep(10)
                q = requests.post(url(m, "fetchPredictOperation"), headers=cabeceras(), json={"operationName": op}, timeout=60).json()
                if q.get("done"):
                    vs = q.get("response", {}).get("videos", [])
                    if vs and vs[0].get("bytesBase64Encoded"): return base64.b64decode(vs[0]["bytesBase64Encoded"]), m
                    print("  sin video", str(q)[-200:], flush=True); break
            break
    return None, None


p = pedido(); vid = p["video"]; v = video(vid)
imgs = medios(vid, "imagenes"); out = medios(vid, "animadas")
tomas = {t["img"]: t for s in v["secciones"] for t in s["tomas"] if t.get("animar")}
nombres = p.get("nombres") or list(tomas)
LIM = time.time() + 100 * 60
def uno(n):
    dst = os.path.join(out, n + ".mp4")
    if os.path.exists(dst) or time.time() > LIM: return
    t = tomas[n]; prompt = t.get("prompt_animacion") or "Movimiento sutil y natural de la escena, cámara casi quieta. Sin texto."
    datos, m = animar(os.path.join(imgs, n + ".jpg"), prompt, p.get("segundos", 6))
    if datos: open(dst, "wb").write(datos); log(vid, "animada", n, m)
    else: log(vid, "FALLO animada", n)
with ThreadPoolExecutor(4) as ex: list(ex.map(uno, nombres))
