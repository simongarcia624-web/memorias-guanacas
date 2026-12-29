# Calcula los capítulos con los tiempos reales: python3 capitulos.py <carpeta medios del video>
import sys, json; sys.path.insert(0, '.')
from motor.armado import armar
D = 'videos/13-cuanto-te-acordas/'; v = json.load(open(D + 'video.json')); el = json.load(open(D + 'voz_elegida.json')); t = 0
for s in v['secciones']:
    d = armar(dict(v, secciones=[s]), el, sys.argv[1])[2]; print(f"{int(t)//60:02d}:{int(t)%60:02d} {s['id']}"); t += d
print(round(t, 1))
