# Foto(s) real(es) en marco claro sobre fondo oscuro, 1920x1080 (antes/después o fotos verticales).
# Uso: enmarcar.py <carpeta archivo> <salida> foto1[:x0,y0,x1,y1] [foto2…]
import sys
from PIL import Image, ImageFilter
import numpy as np
d, sal, fs = sys.argv[1].rstrip('/') + '/', sys.argv[2], sys.argv[3:]
ims = []
for f in fs:
    n, _, r = f.partition(':'); im = Image.open(d + n + '.jpg').convert('RGB')
    if r:
        q = [float(v) for v in r.split(',')]; im = im.crop((int(q[0]*im.width), int(q[1]*im.height), int(q[2]*im.width), int(q[3]*im.height)))
    ims.append(im)
W, H, B, G = 1920, 1080, 9, 90
h = 800; w = sum(h * i.width / i.height for i in ims) + G * (len(ims) - 1)
if w > 1640: h = int(h * 1640 / w)
ims = [i.resize((round(h * i.width / i.height), h), Image.LANCZOS) for i in ims]
bg = ims[0].resize((W, W * ims[0].height // ims[0].width)).crop((0, 0, W, H)) if ims[0].height * W // ims[0].width >= H else ims[0].resize((W, H))
bg = Image.fromarray((np.asarray(bg.filter(ImageFilter.GaussianBlur(60)), float) * .22 + 10).astype('uint8'))
x = (W - sum(i.width for i in ims) - G * (len(ims) - 1)) // 2; y = (H - h) // 2 - 40
for i in ims:
    s = Image.new('L', (W, H), 0); s.paste(150, (x - B + 14, y - B + 18, x + i.width + B + 14, y + h + B + 18)); bg.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(14)))
    bg.paste((242, 235, 220), (x - B, y - B, x + i.width + B, y + h + B)); bg.paste(i, (x, y)); x += i.width + G
bg.save(d + sal + '.jpg', quality=93)
