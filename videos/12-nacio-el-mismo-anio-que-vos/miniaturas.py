"""Miniaturas del video 12 con fotos reales de archivo. Correr desde la raíz del repo:
python3 videos/12-nacio-el-mismo-anio-que-vos/miniaturas.py [carpeta_de_fotos]"""
import sys; sys.path.insert(0, 'herramientas')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import miniatura as M

M.F = 'motor/fuentes/'
A = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/medios12/12-nacio-el-mismo-anio-que-vos/archivo/'
V = 'videos/12-nacio-el-mismo-anio-que-vos/'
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


def textos(im):
    d = ImageDraw.Draw(im); X = 44
    b = M.texto(d, (X, 82), '¿QUÉ NACIÓ', 132, 'white', borde=9)
    b = M.texto(d, (X - 4, b[3] + 6), 'TU AÑO?', 208, (255, 214, 0), borde=13)
    M.etiqueta(im, (X, b[3] + 30), '1955 – 1975', 86)
    M.bandera(im)


def guardar(im, s):
    textos(im); im.convert('RGB').save(V + s, quality=94)


im = foto('a66_04.jpg', (0, 0, 1, 1), 450); degrade(im, 450, 780); guardar(im, 'miniatura_a.jpg')
im = foto('a71_02.jpg', (0.04, 0.02, 0.90, 0.98), 390, color=1.25, brillo=1.08); degrade(im, 390, 800); guardar(im, 'miniatura_b.jpg')
im = foto('a64_02.jpg', (0.0, 0.025, 1.0, 0.865), 300, color=1, contraste=1.25, brillo=1.02); degrade(im, 330, 760); guardar(im, 'miniatura_c.jpg')
