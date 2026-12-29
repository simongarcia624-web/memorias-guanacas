import sys
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
def comp(src,box,out,alto=890,cx=1240,y=36,maxw=1240):
    im=Image.open(src).convert('RGB').crop(box); w,h=im.size; e=min(alto/h,maxw/w); a=im.resize((int(w*e),int(h*e)),Image.LANCZOS)
    k=max(1920/w,1080/h); f=im.resize((int(w*k),int(h*k))); l=(f.width-1920)//2; t=(f.height-1080)//2
    f=ImageEnhance.Color(ImageEnhance.Brightness(f.crop((l,t,l+1920,t+1080)).filter(ImageFilter.GaussianBlur(45))).enhance(.36)).enhance(.7)
    x=int(cx-a.width/2); s=Image.new('L',f.size,0); ImageDraw.Draw(s).rectangle((x+8,y+12,x+a.width+12,y+a.height+16),fill=190); s=s.filter(ImageFilter.GaussianBlur(16)); f.paste((0,0,0),(0,0),s)
    f.paste(a,(x,y)); f.save(out,quality=94); print(out,x,y,x+a.width,y+a.height,e)
