"""Miniaturas del video 13 con fotos reales de archivo. Correr desde la raíz del repo:
python3 videos/13-cuanto-te-acordas/miniaturas.py [carpeta_de_fotos]"""
import sys; sys.path.insert(0, 'herramientas')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import miniatura as M

M.F = 'motor/fuentes/'
A = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/m13/13-cuanto-te-acordas/archivo/'
V = 'videos/13-cuanto-te-acordas/'
W, H = 1280, 720
FONDO = (14, 16, 22)


def foto(nombre, rec, x0, color=1.15, contraste=1.08, brillo=1.03):
    """Foto recortada (rec en fracciones) que llena desde x0 hasta el borde derecho."""
    f = Image.open(A + nombre).convert('RGB')
    f = f.crop((int(rec[0] * f.width), int(rec[1] * f.height), int(rec[2] * f.width), int(rec[3] * f.height)))
    w = W - x0; r = max(w / f.width, H / f.height)
    f = f.resize((int(f.width * r) + 1, int(f.height * r) + 1), Image.LANCZOS)
    x, y = (f.width - w) // 2, (f.height - H) // 2
    f = f.crop((x, y, x + w, y + H)).filter(ImageFilter.UnsharpMask(2, 70, 3))
    for E, v in ((ImageEnhance.Color, color), (ImageEnhance.Contrast, contraste), (ImageEnhance.Brightness, brillo)):
        f = E(f).enhance(v)
    im = Image.new('RGBA', (W, H), FONDO + (255,)); im.paste(f, (x0, 0))
    return im


def degrade(im, desde, hasta, fuerza=1.0):
    """Oscuro pleno hasta `desde`, transparente a partir de `hasta`."""
    t = np.clip((hasta - np.arange(W)) / (hasta - desde), 0, 1)
    a = (t * t * (3 - 2 * t) * 255 * fuerza).astype(np.uint8)
    capa = Image.new('RGBA', (W, H), FONDO + (0,)); capa.putalpha(Image.fromarray(np.tile(a, (H, 1))))
    im.alpha_composite(capa)


def textos(im, l1, l2, tag, t1=132, t2=190):
    d = ImageDraw.Draw(im); X = 44
    b = M.texto(d, (X, 82), l1, t1, 'white', borde=9)
    b = M.texto(d, (X - 4, b[3] + 6), l2, t2, (255, 214, 0), borde=13)
    M.etiqueta(im, (X, b[3] + 30), tag, 86); M.bandera(im)


def guardar(im, n, *t, **k): textos(im, *t, **k); im.convert('RGB').save(V + n, quality=94)


im = foto('s_gordo1.jpg', (0.512, 0.205, 0.784, 0.69), 600, brillo=1.05); degrade(im, 600, 690, .9); guardar(im, 'miniatura_a.jpg', '¿QUIÉN ERA', 'ESTE?', '30 PREGUNTAS', t2=215)
im = foto('s_tvv.jpg', (0, 0, 1, 1), 330, color=1.2); d = ImageDraw.Draw(im)
M.texto(d, (890, 330), '?', 430, (196, 30, 34), borde=14, ancla='mm'); degrade(im, 330, 640); guardar(im, 'miniatura_b.jpg', '¿CUÁNTO TE', 'ACORDÁS?', '30 PREGUNTAS', t1=120, t2=168)
im = foto('s_moneda3.jpg', (0.2, 0, 1, 1), 470, color=1.2); degrade(im, 470, 700); guardar(im, 'miniatura_c.jpg', '¿CÓMO SE', 'LLAMABA?', '30 PREGUNTAS', t1=132, t2=160)
