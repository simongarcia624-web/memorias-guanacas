from comp import *
from PIL import Image,ImageDraw,ImageFilter
import io,contextlib,json
A='../13-cuanto-te-acordas/archivo/'; T={}
def C(src,box,n,tapas=(),**k):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): comp(src,box,A+n+'.jpg',**k)
    _,x,y,X,Y,e=b.getvalue().split(); x,y,e=int(x),int(y),float(e)
    T[n]=[[round((x+(a-box[0])*e)/1920,4),round((y+(q-box[1])*e)/1080,4),round((x+(c-box[0])*e)/1920,4),round((y+(d-box[1])*e)/1080,4)] for a,q,c,d in tapas]
C('gordo1.png',(636,0,1281,1080),'s_gordo1',[(645,952,1272,1076)]); C('gordo2.png',(532,0,1388,1080),'s_gordo2',[(545,960,1375,1076)])
C('gordo1.png',(645,950,1272,1078),'s_gordo_lot',maxw=1700,cx=960,y=330)
C('telef.png',(432,2,1487,1078),'s_telef'); C('pollitos.png',(245,0,1670,1050),'s_pollitos',[(262,500,1655,893)],cx=1230,maxw=1230)
C('max.png',(567,0,1353,1080),'s_maxell',[(640,18,1290,192),(765,925,1185,983)])
C('pils.png',(262,14,1610,1012),'s_pils',[(668,270,1200,612)],cx=1230,maxw=1230)
C('placa.png',(0,0,1720,745),'s_placa',cx=960,maxw=1800,y=120)
C('c6.png',(134,0,744,436),'s_c6',cx=1230,maxw=1230)
C(A+'p30_cherito_vaca.jpg',(0,0,800,745),'s_cherito',[(404,612,610,678)],cx=1300,maxw=1000)
C('tpx.png',(0,0,1380,1080),'s_tele',cx=1260,alto=900)
im=Image.open('tpx.png'); f=Image.new('RGB',(1920,1080),(2,1,4)); a=im.resize((1150,900)); f.paste(a,(680,30)); m=Image.new('L',(1920,1080),0); ImageDraw.Draw(m).rectangle((720,60,1790,900),fill=255); m=m.filter(ImageFilter.GaussianBlur(22)); g=Image.new('RGB',f.size,(2,1,4)); g.paste(f,(0,0),m); g.save(A+'s_tele.jpg',quality=94)
Image.open('chip.png').convert('RGB').save(A+'s_chip.jpg',quality=94)
Image.open('ilo.png').convert('RGB').crop((165,60,1760,957)).save(A+'s_ilo.jpg',quality=94)
Image.open('tvv.png').convert('RGB').crop((0,100,1436,908)).save(A+'s_tvv.jpg',quality=94)
json.dump(T,open('tapas.json','w')); print(T)
L=['s_gordo_lot','s_maxell','s_pils','s_placa','s_c6','s_cherito','s_tele','s_ilo','s_tvv']
from motor.quiz import tapar
from motor.render import fuente
import numpy as np
S=Image.new('RGB',(1920,1080))
for i,n in enumerate(L):
    a=np.array(Image.open(A+n+'.jpg').convert('RGB').resize((1920,1080)),np.float32)[...,::-1]/255
    if T.get(n): a=tapar(a,T[n],fuente)
    S.paste(Image.fromarray((np.clip(a[...,::-1],0,1)*255).astype('uint8')).resize((640,360)),(i%3*640,i//3*360))
S.save('/tmp/s5.jpg')
