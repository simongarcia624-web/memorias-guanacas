import re,json
V='videos/12-nacio-el-mismo-anio-que-vos/'
g=open(V+'guion.md',encoding='utf-8').read(); g=g[g.index('## Intro'):]
TIT={m[0]:m[1].strip() for m in re.findall(r'\[PLACA: (\d{4}) · ([^\]]+)\]',g)}
VOZ=[("Hardee's",'Járdis'),('Biggest','Bíguest'),('Mike Mike','Maik Maik'),('Los Lovers','Los Lóvers'),('Mister Pizza','Míster Pitsa'),('Pizza Boom','Pitsa Bum'),('pizzería','pitsería'),('pizza','pitsa'),('Pan American','Pan Américan'),('Foremost','Fórmost'),('Pablo Casals','Pablo Casáls'),('Matt Helm','Mat Jelm'),('James Bond','Yeims Bond'),('Llort','Yort'),('Long Beach','Long Bich'),('Facebook','Féisbuk'),('Charlaix','Charlé')]
sec=[]
for b in re.split(r'^## ',g,flags=re.M)[1:]:
    h,x=b.split('\n',1); h=h.strip(); x=re.sub(r'\[(SUENA|R.TULO|PLACA)[^\n]*?\](?=\s|$)','',x)
    x='\n\n'.join(re.sub(r'\s+',' ',p).strip() for p in x.split('\n\n') if p.strip()); assert '[' not in x and ']' not in x,(h,x)
    d={'id':{'Intro':'00_intro','Cierre':'99_cierre'}.get(h,'a'+h)}
    if h in TIT: d['numero']=h; d['titulo']=TIT[h]
    d['texto']=x; y=x
    for a,c in VOZ: y=y.replace(a,c)
    if h=='Intro': y='Mirá, te voy a contar una cosa de aquellos tiempos, de cuando éramos cipotes.\n\n'+y
    if y!=x: d['texto_voz']=y
    d['tomas']=[]; sec.append(d)
base=json.load(open('videos/11-lugares-que-ya-no-existen/video.json'))
est=base['voz']['estilo'].replace('cómo eran los lugares de San Salvador donde pasó su niñez y su juventud','las cosas de El Salvador que nacieron el mismo año que cada quien')
v={'id':V.split('/')[1],'titulo':'EL SALVADOR: esto nació el mismo año que vos','voz':{'nombre':'Iapetus','estilo':est},'prueba':['00_intro','a1957'],'secciones':sec}
if __name__=='__main__':
    json.dump(v,open(V+'video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(est)
    print([(s['id'],s.get('titulo'),len(s['texto'].split())) for s in sec])
