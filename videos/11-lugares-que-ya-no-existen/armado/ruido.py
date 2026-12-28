# detecta estática/negro/blanco/ícono: energía de alta frecuencia por cuadro
import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]); f=c.get(5); i=0; out=[]
while True:
    ok,a=c.read()
    if not ok: break
    if i%5==0:
        g=cv2.cvtColor(cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
        v=np.abs(g[2:]-g[:-2]).mean(); h=np.abs(g[:,2:]-g[:,:-2]).mean()
        if v>1.7*h+4 or g.mean()<14 or g.mean()>235: out.append((round(i/f,1),round(float(v)),round(float(h)),round(float(g.mean()))))
    i+=1
print(out)
