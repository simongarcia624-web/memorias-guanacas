# probar.py <sec> <toma>
import sys,json,os,subprocess
R='/home/claude/memorias-guanacas'; os.chdir(R); sys.path.insert(0,R)
sec,tm=sys.argv[1],int(sys.argv[2]); V='videos/14-nombres-de-los-pueblos/'; M='/home/claude/v'
g={'__name__':'x'}; exec(open(V+'armado/tomas.py').read(),g); exec(open(f'/home/claude/tomas/{sec}.py').read(),g)
from motor.armado import anclar
v=json.load(open(V+'video.json')); s=next(x for x in v['secciones'] if x['id']==sec); s['tomas']=g['T'][sec]; s['sonidos']=g['S'].get(sec,[])
if sec in g['P']: s['placa_img']=g['P'][sec]
pal=json.load(open(f'{M}/voz/{sec}_t{tm}.palabras.json')); i=0; an=None; ok=[]
def hay(n): return any(os.path.exists(f'{M}/{d}/{n}{e}') for d,e in(('archivo','.jpg'),('archivo','.mp4'),('imagenes','.jpg')))
for t in s['tomas']:
    n=t.get('clip') or t.get('img')
    try: x,i=anclar(pal,t['frase'],i)
    except Exception: print('ANCLA MAL',t.get('frase'),n); continue
    if an is not None and x-an<1.4: print(f'MUY CERCA ({x-an:.1f}s)',t['frase'],n)
    if an is not None and x-an>6.5: print(f'MUY LARGA la anterior a',t['frase'],f'{x-an:.1f}s')
    an=x
    if not hay(n):
        print('NO ESTÁ',n); t=dict(tipo='E',img='i_parada',frase=t['frase'],mov='lento',rotulo='FALTA '+n)
    ok.append(t)
s['tomas']=ok
import tempfile,shutil
d=tempfile.mkdtemp(dir=R+'/videos',prefix='zz_'); json.dump(v,open(d+'/video.json','w'),ensure_ascii=False); json.dump({sec:{'toma':tm}},open(d+'/el.json','w'))
if os.path.exists(V+'fuentes_usadas.md'): pass
try: subprocess.run([sys.executable,'herramientas/rapido/hojas_tomas.py',os.path.basename(d),M,d+'/el.json',f'/tmp/h/s_{sec}',sec])
finally: shutil.rmtree(d)
