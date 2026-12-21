import sys; sys.path.insert(0,'herramientas')
import numpy as np, cv2
from PIL import Image, ImageDraw
import miniatura as M
M.F='motor/fuentes/'
def base(path, crop=None, x_img=420):
    f=cv2.imread(path)
    if crop: h,w=f.shape[:2]; f=f[int(crop[1]*h):int(crop[3]*h), int(crop[0]*w):int(crop[2]*w)]
    W,H=1280-x_img+120,720; h,w=f.shape[:2]; r=max(W/w,H/h)
    f=cv2.resize(f,(int(w*r)+1,int(h*r)+1),interpolation=cv2.INTER_LANCZOS4); y0=(f.shape[0]-H)//2; xx=(f.shape[1]-W)//2; f=f[y0:y0+H,xx:xx+W]
    f=cv2.convertScaleAbs(f,alpha=1.08,beta=4)
    im=Image.new('RGBA',(1280,720),(16,18,24,255)); im.paste(Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)),(x_img-120,0))
    # degradé hacia el panel oscuro
    g=np.zeros((720,1280),np.uint8); xs=np.arange(1280); a=np.clip((x_img+140-xs)/260,0,1); g[:]=(a*255).astype(np.uint8)
    capa=Image.new('RGBA',(1280,720),(16,18,24,0)); capa.putalpha(Image.fromarray(g)); im.alpha_composite(capa); return im
def hacer(sal, path, l1, l2, grande, etq, crop=None):
    im=base(path,crop); d=ImageDraw.Draw(im); X=40
    y=M.texto(d,(X,40),l1,92,'white')[3]+6
    y=M.texto(d,(X,y),l2,92,'white')[3]+4
    b=M.texto(d,(X,y-6),grande,170,(255,214,0),borde=12)
    M.etiqueta(im,(X,b[3]+18),etq,52); M.bandera(im)
    im.convert('RGB').save(sal,quality=94)
O='videos/09-hablar-con-el-que-se-fue/'; I='/home/claude/med09/09-hablar-con-el-que-se-fue/imagenes/'
hacer(O+'miniatura_a.jpg','/tmp/mf/fA2.png','HABLAR CON','EL QUE SE FUE','70 Y 80','¿TE ACORDÁS?',crop=(0.08,0,0.92,1))
hacer(O+'miniatura_b.jpg','/tmp/mf/fB.png','LA CARTA','AL QUE SE FUE','70 Y 80','¿TE ACORDÁS?',crop=(0.08,0.12,0.5,0.98))
hacer(O+'miniatura_c.jpg','/tmp/mf/fC.png','LA LLAMADA','A LOS ESTADOS','UNIDOS','¿TE ACORDÁS?',crop=(0.08,0,0.92,1))
