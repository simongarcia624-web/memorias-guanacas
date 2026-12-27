import sys; sys.path.insert(0,'herramientas')
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import miniatura as M
M.F='motor/fuentes/'
exec(open('/tmp/mini09.py').read().split("def hacer")[0].split("M.F='motor/fuentes/'")[1])
I='/home/claude/med09/09-hablar-con-el-que-se-fue/'
def inset(im, path, xy, w, rot, crop=None, rotulo=None):
    f=Image.open(path).convert('RGB')
    if crop: f=f.crop(crop)
    h=int(w*f.height/f.width); f=f.resize((w,h),Image.LANCZOS)
    card=Image.new('RGBA',(w+20,h+20+(46 if rotulo else 0)),(245,240,228,255)); card.paste(f,(10,10))
    if rotulo: M.texto(ImageDraw.Draw(card),(card.width//2,h+16),rotulo,34,(30,30,30),borde=0,ancla='ma')
    card=card.rotate(rot,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); s=Image.new('RGBA',card.size,(0,0,0,170)); s.putalpha(card.split()[3].point(lambda a:a*0.65))
    sh.paste(s,(xy[0]+10,xy[1]+12),s); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); im.alpha_composite(card,xy)
def hacer(sal, path, chico, grande, chico2, crop=None, ins=None, color=(255,214,0), tg=190, top=False):
    im=base(path,crop); d=ImageDraw.Draw(im); X=40
    lin=[(chico,78,'white',None),(grande,tg,color,12),(chico2,78,'white',None)] if not top else [(grande,tg,color,12),(chico,78,'white',None),(chico2,78,'white',None)]
    y=48
    for t,tm,c,b in lin:
        if t: y=M.texto(d,(X,y-(10 if tm>100 else 0)),t,tm,c,borde=b)[3]+6
    if ins: inset(im,*ins)
    M.bandera(im); im.convert('RGB').save(sal,quality=94)
O='videos/09-hablar-con-el-que-se-fue/'
P=I+'archivo/antel78_postal.jpg'
hacer(O+'miniatura_d.jpg',I+'imagenes/g_cabina_habla.jpg','LLAMANDO A','¿ME OÍS?','ESTADOS UNIDOS',crop=(0.38,0,1,1),tg=175,top=True,
      ins=(P,(46,482),225,-4,(0,75,472,420),'ANTEL, 1978'))
hacer(O+'miniatura_e.jpg',I+'imagenes/g_cabina_habla.jpg','ASÍ LLAMÁBAMOS','A ESTADOS','UNIDOS',crop=(0.38,0,1,1),tg=135)
hacer(O+'miniatura_f.jpg',I+'imagenes/g_sobre_aereo.jpg','CUANDO','LA CARTA','ERA TODO',crop=(0.0,0.05,0.8,0.95),tg=170)
hacer(O+'miniatura_g.jpg',I+'imagenes/g_navidad_tel.jpg','LA LLAMADA','DEL QUE','SE FUE',crop=(0.0,0.0,0.8,1),tg=150)
