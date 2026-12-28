# detecta franjas negras verticales/horizontales y cortes internos raros dentro de una toma. Uso: franjas.py video plan.json
import cv2,sys,json,numpy as np
plan=json.load(open(sys.argv[2])); plan=plan.get('plan',plan) if isinstance(plan,dict) else plan
c=cv2.VideoCapture(sys.argv[1]); fps=c.get(5); out=[]; cortes=[]; prev=None; i=0
def toma(t):
    a=[p for p in plan if p['t0']-p.get('fade',.5)<=t<p['t1']]; return a[-1] if a else {}
while True:
    ok,f=c.read()
    if not ok: break
    t=i/fps; p=toma(t); g=cv2.cvtColor(cv2.resize(f,(214,120),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float)
    if p and not p.get('marco') and 'placa' not in p and t>1:
        col=(g[8:112].max(0)<26); fil=(g[:,10:204].max(1)<26)
        if (col.sum()>12 or fil.sum()>8) and g.mean()>25: out.append((round(t,1),p.get('clip',p.get('img'))))
        if prev is not None and p.get('tipo')=='A' and p['t0']+.1<t<p['t1']-p.get('fade',.5):
            d=np.abs(g-prev).mean()
            if d>28: cortes.append((round(t,1),p.get('clip'),int(d),round(t-p['t0'],1),round(p['t1']-t,1)))
    prev=g; i+=1
u=[];
for x in out:
    if not u or x[0]-u[-1][1]>.4 or x[1]!=u[-1][2]: u.append([x[0],x[0],x[1]])
    u[-1][1]=x[0]
print('franjas',u); print('cortes internos',cortes)
