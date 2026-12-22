# Miniaturas del video 10: escenas generadas para miniatura (medios/10-ricos-70-80/imagenes/mini_*.jpg) + texto. Correr desde la raíz del repo.
import sys, cv2, numpy as np
sys.path.insert(0, 'herramientas')
from miniatura import *
SRC = sys.argv[1]; OUT = sys.argv[2]
AM = (255, 214, 0)

def base(n, z=1.0, dx=0, dy=0, brillo=1.15, sat=1.12):
    """z = zoom, dx/dy = desplazamiento en píxeles de 1280x720; los bordes se rellenan con el propio borde."""
    im = cv2.imread(f'{SRC}/{n}.jpg'); s = 1280 / im.shape[1] * z
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    im = cv2.warpAffine(im, M, (1280, 720), borderMode=cv2.BORDER_REFLECT_101)
    if dy > 0:   # la franja agregada arriba va desenfocada, para que no se note ni raya ni espejo
        b = cv2.GaussianBlur(cv2.copyMakeBorder(im[dy:dy + 60], dy + 40, 0, 0, 0, cv2.BORDER_REFLECT_101), (0, 0), 28)[:dy + 40]
        a = np.clip((dy + 30 - np.arange(dy + 40)) / 40, 0, 1)[:, None, None]
        im[:dy + 40] = (b * a + im[:dy + 40] * (1 - a) + np.random.default_rng(1).normal(0, 2, b.shape)).clip(0, 255).astype(np.uint8)
    g = np.array([min(255, 255 * (i / 255) ** (1 / brillo)) for i in range(256)], np.uint8); im = cv2.LUT(im, g)
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); h[..., 1] = cv2.convertScaleAbs(h[..., 1], alpha=sat); im = cv2.cvtColor(h, cv2.COLOR_HSV2BGR)
    im = cv2.addWeighted(im, 1.5, cv2.GaussianBlur(im, (0, 0), 2), -0.5, 0)
    return Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).convert('RGBA')

def lateral(n, sal, lineas, tag, sombra=0.45, D=150, **k):
    im = base(n, **k); sombra_lateral(im, 'izq', sombra, 150); d = ImageDraw.Draw(im); y = 30
    for s, t, c in lineas: y = texto(d, (40, y - t * .12), s, t, c, borde=max(8, t // 15))[3] + 4
    etiqueta(im, (40, y + 14), tag, 60); bandera(im, D); im.convert('RGB').save(f'{OUT}/{sal}.jpg', quality=94)

lateral('ventana', 'miniatura_a', [('LA TELE', 128, 'white'), ('DEL', 104, 'white'), ('VECINO', 210, AM)], '¿TE ACORDÁS?', dy=135, dx=-10)
lateral('lujos', 'miniatura_b', [('SOLO LOS', 118, 'white'), ('RICOS', 230, AM), ('LO TENÍAN', 112, 'white')], '¿Y EN TU CASA?', dy=30, z=1.04, dx=-20)
im = base('pared', z=1.06, dx=-38, dy=20); d = ImageDraw.Draw(im)
texto(d, (36, 8), '¿CUÁL ERA', 120, 'white', borde=9); texto(d, (548, 8), 'TU CASA?', 120, AM, borde=9)
texto(d, (36, 590), 'CON RADIO', 100, 'white', borde=9); texto(d, (672, 590), 'CON TELE', 100, 'white', borde=9)
bandera(im, 150); im.convert('RGB').save(f'{OUT}/miniatura_c.jpg', quality=94)
