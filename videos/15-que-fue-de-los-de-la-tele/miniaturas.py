# Miniaturas del video 15 con fotos reales. Uso (raíz del repo): python3 videos/15*/miniaturas.py <carpeta archivo>
import sys; sys.path.insert(0, 'herramientas'); import numpy as np, miniatura as M
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
A = sys.argv[1].rstrip('/') + '/'; V = 'videos/15-que-fue-de-los-de-la-tele/'
def rec(n, caja, w, h, col=1.15, br=1.05):
    i = Image.open(A + n + '.jpg').convert('RGB'); i = i.crop([int(c * s) for c, s in zip(caja, (i.width, i.height) * 2)])
    r = max(w / i.width, h / i.height); i = i.resize((round(i.width * r) + 1, round(i.height * r) + 1), Image.LANCZOS)
    x = (i.width - w) // 2; i = i.crop((x, 0, x + w, h)); i = ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(col)).enhance(br)
    return i.filter(ImageFilter.UnsharpMask(2, 70, 2))
def base(): return Image.new('RGBA', (1280, 720), (14, 16, 24, 255))
def degrade(im, x0, x1):
    a = np.zeros((720, 1280), np.float32); a[:] = np.clip((x1 - np.arange(1280)) / (x1 - x0), 0, 1) * 255
    c = Image.new('RGBA', im.size, (14, 16, 24, 255)); c.putalpha(Image.fromarray(a.astype('uint8'))); im.alpha_composite(c)
def textos(im, sal, etq='LOS DE LA TELE'):
    d = ImageDraw.Draw(im); X = 40
    b = M.texto(d, (X, 84), '¿QUÉ FUE', 128, 'white', borde=9); b = M.texto(d, (X - 4, b[3] + 4), 'DE ELLOS?', 160, (255, 214, 0), borde=11)
    M.etiqueta(im, (X, b[3] + 30), etq, 84); M.bandera(im); im.convert('RGB').save(V + sal, quality=94)
def baja(im, dy):   # baja la foto y continúa el fondo hacia arriba, para que la bandera no tape la cabeza
    import cv2
    f = np.asarray(im)[:720 - dy]; top = cv2.GaussianBlur(cv2.copyMakeBorder(f, dy, 0, 0, 0, cv2.BORDER_REPLICATE), (0, 0), 9); out = cv2.copyMakeBorder(f, dy, 0, 0, 0, cv2.BORDER_REPLICATE)
    m = np.clip((dy + 6 - np.arange(720)) / 12, 0, 1)[:, None, None]; return Image.fromarray((out * (1 - m) + top * m).astype('uint8'))
im = base(); im.paste(rec('f01_wil_joven', (.06, 0, .94, 1), 290, 720), (690, 0))
im.paste(baja(rec('f01_wil_mayor', (.08, .03, .96, 1), 300, 600).crop((0, 0, 300, 720)), 125), (980, 0))
ImageDraw.Draw(im).rectangle((977, 0, 983, 720), fill='white'); degrade(im, 640, 740); textos(im, 'miniatura_a.jpg')
im = base(); f = Image.fromarray(np.asarray(rec('f07_chil_aniceto', (.27, 0, .9, 1), 720, 720, 1.25, 1.15))[:, ::-1]); im.paste(f, (600, 0)); degrade(im, 590, 700); textos(im, 'miniatura_b.jpg')
im = base(); im.paste(baja(rec('f08_ji_079', (.06, 0, .98, 1), 680, 600, 1.05).crop((0, 0, 680, 720)), 120), (600, 0)); degrade(im, 590, 690); textos(im, 'miniatura_c.jpg')
