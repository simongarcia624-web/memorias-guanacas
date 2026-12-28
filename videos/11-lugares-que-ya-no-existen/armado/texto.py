import re,json
V='videos/11-lugares-que-ya-no-existen/'
g=open(V+'guion.md',encoding='utf-8').read()
g=g[g.index('## Intro'):]
# (id, titulo de placa o None, primera linea)
S=[('00_intro',None,'Había más de veinte'),('01_teleferico','Teleférico de San Jacinto','El viaje empezaba'),('02_zoo','El Zoológico Nacional','Ahí abajo, en el mismo'),
('03_quinta',None,'Del zoológico, el bus'),('03_tapa','La Tapachulteca','Al primero le decían'),('03_milagrosa','La Nueva Milagrosa','En esa misma avenida'),
('04_kismet','Kismet','Cerca de ahí'),('04_disco','Discoalmacén','Y para el lado'),('05_arena','La Arena Metropolitana','En los sesenta, el sábado'),
('05_dario','El cine Darío','El que prefería'),('06_ruben','El edificio Rubén Darío','Todo eso quedaba'),('07_autopista','La Autopista','La ciudad, mientras'),
('07_sears','El Sears de Metrocentro','En el mismo bulevar'),('07_rancho','Rancho Alegre','Y al cruzar'),('08_caribe','El cine Caribe','Siguiendo para arriba'),
('08_plaza','Plaza Alegre','Y más arriba'),('09_tren','El tren','Al final del domingo'),('09_ilopango','El aeropuerto de Ilopango','Pero hubo otra despedida'),
('10_subida','Teleférico de San Jacinto','Y ahora sí'),('11_cierre',None,'Los edificios se cayeron')]
g=re.sub(r'^## .*$','',g,flags=re.M); g=re.sub(r'\[(SUENA|R.TULO|PLACA)[^\]]*\]','',g)
ps=[re.sub(r'\s+',' ',p).strip() for p in g.split('\n\n')]; ps=[p for p in ps if p]
idx=[next(i for i,p in enumerate(ps) if p.startswith(s[2])) for s in S]+[len(ps)]
assert idx==sorted(idx) and idx[0]==0,idx
VOZ=[('Sears','Sirs'),('Paul Boet','Pol Boet'),('Thunderbird','Tánderberd'),('Tony Jackson','Toni Yákson'),('Disneyland','Disneilán'),('Boeing 707','Bóing setecientos siete'),('Pan American','Pan Américan'),('pick-up','picap'),('Skandia','Escandia')]
sec=[]
for k,(i,t,_) in enumerate(S):
    x='\n\n'.join(ps[idx[k]:idx[k+1]]); d={'id':i}
    if t: d['numero']='';d['titulo']=t
    d['texto']=x; y=x
    for a,b in VOZ: y=y.replace(a,b)
    if i=='00_intro': y='Mirá, te voy a contar una cosa de aquellos tiempos, de cuando éramos cipotes.\n\n'+y
    if y!=x: d['texto_voz']=y
    d['tomas']=[]; sec.append(d)
base=json.load(open('videos/10-ricos-70-80/video.json'))
est=base['voz']['estilo'].replace('cómo se vivía en El Salvador en los setenta y los ochenta','cómo eran los lugares de San Salvador donde pasó su niñez y su juventud')
v={'id':'11-lugares-que-ya-no-existen','titulo':'EL SALVADOR: lugares que ya no existen','voz':{'nombre':'Iapetus','estilo':est},'prueba':['00_intro','01_teleferico'],'secciones':sec}
if __name__=='__main__':
    json.dump(v,open(V+'video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(est); print([(s['id'],len(s['texto'].split())) for s in sec]); print(sum(len(s['texto'].split()) for s in sec))
    print([s['id'] for s in sec if '[' in s['texto'] or ']' in s['texto']])
