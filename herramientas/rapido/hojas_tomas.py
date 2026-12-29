# Hoja de TODAS las tomas ya montadas (dos cuadros por clip), antes de renderizar. Uso: hojas_tomas.py <id> <carpeta medios del video> <voz_elegida.json> <salida> [secciones]
import sys,json,os; sys.path.insert(0,'.')
VID,M=sys.argv.pop(1),sys.argv.pop(1)
import cv2,numpy as np
from motor.armado import armar
from motor.render import crear_toma,Lienzo,placa,grado,fuente
from motor import quiz
RA='videos/'+VID+'/'
v=json.load(open(RA+'video.json')); el=json.load(open(sys.argv[1])); ids=sys.argv[3:]
v['secciones']=[s for s in v['secciones'] if not ids or s['id'] in ids]
plan,au,tot,pal=armar(v,el,M)
print('total',round(tot,1)); ar=sum(p['t1']-p['t0'] for p in plan if p['tipo'] in 'AF'); print('archivo %',round(100*ar/tot))
L=Lienzo(1920,1080); ims=[]
for p in plan:
    d=p['t1']-p['t0']
    try:
        for q in ((.15,.85) if p['tipo']=='A' and not p.get('marco') else (.6,)):
            c=crear_toma(p,M,L); f=c.frame(max(.7,d*q) if q>.3 else d*q,d)
            if 'placa' in p: f=placa(L,*p['placa'],f,2,d)
            if p.get('quiz'): f=quiz.dibujar(L,fuente,f,p,d*q,p['t0']+max(.7,d*q))
            f=(np.clip(f,0,1)*255).astype(np.uint8); f=cv2.resize(f,(384,216),interpolation=cv2.INTER_AREA)
            cv2.putText(f,f"{p['t0']:.1f} {p.get('clip',p.get('img'))} {d:.1f}s",(4,16),0,.45,(0,0,0),3); cv2.putText(f,f"{p['t0']:.1f} {p.get('clip',p.get('img'))} {d:.1f}s",(4,16),0,.45,(0,255,255),1); ims.append(f)
    except FileNotFoundError: print('falta',p['img'])
while len(ims)%5: ims.append(np.zeros((216,384,3),np.uint8))
for n in range(0,len(ims),50):
    b=ims[n:n+50]; cv2.imwrite(f'{sys.argv[2]}_{n//50}.jpg',np.vstack([np.hstack(b[i:i+5]) for i in range(0,len(b),5)]),[1,85])
