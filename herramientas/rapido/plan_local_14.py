import sys,json,re; sys.path[:0]=['.','herramientas']
from motor.armado import armar
v=json.load(open('videos/14-nombres-de-los-pueblos/video.json')); el=json.load(open('videos/14-nombres-de-los-pueblos/voz_elegida.json'))
plan,audio,total,pal=armar(v,el,'/home/claude/v'); print('total',total/60)
json.dump(dict(plan=plan,pal=pal,total=total),open('/tmp/plan.json','w'),ensure_ascii=False)
for d in plan:
    if d['t1']-d['t0']>7.2 or d['t1']-d['t0']<1: print('dur',round(d['t0'],1),round(d['t1']-d['t0'],1),d.get('clip') or d.get('img') or d.get('placa'))
for k in ('p03','p02','p01','p11','p09'): print(k,' '.join(w[0] for w in pal[k])[:600])
