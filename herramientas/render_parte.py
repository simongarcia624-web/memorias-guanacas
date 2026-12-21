# Renderiza una parte del video. Uso: python render_parte.py <video> <i> <desde> <hasta> [render|prueba]
import os, sys, json
from comun import medios
from motor.render import render
vid, i, a, b = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
carpeta = sys.argv[5] if len(sys.argv) > 5 else "render"
d = json.load(open(os.path.join(medios(vid, carpeta), "plan.json")))
render(d["plan"], medios(vid), f"parte_{i:02d}.mp4", d["total"], desde=a, hasta=b, crf=18, maxrate="12000k")  # ~1,5 GB por 20 min: entra en un solo archivo del Release (límite 2 GB)
