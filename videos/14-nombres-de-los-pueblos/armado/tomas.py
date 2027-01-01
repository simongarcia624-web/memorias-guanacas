import json
V='videos/14-nombres-de-los-pueblos/'
UCA=[0,0.14,0.86,1]; SM=[0.10,0.05,0.90,0.85]
REC={'c20_cojute_2004_a':UCA,'c20_cojute_2004_b':UCA,'c19_olocuilta_2004':UCA,'g_1946_coatepeque':[0,0.1,1,0.85],'bus80_usulutan':[0.02,0.2,0.82,1],'bus80_techo':[0.14,0.05,0.86,0.77],'h70_mercado':[0.03, 0.14, 0.97, 0.84],'g4_70s_fiesta_mercado':[0.03, 0.14, 0.97, 0.84],'la80_calle':[0, 0.1, 1, 0.85],'la80_caminan':[0, 0, 1, 0.75],'ap_bus_tecla':[0, 0.05, 1, 0.8],'v_sonrisa':[0, 0, 1, 0.75]}
def A(c,d,f=None,r=None,**k):
    t=dict(tipo='A',clip=c,frase=f,desde=d)
    if c in REC: t['recorte']=REC[c]
    if r: t['rotulo']=r
    t.update(k); return t
def M(c,f=None,r=None,**k): return A('v_'+c,0,f,r,marco=True,**k)
def F(i,f=None,m='push',r=None,**k):
    t=dict(tipo='F',img=i,frase=f,mov=m)
    if r: t['rotulo']=r
    t.update(k); return t
def E(i,f=None,m='push',**k): return dict(dict(tipo='E',img=i,frase=f,mov=m),**k)
T,S,P={},{},{}
def SO(sec,despues,clip,desde,dur,rot,**k): S.setdefault(sec,[]).append(dict(despues=despues,clip=clip,desde=desde,dur=dur,rotulo=rot,**k))
T['00_intro']=[E('i_parada',None),A('la80_calle',10.5,'en Los Ángeles','Los Ángeles, años 80'),E('i_parada2','sale esa pregunta'),A('c20_cojute_2004_b',8.3,'Yo, de Cojutepeque'),F('f_nejapa_07','Yo, de Nejapa','lento','Nejapa'),A('la80_caminan',1.7,'Toda la vida'),E('i_nieto','Y el día','lento'),E('i_nieto','uno se queda','push',z=[1.3,1.4],c0=[0.33,0.4],c1=[0.33,0.4]),F('f_nejapa_03','Uno de esos','push','Lava del volcán de San Salvador, 1917'),E('i_maria','Otro pueblo se'),E('i_decreto','Y a otro'),A('ap_bus_tecla',6.8,'y la gente'),A('bus80_usulutan',3.2,'Vamos a pasar'),A('bus80_techo',16.4,'Y en el'),A('h70_mercado',10.6,'bien cortas'),A('g4_70s_fiesta_mercado',74,'Con esas tres'),A('v_sonrisa',0.5,'Tal vez')]
P['p20']='f_cojutepeque_01'
SO('p20','Cojutepeque','c20_adentro_cancion',49.45,4.95,'"Adentro Cojutepeque", Paquito Palaviccini, 1942',video='c20_cojute_2004_a',video_desde=13.6,recorte=UCA)
T['p20']=[E('i_baile','Eso lo has'),A('c20_cojute_2004_b',67.5,'Pero según','Cojutepeque, 2004'),M('f_cojutepeque_07','antes de ser','Paquito Palaviccini'),F('f_cojutepeque_12','fue un grito','push'),M('f_cojutepeque_15','Era 1856','Nicaragua, mapa de 1856'),F('f_cojutepeque_08c','Un estadounidense','push','William Walker'),F('f_cojutepeque_10','había llegado con','der','Las tropas de Walker en Granada, Nicaragua, 1856'),E('i_techos','Los soldados de'),E('i_tejas','quitaron las tejas','lento'),E('i_hueco','y por los','push',rotulo='Según Jorge B. Laínez, 1984'),A('c20_cojute_2004_b',72,'Lo que quiere'),A('c20_cojute_2004_b',61.2,'Que si pavas',recorte=[0.22,0.23,0.99,1]),E('i_coyote','que si coyotes','push',z=[1.3,1.4],c0=[0.46,0.5],c1=[0.46,0.5]),A('c20_cojute_2004_b',12,'Pero en una'),F('f_cojutepeque_04','es un cerro','lento'),A('c20_cojute_2004_b',7,'Tepeque cerro',pieza=['Cojutepeque','tepeque','cerro']),F('f_cojutepeque_19','Quezaltepeque','lento',pieza=['Quezaltepeque','tepeque','','cerro de quetzales']),A('g_1946_coatepeque',35,'Coatepeque','Lago de Coatepeque, 1946',pieza=['Coatepeque','tepeque','','cerro de culebras']),E('i_caracoles','Texistepeque','push',pieza=['Texistepeque','tepeque','','cerro de caracoles'])]
_REC=dict(REC)   # cada sección parte de los mismos recortes
import glob as _g
for _f in sorted(_g.glob(V+'armado/secciones/*.py')):
    REC.clear(); REC.update(_REC); exec(open(_f).read())
REC.clear(); REC.update(_REC)
if __name__=='__main__':
    v=json.load(open(V+'video.json'))
    for s in v['secciones']:
        s['tomas']=T.get(s['id'],[]); s['sonidos']=S.get(s['id'],[])
        if s['id'] in P: s['placa_img']=P[s['id']]
    json.dump(v,open(V+'video.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print({k:len(x) for k,x in T.items()})
