import sys,json; sys.path.insert(0,'/home/claude/memorias-guanacas')
from motor.armado import armar,guardar_audio
from motor.render import render
RA='/home/claude/memorias-guanacas/videos/11-lugares-que-ya-no-existen/'; M='/home/claude/M'
v=json.load(open(RA+'video.json')); v['secciones']=[s for s in v['secciones'] if s['id'] in v['prueba']]
plan,au,tot,pal=armar(v,json.load(open('el.json')),M)
k=sys.argv[1]
if k=='a': guardar_audio(au,'p/a.wav'); print(tot)
else: k=int(k); d=tot/16; import math; render(plan,M,f'p/l_{k:02d}.mp4',tot,round(k*d*30)/30,round((k+1)*d*30)/30,maxrate='12000k')
