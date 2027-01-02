# Cambia tramos de un video final sin volver a renderizarlo entero. Uso: parchar.py <final.mp4> <carpeta parche> <salida.mp4>
# La carpeta trae parche.json {"rg": [[desde, hasta], …]} (tiempos de cuadros clave del final) y p_0.mp4, p_1.mp4… (mismo códec, sin audio).
import sys, json, glob, os, shutil, subprocess
fin, d, sal = sys.argv[1:4]; rg = json.load(open(d + '/parche.json'))['rg']
t = sorted({x for r in rg for x in r}); shutil.rmtree('tramos', ignore_errors=True); os.makedirs('tramos')
R = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
R('-i', fin, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_times', ','.join(f'{x - .01:.4f}' for x in t), '-reset_timestamps', '1', 'tramos/s_%02d.mp4')
segs = sorted(glob.glob('tramos/s_*.mp4')); assert len(segs) == len(t) + 1, (len(segs), len(t))
for i, (a, b) in enumerate(rg): segs[t.index(a) + 1] = f'{d}/p_{i}.mp4'
open('lista.txt', 'w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
R('-f', 'concat', '-safe', '0', '-i', 'lista.txt', '-i', fin, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', sal)
n = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
assert n(fin) == n(sal), (n(fin), n(sal)); print('ok', n(sal))
