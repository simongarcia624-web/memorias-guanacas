# Miniaturas estilo canal: televisor de época (imagen generada) mostrando un cuadro REAL de archivo + texto grande a la IZQUIERDA (tele espejada a la derecha, bandera arriba a la derecha)
# (blanco + año amarillo gigante + etiqueta roja). Fuente Anton (npm @fontsource/anton). Dejar libre la esquina inferior derecha.
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = 'medios/04-television-70-80/imagenes/'  # cambiar por el video
A = 'medios/04-television-70-80/archivo/'
F = 'motor/fuentes/'

BASES = {
    'sola': dict(img='mini_tele_sola', quad=[(935, 495), (1765, 515), (1775, 1190), (938, 1188)], rad=60,
                 crop=(640, 300, 2000)),   # x, y, ancho (16:9)
    'fam': dict(img='mini_familia_espaldas2', quad=[(1567, 487), (1945, 505), (1937, 838), (1582, 795)], rad=30,
                crop=(380, 300, 2000)),
}


def cuadro(clip, t, rec=None):
    cap = cv2.VideoCapture(A + clip + '.mp4'); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
    if rec: h, w = f.shape[:2]; f = f[int(rec[1]*h):int(rec[3]*h), int(rec[0]*w):int(rec[2]*w)]
    return f


