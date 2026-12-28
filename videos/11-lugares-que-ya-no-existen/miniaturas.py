# Miniaturas del video 11: cuadros reales de archivo + texto. Uso: python videos/11-.../miniaturas.py <carpeta de medios del video>
import sys; sys.path.insert(0,'herramientas')
import numpy as np, cv2
from PIL import Image, ImageDraw
import miniatura as M
MD=sys.argv[1]+'/'; O='videos/11-lugares-que-ya-no-existen/'; AM=(255,214,0)
def cuadro(clip,t):
    c=cv2.VideoCapture(MD+'archivo/'+clip+'.mp4'); c.set(cv2.CAP_PROP_POS_MSEC,t*1000); return c.read()[1]
def real(f,z,cx,cy,x,y,sat=1.15,br=1.08):
    """Coloca el punto (cx,cy) del cuadro (fracción) en (x,y) de 1280x720, con zoom z sobre el ancho."""
    h,w=f.shape[:2]; s=1280/w*z; T=np.float32([[s,0,x-cx*w*s],[0,s,y-cy*h*s]])
    im=cv2.warpAffine(f,T,(1280,720),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    im=cv2.fastNlMeansDenoisingColored(im,None,4,6,5,15); im=cv2.convertScaleAbs(im,alpha=br,beta=4)
    q=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); q[...,1]=cv2.convertScaleAbs(q[...,1],alpha=sat); im=cv2.cvtColor(q,cv2.COLOR_HSV2BGR)
    im=cv2.addWeighted(im,1.7,cv2.GaussianBlur(im,(0,0),2.2),-.7,0)
    return Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).convert('RGBA')
def hacer(sal,im,lineas,etq,D=160,sombra=.62,fz=235):
    M.sombra_lateral(im,'izq',sombra,fz); d=ImageDraw.Draw(im); y=34
    for s,t,c in lineas: y=M.texto(d,(40,y-t*.12),s,t,c,borde=max(8,t//15))[3]+6
    M.etiqueta(im,(40,y+16),etq,58); M.bandera(im,D); im.convert('RGB').save(O+sal,quality=94)
hacer('miniatura_a.jpg',real(cuadro('gondolas77',63.5),1.3,.39,.45,880,400),[('LUGARES QUE',104,'white'),('YA NO',190,AM),('EXISTEN',150,'white')],'¿TE ACORDÁS?')
hacer('miniatura_b.jpg',real(cv2.imread(MD+'archivo/plaza_tobogan2.jpg'),1.35,.5,.5,850,400),[('ESTE LUGAR',104,'white'),('YA NO',190,AM),('EXISTE',150,'white')],'¿TE ACORDÁS?')
hacer('miniatura_c.jpg',real(cv2.imread(MD+'archivo/mg11_tel_1977_quioscos.jpg'),1.15,.55,.58,860,420),[('¿QUÉ PASÓ',112,'white'),('CON ESTE',132,'white'),('LUGAR?',196,AM)],'SAN SALVADOR',sombra=.55)
