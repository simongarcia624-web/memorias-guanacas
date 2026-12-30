import re,json,os
V='videos/14-nombres-de-los-pueblos/'
g=open(V+'guion.md',encoding='utf-8').read(); g=g[g.index('## Intro'):]
NUM={'veinte':20,'diecinueve':19,'dieciocho':18,'diecisiete':17,'dieciséis':16,'quince':15,'catorce':14,'trece':13,'doce':12,'once':11,'diez':10,'nueve':9,'ocho':8,'siete':7,'seis':6,'cinco':5,'cuatro':4,'tres':3,'dos':2,'uno':1}
VOZ=[('William Walker','Wíliam Wóker'),('Guinness','Guines'),('National Geographic','Náshonal Yeográfic'),('William Dampier','Wíliam Dámpier'),('un tal Davis','un tal Déivis'),('Centzon','Séntson'),('Sihuat. Mujer','Síwat. Mujer'),('Sihuatehuacán','Siwatewacán'),("you're from Salvador",'yur from Sálvador'),('Izal, co.','Izal... co.')]
sec=[]
for b in re.split(r'^## ',g,flags=re.M)[1:]:
    h,x=b.split('\n',1); h=h.strip()
    x=re.sub(r'\[(SUENA|RÓTULO|PIEZA)[^\n]*?\](?=\s|$)','',x)
    x='\n\n'.join(re.sub(r'\s+',' ',p).strip() for p in x.split('\n\n') if p.strip()); assert '[' not in x and ']' not in x,(h,x)
    if h in('Intro','Cierre'): d={'id':{'Intro':'00_intro','Cierre':'99_cierre'}[h]}
    else:
        m=re.match(r'Número (\S+): (.+)',h); n=NUM[m[1]]; d={'id':'p%02d'%n,'numero':str(n),'titulo':m[2]}
    d['texto']=x; y=x
    for a,c in VOZ: y=y.replace(a,c)
    if h=='Intro': y='Mirá, te voy a contar una cosa de aquellos tiempos, de cuando éramos cipotes.\n\n'+y
    if y!=x: d['texto_voz']=y
    d['tomas']=[]; sec.append(d)
usadas=json.dumps([s.get('texto_voz','') for s in sec],ensure_ascii=False)
for a,c in VOZ: assert c in usadas,(a,c)
base=json.load(open('videos/12-nacio-el-mismo-anio-que-vos/video.json'))
est=base['voz']['estilo'].replace('las cosas de El Salvador que nacieron el mismo año que cada quien','de dónde salieron los nombres de los pueblos de El Salvador'); assert 'nombres de los pueblos' in est
v={'id':V.split('/')[1],'titulo':'EL SALVADOR: ¿por qué tu pueblo se llama así?','voz':{'nombre':'Iapetus','estilo':est},'prueba':['00_intro','p20'],'secciones':sec}
if __name__=='__main__':
    json.dump(v,open(V+'video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print([(s['id'],s.get('titulo'),len(s['texto'].split())) for s in sec])