def pantalla(base, frame, brillo=1.08):
    b = BASES[base]; im = cv2.imread(B + b['img'] + '.jpg'); h, w = im.shape[:2]
    q = np.float32(b['quad'])
    fw, fh = 1200, int(1200 * (q[3][1] - q[0][1]) / (q[1][0] - q[0][0]))
    # recortar el cuadro para llenar la pantalla (cover)
    H0, W0 = frame.shape[:2]; r = max(fw / W0, fh / H0); fr = cv2.resize(frame, (int(W0 * r) + 1, int(H0 * r) + 1), interpolation=cv2.INTER_LANCZOS4)
    y0 = (fr.shape[0] - fh) // 2; x0 = (fr.shape[1] - fw) // 2; fr = fr[y0:y0 + fh, x0:x0 + fw]
    fr = cv2.convertScaleAbs(fr, alpha=brillo, beta=6)
    # viñeta de tubo y líneas muy suaves
    yy, xx = np.mgrid[0:fh, 0:fw]; d = ((xx / fw - .5) ** 2 + (yy / fh - .5) ** 2); vig = (1 - 0.55 * d)[..., None]
    fr = np.clip(fr * vig, 0, 255).astype(np.uint8)
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (fw, 0), (fw, fh), (0, fh)]), q)
    war = cv2.warpPerspective(fr, M, (w, h), flags=cv2.INTER_CUBIC)
    mask = np.zeros((fh, fw), np.uint8); rr = b['rad'] * 2
    cv2.rectangle(mask, (rr, 0), (fw - rr, fh), 255, -1); cv2.rectangle(mask, (0, rr), (fw, fh - rr), 255, -1)
    for c in [(rr, rr), (fw - rr, rr), (rr, fh - rr), (fw - rr, fh - rr)]: cv2.circle(mask, c, rr, 255, -1)
    mk = cv2.warpPerspective(mask, M, (w, h)); mk = cv2.GaussianBlur(mk, (5, 5), 0)[..., None] / 255.
    out = (im * (1 - mk) + war * mk).astype(np.uint8)
    # reflejo leve del vidrio
    glare = np.zeros_like(out, np.float32); cv2.ellipse(glare, (int(q[0][0] + (q[1][0]-q[0][0])*.3), int(q[0][1] + (q[3][1]-q[0][1])*.18)), (int((q[1][0]-q[0][0])*.35), int((q[3][1]-q[0][1])*.12)), -8, 0, 360, (255, 255, 255), -1)
    glare = cv2.GaussianBlur(glare, (0, 0), 40) * 0.07 * mk
    out = np.clip(out + glare, 0, 255).astype(np.uint8)
    x, y, cw = b['crop']; ch = cw * 9 // 16
    return Image.fromarray(cv2.cvtColor(cv2.resize(out[y:y + ch, x:x + cw], (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB))


def texto(d, xy, s, tam, color, fuente='Anton.ttf', borde=None, ancla='la'):
    f = ImageFont.truetype(F + fuente, tam); borde = borde if borde is not None else max(4, tam // 14)
    d.text(xy, s, font=f, fill=color, stroke_width=borde, stroke_fill='black', anchor=ancla)
    return d.textbbox(xy, s, font=f, stroke_width=borde, anchor=ancla)


def etiqueta(im, xy, s, tam=58):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(F + 'Anton.ttf', tam)
    bb = d.textbbox((0, 0), s, font=f); w, h = bb[2] - bb[0], bb[3] - bb[1]
    x, y = xy; pad = 16
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x + 6, y + 6, x + w + 2 * pad + 6, y + h + 2 * pad + 6), fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    d.rectangle((x, y, x + w + 2 * pad, y + h + 2 * pad), fill=(214, 30, 36))
    d.text((x + pad - bb[0], y + pad - bb[1]), s, font=f, fill='white')


def sombra_lateral(im, lado, ancho=0.55, fuerza=170):
    w, h = im.size; g = np.zeros((h, w), np.float32); xs = np.linspace(0, 1, w)
    a = np.clip((xs - (1 - ancho)) / ancho, 0, 1) if lado == 'der' else np.clip((ancho - xs) / ancho, 0, 1)
    g[:] = a ** 1.3 * fuerza
    capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); capa.putalpha(Image.fromarray(g.astype(np.uint8))); im.alpha_composite(capa)


# ---- Versión final del canal (video 04): tele espejada a la derecha, texto a la izquierda, bandera arriba a la derecha ----
BANDERA = 'herramientas/bandera_sv.png'


def preparar_derecha(img_base='mini_tele_sola', quad=((935, 495), (1765, 515), (1775, 1190), (938, 1188)), crop_x=640, crop_y=300, ancho=2000):
    """Espeja la imagen base (tele centrada-izquierda) para que la tele quede a la derecha. quad = esquinas de la pantalla
    medidas a mano sobre la base original (TL, TR, BR, BL) con una grilla dibujada encima."""
    src = cv2.imread(B + img_base + '.jpg'); W = src.shape[1]
    cv2.imwrite(B + img_base + '_der.jpg', cv2.flip(src, 1))
    q = quad
    BASES['der'] = dict(img=img_base + '_der', quad=[(W-1-q[1][0], q[1][1]), (W-1-q[0][0], q[0][1]), (W-1-q[3][0], q[3][1]), (W-1-q[2][0], q[2][1])],
                        rad=60, crop=(W - crop_x - ancho, crop_y, ancho))


def bandera(im, D=150, margen=34):
    x, y = im.size[0] - margen - D, 30
    fl = Image.open(BANDERA).convert('RGBA').resize((D, D), Image.LANCZOS)
    m = Image.new('L', (D, D), 0); ImageDraw.Draw(m).ellipse((0, 0, D-1, D-1), fill=255)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((x+5, y+7, x+D+11, y+D+13), fill=(0, 0, 0, 160))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).ellipse((x-6, y-6, x+D+5, y+D+5), fill='white'); im.paste(fl, (x, y), m)


def miniatura(salida, clip, t, rec=None, arriba=('LA TELE', 'DE LOS'), grande='70 Y 80', etiqueta_txt='¿TE ACORDÁS?'):
    """Ej.: preparar_derecha(); miniatura('mini_A.jpg', 'fds_set', 1.2). clip = archivo real en A, t = segundo del cuadro."""
    im = pantalla('der', cuadro(clip, t, rec)).convert('RGBA')
    sombra_lateral(im, 'izq', 0.5, 150)
    d = ImageDraw.Draw(im); X = 40; y = 34
    for l in arriba:
        y = texto(d, (X, y), l, 104, 'white')[3] + 2
    b = texto(d, (X, y - 8), grande, 182, (255, 214, 0), borde=12)
    etiqueta(im, (X, b[3] + 14), etiqueta_txt, 56)
    bandera(im)
    im.convert('RGB').save(salida, quality=94)
