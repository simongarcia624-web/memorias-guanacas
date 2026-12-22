import sys, os
R='/home/claude/memorias-guanacas/'; sys.dont_write_bytecode=True; sys.path.insert(0,R+'herramientas')
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import miniatura as M
M.F=R+'motor/fuentes/'; M.BANDERA=R+'herramientas/bandera_sv.png'
D='/home/claude/medios_idx/10-ricos-70-80/'; OSC=(16,18,24); AM=(255,214,0)

def pil(f): return Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB))
def cubrir(im,W,H): 
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; return im.crop((x,y,x+W,y+H))
def panel(im,solido,fin,alfa=255):
    a=np.clip((fin-np.arange(1280))/(fin-solido),0,1); g=np.tile((a*alfa).astype(np.uint8),(720,1))
    c=Image.new('RGBA',(1280,720),OSC+(0,)); c.putalpha(Image.fromarray(g)); im.alpha_composite(c)
def mejorar(im,color=1.0,con=1.06,sharp=90):
    im=ImageEnhance.Color(im).enhance(color); im=ImageEnhance.Contrast(im).enhance(con)
    return im.filter(ImageFilter.UnsharpMask(2,sharp,2))
def lineas(im,ls,y,X=40):
    d=ImageDraw.Draw(im)
    for s,tam,col in ls:
        b=M.texto(d,(X,y),s,tam,col,borde=max(7,tam//15)); y=b[3]+8
    return y
def cerrar(im,sal):
    M.bandera(im); im.convert('RGB').save(sal,quality=95)

def a():
    cap=cv2.VideoCapture(D+'archivo/kismet_tele.mp4'); cap.set(cv2.CAP_PROP_POS_MSEC,17000); f=cap.read()[1]
    h,w=f.shape[:2]; f=f[int(.045*h):int(.97*h), int(.07*w):int(.955*w)]
    f=cv2.bilateralFilter(f,5,30,5)
    src=mejorar(pil(f),0.92,1.08,110)
    W=850; src=cubrir(src,W,720)
    im=Image.new('RGBA',(1280,720),OSC+(255,)); im.paste(src,(1280-W,0)); panel(im,440,640)
    y=lineas(im,[('SOLO LOS',116,'white'),('RICOS',206,AM),('TENÍAN ESTO',94,'white')],22)
    M.etiqueta(im,(40,y+16),'¿Y VOS?',62); cerrar(im,'/tmp/mini/miniatura_a.jpg')

def b():
    src=Image.open(D+'imagenes/g_puerta_tele.jpg').convert('RGB').crop((880,330,2430,1500))
    src=mejorar(ImageEnhance.Brightness(src).enhance(1.14),1.08,1.06,60)
    W=900; src=cubrir(src,W,720)
    im=Image.new('RGBA',(1280,720),OSC+(255,)); im.paste(src,(1280-W,0)); panel(im,370,610)
    y=lineas(im,[('LA TELE',156,'white'),('DEL',102,'white'),('VECINO',180,AM)],18)
    M.etiqueta(im,(40,y+14),'¿TE ACORDÁS?',56); cerrar(im,'/tmp/mini/miniatura_b.jpg')

def c():
    ad=Image.open(D+'archivo/ad_toyota72.jpg').convert('RGB')
    # solo la parte del aviso por encima de la marca de agua
    rec=ad.crop((6,22,458,297))
    fondo=cubrir(ad.crop((14,200,450,290)),1280,720).filter(ImageFilter.GaussianBlur(18))
    im=ImageEnhance.Brightness(fondo).enhance(.42).convert('RGBA'); panel(im,300,900,235)
    W=690; H=round(rec.height*W/rec.width)
    card=mejorar(rec.resize((W,H),Image.LANCZOS),1.3,1.2,130)
    card=ImageEnhance.Brightness(card).enhance(1.12)
    x,y=1280-W-28,212
    s=Image.new('RGBA',(1280,720),(0,0,0,0)); ImageDraw.Draw(s).rectangle((x-4,y+8,x+W+16,y+H+24),fill=(0,0,0,210))
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rectangle((x-7,y-7,x+W+6,y+H+6),fill='white'); im.paste(card,(x,y))
    yy=lineas(im,[('CASI',112,'white'),('7 AÑOS',174,AM),('DE SUELDO',112,'white')],40,34)
    M.etiqueta(im,(36,yy+18),'MÍNIMO · 1972',58); cerrar(im,'/tmp/mini/miniatura_c.jpg')
a(); b(); c()
