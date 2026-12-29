# Elige por sección la mejor toma: menos diferencias con el guion (sin números ni acentos) y todas las anclas presentes. Uso: elegir.py <carpeta voz>
import sys,json,os,difflib; sys.path.insert(0,'.')
from motor.armado import anclar,fin_frase,norm
V='videos/12-nacio-el-mismo-anio-que-vos/'; M=sys.argv[1].rstrip('/')+'/'; v=json.load(open(V+'video.json')); el={}
for s in v['secciones']:
    R=[]
    for k in range(1,10):
        p=f"{M}{s['id']}_t{k}.palabras.json"
        if not os.path.exists(p): continue
        pal=json.load(open(p)); a=norm(' '.join(x['w'] for x in pal)); b=norm(s['texto'])
        if s['id']=='00_intro': i=next((n for n in range(len(a)) if a[n:n+2]==['hay','una']),0); a=a[i:]
        dif=[]
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if op!='equal' and difflib.SequenceMatcher(None,''.join(a[i1:i2]),''.join(b[j1:j2])).ratio()<.6: dif.append((' '.join(a[i1:i2]),' '.join(b[j1:j2])))
        i=0;bad=[]
        for t in s['tomas']:
            if t.get('frase'):
                try:_,i=anclar(pal,t['frase'],i)
                except ValueError: bad.append(t['frase'])
        j=0
        for o in s.get('sonidos',[]):
            try:_,j=fin_frase(pal,o['despues'],j)
            except ValueError: bad.append('SON '+o['despues'])
        R.append((len(bad)*3+len(dif),k,bad,dif,round(pal[-1]['b'],1)))
    if not R: print(s['id'],'SIN VOZ'); continue
    R.sort(); r=R[0]; el[s['id']]={'toma':r[1],**({'recorte':'Hay una panadería'} if s['id']=='00_intro' else {})}
    print(s['id'],'t',r[1],r[4],'s anclas mal:',r[2],'dif:',r[3])
json.dump(el,open(V+'voz_elegida.json','w'),ensure_ascii=False)
