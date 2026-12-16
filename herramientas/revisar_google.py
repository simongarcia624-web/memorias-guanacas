# Comprueba que esta PC tenga permiso para usar la voz y las imágenes de Google. Sale con 0 si todo está bien. No gasta crédito.
import sys, requests
from comun import cabeceras
try:
    r = requests.get("https://texttospeech.googleapis.com/v1/voices?languageCode=es-US", headers=cabeceras(), timeout=30)
    if r.status_code == 200: print("Google: listo"); sys.exit(0)
    print("Google respondió", r.status_code, r.text[:300])
except requests.RequestException as e: print("Sin conexión con Google:", e)
except Exception as e: print("Todavía no entraste a Google." if "credentials" in str(e).lower() else f"Google: {e}")
sys.exit(1)
