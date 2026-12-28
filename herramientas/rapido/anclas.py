# Prueba las anclas de cada toma de voz. Uso: anclas.py <id> <carpeta voz> [secciones]
import sys,json,os; sys.path.insert(0,'.')
VID,M=sys.argv.pop(1),sys.argv.pop(1).rstrip('/')+'/'
from motor.armado import anclar,fin_frase
v=json.load(open('videos/'+VID+'/video.json'))
only=sys.argv[1:]
for s in v['secciones']:
    if only and s['id'] not in only: continue
    for k in (1,2,3,4,5,6):
        p=f"{M}{s['id']}_t{k}.palabras.json"
        if not os.path.exists(p): continue
        pal=json.load(open(p)); i=0; bad=[]
        for t in s['tomas']:
            if t.get('frase'):
                try: _,i=anclar(pal,t['frase'],i)
                except ValueError: bad.append(t['frase'])
        j=0
        for so in s.get('sonidos',[]):
            if so.get('al_inicio'): continue
            try: _,j=fin_frase(pal,so['despues'],j)
            except ValueError: bad.append('SON '+so['despues'])
        print(s['id'],k,round(pal[-1]['b'],1),'OK' if not bad else bad)
