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
def suave(a, b, n): t = np.clip((np.arange(n) - a) / (b - a), 0, 1); return t * t * t * (t * (6 * t - 15) + 10)   # sin borde visible
def escena(f, x, y, izq, arr, sal, osc=(330, 1010), tono=None):
    """La foto se funde con una versión muy desenfocada de sí misma (mismo color) y todo se oscurece de a poco hacia la izquierda."""
    import cv2
    f = np.asarray(f).astype(np.float32); h, w = f.shape[:2]
    lienzo = cv2.copyMakeBorder(f, y, max(0, 720 - y - h), x, max(0, 1280 - x - w), cv2.BORDER_REFLECT_101 if x < w and y < h else cv2.BORDER_REPLICATE)[:720, :1280]
    fondo = cv2.GaussianBlur(lienzo, (0, 0), 55)
    if tono is not None:   # a la izquierda el fondo pasa a un color oscuro parejo; abajo la foto aparece un poco más tarde
        q = suave(x - 260, x + izq + 120, 1280)[None, :, None]; fondo = fondo * q + np.float32(tono) * (1 - q)
    corr = 150 * suave(380, 620, 720)[:, None]; u = np.clip((np.arange(1280)[None, :] - corr - x) / izq, 0, 1); u = u * u * (3 - 2 * u)
    m = (u if tono is not None else suave(x, x + izq, 1280)[None, :]) * (suave(y, y + arr, 720)[:, None] if arr else 1); m = m[..., None]
    out = lienzo * m + fondo * (1 - m)
    k = (.10 + .90 * suave(osc[0] - 330, osc[1] - 200, 1280))[None, :, None]
    if tono is not None:   # la misma curva, corrida a la derecha en la parte de abajo, para que el blanco del chaleco no haga niebla
        u = np.clip((np.arange(1280)[None, :] - 240 - 230 * suave(360, 560, 720)[:, None]) / 420, 0, 1); k = (.08 + .92 * u * u * (3 - 2 * u))[..., None]
    out = out * k
    im = Image.fromarray(np.clip(out + np.random.default_rng(1).normal(0, 1.2, out.shape), 0, 255).astype('uint8')).convert('RGBA'); textos(im, sal)
escena(rec('f08_ji_079', (.0, 0, 1, 1), 853, 640, 1.08), 488, 80, 200, 45, 'miniatura_c.jpg', (330, 900), (58, 26, 10))
escena(Image.fromarray(np.asarray(rec('f07_chil_aniceto', (.2, 0, 1, 1), 1024, 720, 1.25, 1.15))[:, ::-1]).crop((0, 0, 860, 720)), 470, 0, 200, 0, 'miniatura_b.jpg')
