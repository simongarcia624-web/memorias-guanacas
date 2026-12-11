# Motor de imagen de Memorias Guanacas.
# Anima fotos fijas con movimientos de cámara RÍGIDOS (nada se deforma), polvo en la luz, grano y viñeta,
# fundidos entre tomas y placas de número. Reglas del canal metidas en el código:
#   - sin paralaje por profundidad (deformaba manos y bordes)
#   - sin desenfoque agregado (solo el fondo de las placas, para que se lea el texto)
#   - zoom máximo ZOOM_MAX (más allá la foto se amplía por encima de su resolución y se ve blanda)
import os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
        img = cv2.imread(os.path.join(carpeta_imagenes, d["img"] + ".jpg"))
        if img is None: raise FileNotFoundError(d["img"])
        self.src = img.astype(np.float32) / 255.0
        self.sh, self.sw = img.shape[:2]
        self.epoca = d.get("tipo") == "E"
        self.polvo = Polvo(abs(hash(d["img"])) % 1000) if self.epoca else None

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
        return out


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


def placa(L, numero, titulo, fondo, t, dur):
    """Placa de número: fondo desenfocado y oscurecido + '#12' + nombre de la comida."""
    a_in = suave(t / 0.6)
    bg = cv2.GaussianBlur(fondo, (0, 0), 18) * 0.45
    im = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    esc = L.W / 1920 if L.W > L.H else L.W / 1300
    fn = fuente("PlayfairDisplay[wght].ttf", int(230 * esc), 700)
    ft = fuente("PlayfairDisplay-Italic[wght].ttf", int(96 * esc), 500)
    dy = int(14 * (1 - a_in)); y0 = L.H * 0.28
    txt = "#" + str(numero)
    bw = dr.textbbox((0, 0), txt, font=fn)[2]; dr.text(((L.W - bw) / 2, y0 + dy), txt, font=fn, fill=(245, 222, 179, 255))
    bw = dr.textbbox((0, 0), titulo, font=ft)[2]; dr.text(((L.W - bw) / 2, y0 + 290 * esc + dy), titulo, font=ft, fill=(250, 244, 232, 255))
    ln = int(260 * esc * suave((t - 0.2) / 0.8)); yl = y0 + 435 * esc + dy
    dr.line([(L.W / 2 - ln, yl), (L.W / 2 + ln, yl)], fill=(245, 222, 179, 200), width=2)
    sh = np.array(im.filter(ImageFilter.GaussianBlur(10)), np.float32) / 255; tx = np.array(im, np.float32) / 255
    out = bg * (1 - sh[..., 3:] * 0.6)
    return out * (1 - tx[..., 3:]) + tx[..., [2, 1, 0]] * tx[..., 3:]


def render(plan, carpeta_imagenes, salida, total, desde=0.0, hasta=None, ancho=1920, alto=1080, extra=None,
           crf=18, maxrate=None):
    """plan: lista de tomas {img, tipo, t0, t1, fade, z, c0, c1, rot} y placas {placa:[num, titulo], img, ...}.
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
            if k not in cache: cache[k] = Toma(s, carpeta_imagenes, L)
            tm = cache[k]; fade = s.get("fade", 0.5)
            lt = t - (s["t0"] - fade); dur = s["t1"] - s["t0"] + fade
            f = tm.frame(lt, dur)
            if "placa" in s: f = placa(L, s["placa"][0], s["placa"][1], f, lt, dur)
            f = grado(L, f, tm.epoca, fi)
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
