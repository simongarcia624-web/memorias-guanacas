# Motor de imagen de Memorias Guanacas.
# Anima fotos fijas con movimientos de cámara RÍGIDOS (nada se deforma), polvo en la luz, grano y viñeta,
# fundidos entre tomas y placas de número. Reglas del canal metidas en el código:
#   - sin paralaje por profundidad (deformaba manos y bordes)
#   - sin desenfoque agregado (solo el fondo de las placas, para que se lea el texto)
#   - zoom máximo ZOOM_MAX (más allá la foto se amplía por encima de su resolución y se ve blanda)
import os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from . import quiz

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.path.join(AQUI, "fuentes")
FPS = 30
ZOOM_MAX = 1.4


def suave(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)


def lerp(a, b, t): return a + (b - a) * t


class Lienzo:
    """Tamaño de salida: 1920x1080 (video) o 1080x1920 (Shorts)."""
    def __init__(self, ancho, alto):
        self.W, self.H = ancho, alto
        y, x = np.ogrid[-1:1:alto * 1j, -1:1:ancho * 1j]
        self.vig = (1 - 0.22 * np.clip((x * x * 0.8 + y * y) - 0.25, 0, 1.5) ** 1.2).astype(np.float32)[..., None]
        self.grano = [cv2.resize(np.random.default_rng(i).standard_normal((alto // 2, ancho // 2)).astype(np.float32),
                                 (ancho, alto))[..., None] for i in range(8)]
        self.uu, self.vv = np.meshgrid(np.arange(ancho, dtype=np.float32) - ancho / 2,
                                       np.arange(alto, dtype=np.float32) - alto / 2)


class Polvo:
    """Partículas que flotan lento en la luz (tomas de época)."""
    def __init__(self, semilla, n=140):
        r = np.random.default_rng(semilla)
        self.p = r.random((n, 2)); self.v = (r.random((n, 2)) - 0.5) * [0.004, 0.003] + [0.0015, -0.001]
        self.s = r.random(n) * 1.6 + 0.6; self.f = r.random(n) * 6.28; self.z = r.random(n)

    def capa(self, L, t):
        a = np.zeros((L.H, L.W), np.float32)
        pos = (self.p + self.v * t * 3) % 1.0
        for (x, y), s, f, z in zip(pos, self.s, self.f, self.z):
            b = 0.5 + 0.5 * math.sin(t * 1.3 + f)
            cv2.circle(a, (int(x * L.W), int(y * L.H)), max(1, int(s * (0.6 + z))), float(b * (0.35 + 0.65 * z)), -1, cv2.LINE_AA)
        return cv2.GaussianBlur(a, (0, 0), 1.2)


class Toma:
    def __init__(self, d, carpeta_imagenes, L):
        self.d, self.L = d, L
        ruta = os.path.join(carpeta_imagenes, d["img"] + ".jpg")
        if d.get("tipo") == "F": ruta = os.path.join(os.path.dirname(carpeta_imagenes), "archivo", d["img"] + ".jpg")
        img = cv2.imread(ruta)
        if img is None: raise FileNotFoundError(d["img"])
        self.src = img.astype(np.float32) / 255.0
        self.sh, self.sw = img.shape[:2]
        self.epoca = d.get("tipo") in ("E", "F")
        self.polvo = Polvo(abs(hash(d["img"])) % 1000) if self.epoca else None
        self.rot = imagen_rotulo(d["rotulo"]) if d.get("rotulo") and "placa" not in d else None

    def frame(self, t, dur):
        d, L = self.d, self.L
        u = suave(t / dur)
        z0, z1 = d.get("z", [1.0, 1.08])
        z = min(ZOOM_MAX, lerp(z0, z1, u))
        c0 = d.get("c0", [0.5, 0.5]); c1 = d.get("c1", c0)
        cx, cy = lerp(c0[0], c1[0], u), lerp(c0[1], c1[1], u)
        rot = math.radians(lerp(*d.get("rot", [0, 0]), u))
        z = max(z, 1.0 + abs(rot) * 1.2)
        base = max(L.W / self.sw, L.H / self.sh) * z
        hw, hh = L.W / 2 / base / self.sw, L.H / 2 / base / self.sh
        cx = min(max(cx, hw + 0.004), 1 - hw - 0.004); cy = min(max(cy, hh + 0.004), 1 - hh - 0.004)
        cr, sr = math.cos(rot), math.sin(rot)
        xs = (L.uu * cr - L.vv * sr) / base + cx * self.sw
        ys = (L.uu * sr + L.vv * cr) / base + cy * self.sh
        out = cv2.remap(self.src, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if self.polvo is not None:
            out = out + self.polvo.capa(L, t)[..., None] * np.array([0.75, 0.88, 1.0], np.float32) * 0.18
        return poner_rotulo(L, out, self.rot) if self.rot is not None else out


def imagen_rotulo(texto):
    im = Image.new("RGBA", (1400, 110), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.text((6, 12), texto, font=fuente("PlayfairDisplay-Italic[wght].ttf", 52, 500), fill=(245, 238, 224, 245),
            stroke_width=3, stroke_fill=(10, 10, 10, 200))
    return np.array(im, np.float32) / 255


def poner_rotulo(L, f, rot):
    """Rótulo chico abajo a la izquierda, con sombra (clips y fotos a pantalla completa)."""
    r = rot[:, :max(1, L.W - 56)]; ry = L.H - 130; rx = 56; a = r[:, :, 3:]
    sombra = cv2.GaussianBlur(a[..., 0], (0, 0), 6)[..., None]
    f = f.copy(); reg = f[ry:ry + r.shape[0], rx:rx + r.shape[1]] * (1 - sombra * 0.55)
    f[ry:ry + r.shape[0], rx:rx + r.shape[1]] = reg * (1 - a) + r[:, :, [2, 1, 0]] * a
    return f


class Clip:
    """Video en la línea de tiempo.
    - Archivo real (tipo "A"): clip a velocidad normal a PANTALLA COMPLETA, con rótulo chico abajo a la izquierda
      ("Canal 6, 1973"); recorta las barras negras grabadas en el clip. `cy` elige la altura del encuadre (0 arriba,
      1 abajo) y `recorte` [x0,y0,x1,y1] saca agregados. marco=True lo muestra dentro de un marco sobre fondo oscuro.
    - Toma animada con Veo (animada=True): a pantalla completa, con un acercamiento leve."""
    def __init__(self, d, ruta, L):
        self.d, self.L = d, L
        self.cap = cv2.VideoCapture(ruta); self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30
        self.ini = float(d.get("desde", 0.0)); self.n = -1; self.ult = None
        self.epoca = d.get("tipo") in ("A", "E"); self.marco = d.get("marco", False)
        self.largo = self.cap.get(cv2.CAP_PROP_FRAME_COUNT) / self.fps - self.ini
        g = cv2.resize(np.random.default_rng(3).standard_normal((L.H // 4, L.W // 4)).astype(np.float32) * 0.012, (L.W, L.H))
        self.fondo = np.full((L.H, L.W, 3), [0.055, 0.062, 0.07], np.float32) + g[..., None]
        gs = []
        for k in range(4):
            self.cap.set(cv2.CAP_PROP_POS_MSEC, (self.ini + k * 0.8) * 1000); ok, f = self.cap.read()
            if ok: gs.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32))
        self.cap.set(cv2.CAP_PROP_POS_MSEC, self.ini * 1000)
        if gs:
            g = np.mean(gs, 0); cs = np.nonzero(g.mean(0) > 18)[0]; rs = np.nonzero(g.mean(1) > 18)[0]
            self.bb = (cs[0], rs[0], cs[-1] + 1, rs[-1] + 1) if len(cs) and len(rs) else (0, 0, g.shape[1], g.shape[0])
        else: self.bb = None
        if d.get("caja") and self.bb is not None:   # recuadro fijo de la imagen (cuando hay textos agregados en las bandas)
            W0 = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H0 = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)); x0, y0, x1, y1 = d["caja"]
            self.bb = (int(x0 * W0), int(y0 * H0), int(x1 * W0), int(y1 * H0))
        self.rot = None
        if d.get("rotulo"):
            im = Image.new("RGBA", (1400, 110), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
            dr.text((6, 12), d["rotulo"], font=fuente("PlayfairDisplay-Italic[wght].ttf", 52, 500), fill=(245, 238, 224, 245),
                    stroke_width=3, stroke_fill=(10, 10, 10, 200))
            self.rot = np.array(im, np.float32) / 255

    def _leer(self, t, dur):
        if dur > self.largo > 0: t = t * self.largo / dur      # si el clip es más corto que la toma, va más lento
        k = int((self.ini + t) * self.fps)
        while self.n < k:
            ok, f = self.cap.read()
            if not ok: break
            self.ult = f; self.n = int(self.cap.get(cv2.CAP_PROP_POS_FRAMES)) - 1
        return self.ult

    def frame(self, t, dur):
        L = self.L; f = self._leer(max(0.0, t), dur)
        if f is None: return self.fondo.copy()
        if self.bb: bx0, by0, bx1, by1 = self.bb; f = f[by0:by1, bx0:bx1]
        if self.d.get("recorte"):
            h, w = f.shape[:2]; x0, y0, x1, y1 = self.d["recorte"]; f = f[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
        f = f.astype(np.float32) / 255.0; h, w = f.shape[:2]
        if not self.marco:
            z = lerp(1.0, 1.05, suave(t / dur)); esc = max(L.W / w, L.H / h) * z
            f = cv2.resize(f, (int(w * esc) + 2, int(h * esc) + 2), interpolation=cv2.INTER_CUBIC)
            y0 = int((f.shape[0] - L.H) * float(self.d.get("cy", 0.5))); x0 = (f.shape[1] - L.W) // 2
            f = f[y0:y0 + L.H, x0:x0 + L.W]
            if self.rot is not None:
                r = self.rot[:, :max(1, L.W - 56)]; ry = L.H - 130; rx = 56
                a = r[:, :, 3:]; sombra = cv2.GaussianBlur(a, (0, 0), 6)[..., None] if a.ndim == 2 else cv2.GaussianBlur(a[..., 0], (0, 0), 6)[..., None]
                reg = f[ry:ry + r.shape[0], rx:rx + r.shape[1]]
                reg = reg * (1 - sombra * 0.55)
                f[ry:ry + r.shape[0], rx:rx + r.shape[1]] = reg * (1 - a) + r[:, :, [2, 1, 0]] * a
            return f
        out = self.fondo.copy(); z = lerp(1.0, 1.035, suave(t / dur))
        esc = min(L.H * (0.79 if self.rot is not None else 0.84) / h, L.W * 0.88 / w); fw, fh = int(w * esc), int(h * esc)
        cw, ch = int(w / z), int(h / z); cx, cy = (w - cw) // 2, (h - ch) // 2
        f = cv2.resize(f[cy:cy + ch, cx:cx + cw], (fw, fh), interpolation=cv2.INTER_CUBIC)
        x0 = (L.W - fw) // 2; y0 = (L.H - fh) // 2 - (34 if self.rot is not None else 8); b = 7
        out[y0 + 10:y0 + fh + 2 * b + 10, x0 + 10:x0 + fw + 2 * b + 10] *= 0.45
        out[y0:y0 + fh + 2 * b, x0:x0 + fw + 2 * b] = np.array([0.86, 0.92, 0.95], np.float32)
        out[y0 + b:y0 + b + fh, x0 + b:x0 + b + fw] = f
        if self.rot is not None:
            ry = y0 + fh + 2 * b + 6; rx = x0 + 2; r = self.rot[:, :max(1, L.W - rx)]; hh = min(r.shape[0], L.H - ry)
            if hh > 0:
                a = r[:hh, :, 3:]; reg = out[ry:ry + hh, rx:rx + r.shape[1]]
                out[ry:ry + hh, rx:rx + r.shape[1]] = reg * (1 - a) + r[:hh, :, [2, 1, 0]] * a
        return out


def crear_toma(d, medios, L):
    if d.get("tipo") == "A": return Clip(d, os.path.join(medios, "archivo", d["clip"] + ".mp4"), L)
    if d.get("animada"): return Clip(d, os.path.join(medios, "animadas", d["img"] + ".mp4"), L)
    return Toma(d, os.path.join(medios, "imagenes"), L)


def grado(L, img, epoca, fi):
    img = img * L.vig + L.grano[(fi // 2) % 8] * (0.014 if epoca else 0.005)
    if epoca: img = (img * 0.96 + 0.025) * np.array([0.97, 1.0, 1.03], np.float32)
    return img


_fuentes = {}
def fuente(nombre, tam, peso=None):
    k = (nombre, tam, peso)
    if k not in _fuentes:
        f = ImageFont.truetype(os.path.join(FUENTES, nombre), tam)
        if peso: f.set_variation_by_axes([peso])
        _fuentes[k] = f
    return _fuentes[k]


_carteles = {}
def cartel(L, f, precio, t):
    """Precio grande en pantalla (se lee a 3 m): precio = [monto, detalle con el año]. Entra con un fundido corto."""
    k = tuple(precio)
    if k not in _carteles:
        fm = fuente("WorkSans-Bold.ttf", 118); fd = fuente("WorkSans-Bold.ttf", 50)
        dr = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        bm = dr.textbbox((0, 0), precio[0], font=fm); bd = dr.textbbox((0, 0), precio[1], font=fd)
        an = max(bm[2], bd[2]) + 84; al = 236
        im = Image.new("RGBA", (an, al), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, an - 1, al - 1), 14, fill=(14, 17, 20, 218))
        dr.rectangle((0, 22, 9, al - 22), fill=(245, 200, 90, 255))
        dr.text((42, 12), precio[0], font=fm, fill=(255, 214, 102, 255))
        dr.text((44, 156), precio[1], font=fd, fill=(250, 246, 238, 255))
        a = np.array(im, np.float32) / 255
        _carteles[k] = (a[..., [2, 1, 0]], a[..., 3:])
    rgb, a = _carteles[k]; a = a * suave((t - 0.25) / 0.35)
    h, w = a.shape[:2]; y, x = 64, 72
    f = f.copy(); f[y:y + h, x:x + w] = f[y:y + h, x:x + w] * (1 - a) + rgb * a
    return f


_piezas = {}
def pieza(L, f, datos, t):
    """Palabra dentro de un nombre: datos = [nombre, raíz, significado]. La raíz va en amarillo; debajo, "raíz = significado"."""
    k = tuple(datos)
    if k not in _piezas:
        nom, raiz, sig = datos[:3]; i = nom.lower().index(raiz.lower())   # un 4.º dato reemplaza el renglón de abajo
        fn = fuente("WorkSans-Bold.ttf", 150); fd = fuente("WorkSans-Bold.ttf", 66)
        partes = [(nom[:i], (250, 246, 238, 255)), (nom[i:i + len(raiz)], (255, 214, 102, 255)), (nom[i + len(raiz):], (250, 246, 238, 255))]
        largo = sum(fn.getlength(p) for p, _ in partes); pie = datos[3] if len(datos) > 3 else f"{raiz.lower()} = {sig}"; lp = fd.getlength(pie)
        an = int(max(largo, lp) + 120); al = 310; im = Image.new("RGBA", (an, al), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((0, 0, an - 1, al - 1), 18, fill=(14, 17, 20, 224)); x = (an - largo) / 2
        for p, c in partes: dr.text((x, 8), p, font=fn, fill=c); x += fn.getlength(p)
        dr.text(((an - lp) / 2, 208), pie, font=fd, fill=(255, 214, 102, 255))
        a = np.array(im, np.float32) / 255; _piezas[k] = (a[..., [2, 1, 0]], a[..., 3:])
    rgb, a = _piezas[k]; a = a * suave((t - 0.1) / 0.3)
    h, w = a.shape[:2]; x = (L.W - w) // 2; y = L.H - h - 150
    f = f.copy(); f[y:y + h, x:x + w] = f[y:y + h, x:x + w] * (1 - a) + rgb * a
    return f


def placa(L, numero, titulo, fondo, t, dur):
    """Placa de número: fondo desenfocado y oscurecido + '#12' + nombre de la comida."""
    a_in = suave(t / 0.6)
    bg = cv2.GaussianBlur(fondo, (0, 0), 18) * 0.45
    im = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    esc = L.W / 1920 if L.W > L.H else L.W / 1300
    fn = fuente("PlayfairDisplay[wght].ttf", int(230 * esc), 700)
    ft = fuente("PlayfairDisplay-Italic[wght].ttf", int(96 * esc), 500)
    dy = int(14 * (1 - a_in)); y0 = L.H * 0.28
    if str(numero):                     # numero "" = placa solo con el nombre (videos sin cuenta regresiva)
        txt = str(numero) if len(str(numero)) == 4 else "#" + str(numero)   # un año va sin #
        bw = dr.textbbox((0, 0), txt, font=fn)[2]; dr.text(((L.W - bw) / 2, y0 + dy), txt, font=fn, fill=(245, 222, 179, 255))
    else:
        ft = fuente("PlayfairDisplay-Italic[wght].ttf", int(136 * esc), 600); y0 = L.H * 0.41 - 290 * esc
    bw = dr.textbbox((0, 0), titulo, font=ft)[2]; dr.text(((L.W - bw) / 2, y0 + 290 * esc + dy), titulo, font=ft, fill=(250, 244, 232, 255))
    ln = int(260 * esc * suave((t - 0.2) / 0.8)); yl = y0 + (435 if str(numero) else 510) * esc + dy
    dr.line([(L.W / 2 - ln, yl), (L.W / 2 + ln, yl)], fill=(245, 222, 179, 200), width=2)
    sh = np.array(im.filter(ImageFilter.GaussianBlur(10)), np.float32) / 255; tx = np.array(im, np.float32) / 255
    out = bg * (1 - sh[..., 3:] * 0.6)
    return out * (1 - tx[..., 3:]) + tx[..., [2, 1, 0]] * tx[..., 3:]


def render(plan, medios, salida, total, desde=0.0, hasta=None, ancho=1920, alto=1080, extra=None,
           crf=18, maxrate=None):
    """plan: lista de tomas {img|clip, tipo, t0, t1, fade, z, c0, c1, rot} y placas {placa:[num, titulo], img, ...}.
    medios: carpeta del video con imagenes/, archivo/ y animadas/.
    Renderiza [desde, hasta) a video sin audio. Fundido desde negro al inicio y a negro al final del video total."""
    L = Lienzo(ancho, alto)
    hasta = total if hasta is None else min(hasta, total)
    nf = int(round((hasta - desde) * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{ancho}x{alto}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-g", "60", "-pix_fmt", "yuv420p"]
    if maxrate: cmd += ["-maxrate", maxrate, "-bufsize", str(int(maxrate[:-1]) * 2) + "k"]
    p = subprocess.Popen(cmd + [salida], stdin=subprocess.PIPE)
    cache = {}
    for fi in range(nf):
        t = desde + fi / FPS
        activos = [s for s in plan if s["t0"] - s.get("fade", 0.5) <= t < s["t1"] + 1e-6]
        out = None
        for s in activos:
            k = id(s)
            if k not in cache: cache[k] = crear_toma(s, medios, L)
            tm = cache[k]; fade = s.get("fade", 0.5)
            lt = t - (s["t0"] - fade); dur = s["t1"] - s["t0"] + fade
            f = tm.frame(lt, dur)
            if "placa" in s: f = placa(L, s["placa"][0], s["placa"][1], f, lt, dur)
            f = grado(L, f, tm.epoca, fi)
            if s.get("precio"): f = cartel(L, f, s["precio"], lt)
            if s.get("pieza"): f = pieza(L, f, s["pieza"], lt)
            if s.get("quiz"): f = quiz.dibujar(L, fuente, f, s, lt, t)
            w = suave(lt / fade) if fade > 0 else 1.0
            out = f if out is None else out * (1 - w) + f * w
        if out is None: out = np.zeros((alto, ancho, 3), np.float32)
        if t < 1.0: out = out * suave(t)
        if t > total - 1.0: out = out * suave(total - t)
        if extra is not None: out = extra(out, t)
        p.stdin.write((np.clip(out, 0, 1) * 255).astype(np.uint8).tobytes())
        for k in [k for k in cache if not any(id(s) == k for s in activos)]: del cache[k]
    p.stdin.close(); p.wait()
    if p.returncode: raise RuntimeError("ffmpeg falló")
