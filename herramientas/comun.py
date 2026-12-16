# Utilidades compartidas por las herramientas que corren en GitHub Actions.
import os, sys, json, time, threading
import requests, google.auth, google.auth.exceptions
from google.auth.transport.requests import Request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
PROYECTO = os.environ.get("GOOGLE_PROJECT", "striped-antler-514119-v0")


def video(vid):
    return json.load(open(os.path.join(RAIZ, "videos", vid, "video.json"), encoding="utf-8"))


def medios(vid, *sub):
    """Carpeta de medios del video (rama 'medios', clonada en ./medios/<id>/)."""
    p = os.path.join(RAIZ, "medios", vid, *sub); os.makedirs(p, exist_ok=True); return p


_cred, _candado = [None], threading.Lock()
def cabeceras(renovar=False):
    """Permiso de Google. Con candado: varios pedidos a la vez esperan a que el permiso esté listo."""
    with _candado:
        if _cred[0] is None:
            _cred[0], _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
        if renovar or not _cred[0].valid or not _cred[0].token:
            for i in range(5):
                try: _cred[0].refresh(Request()); break
                except google.auth.exceptions.TransportError:
                    if i == 4: raise
                    time.sleep(4 * (i + 1))
        return {"Authorization": "Bearer " + _cred[0].token, "x-goog-user-project": PROYECTO, "Content-Type": "application/json"}


def log(vid, *a):
    linea = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(linea, flush=True)
    open(os.path.join(medios(vid), "registro_" + os.environ.get("GITHUB_WORKFLOW", "local").replace(" ", "_") + ".log"), "a", encoding="utf-8").write(linea + "\n")


def pedido():
    """El pedido que disparó el proceso: ruta en la variable PEDIDO."""
    return json.load(open(os.path.join(RAIZ, os.environ["PEDIDO"]), encoding="utf-8"))
