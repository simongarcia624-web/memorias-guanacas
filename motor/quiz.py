# Capa de preguntas (video 13): pregunta en pantalla, opciones, contador con tictac, respuesta y marcador.
# Una toma lleva "quiz": {"n":5,"total":30,"pregunta":"…","opciones":["Comalapa",…],"correcta":1,"tapa":[[x0,y0,x1,y1]],"tapa_texto":"?"}
#   + "cuenta": 10 en la toma de espera (la pone el armado) o "resuelta": true en la de la respuesta.
# Nada importante en el 14 % de abajo: la mitad del público usa subtítulos.
import math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

SR = 48000
AMA, CREMA, OSC, VERDE, ROJO = (255, 214, 102), (250, 246, 238), (14, 17, 20), (46, 139, 87), (196, 58, 44)


def tictac(seg):
    """Reloj de pared: tic y tac alternados cada medio segundo; los últimos 3 s más firmes, y una campanita al final."""
    x = np.zeros(int((seg + 0.0) * SR), np.float32); r = np.random.default_rng(5)
    def golpe(f, amp, d=0.045):
        n = int(d * SR); t = np.arange(n) / SR
        return amp * (np.sin(2 * np.pi * f * t) * np.exp(-t * 95) + 0.55 * np.sin(2 * np.pi * f * 2.71 * t) * np.exp(-t * 150) + 0.35 * r.standard_normal(n) * np.exp(-t * 420))
    k = 0; t = 0.05
    while t < seg - 0.45:
        g = golpe(1450 if k % 2 == 0 else 1080, 0.30 if seg - t > 3.05 else 0.42); a = int(t * SR); x[a:a + len(g)] += g[:len(x) - a]
        t += 0.5; k += 1
    n = int(0.42 * SR); tt = np.arange(n) / SR; c = 0.30 * (np.sin(2 * np.pi * 1318 * tt) + 0.5 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 9) * np.minimum(1, (0.42 - tt) / 0.06)
    a = len(x) - n; x[a:] += c.astype(np.float32)
    return x


def _f(fuente, tam): return fuente("WorkSans-Bold.ttf", tam)


def _lineas(dr, texto, f, ancho):
    out, cur = [], ""
    for p in texto.split():
        q = (cur + " " + p).strip()
        if dr.textlength(q, font=f) > ancho and cur: out.append(cur); cur = p
        else: cur = q
    return out + [cur]


_c = {}
def _panel(L, fuente, q, estado):
    k = (id(L), str(q), estado)
    if k in _c: return _c[k]
    im = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if q.get("cartel"):                       # marcador / niveles
        g = _f(fuente, 132); ls = _lineas(dr, q["cartel"], g, L.W - 300); alto = len(ls) * 150 + (92 if q.get("sub") else 0); y = int(L.H * 0.43 - alto / 2)
        dr.rounded_rectangle((120, y - 56, L.W - 120, y + alto + 50), 26, fill=OSC + (226,)); dr.rectangle((120, y - 20, 134, y + alto + 14), fill=AMA + (255,))
        for l in ls: dr.text(((L.W - dr.textlength(l, font=g)) / 2, y), l, font=g, fill=AMA + (255,)); y += 150
        if q.get("sub"):
            s = _f(fuente, 62); dr.text(((L.W - dr.textlength(q["sub"], font=s)) / 2, y + 8), q["sub"], font=s, fill=CREMA + (255,))
    else:
        fp = _f(fuente, 62); fn = _f(fuente, 46); x0, y0 = 64, 56
        chip = f'{q["n"]} de {q["total"]}'; cw = dr.textlength(chip, font=fn) + 52
        dr.rounded_rectangle((x0, y0, x0 + cw, y0 + 72), 14, fill=AMA + (255,)); dr.text((x0 + 26, y0 + 8), chip, font=fn, fill=OSC + (255,))
        y = y0 + 90; ls = _lineas(dr, q["pregunta"], fp, q.get("ancho", L.W - 520))
        an = max(dr.textlength(l, font=fp) for l in ls) + 72
        dr.rounded_rectangle((x0, y, x0 + an, y + len(ls) * 78 + 38), 18, fill=OSC + (222,)); dr.rectangle((x0, y + 18, x0 + 10, y + len(ls) * 78 + 20), fill=AMA + (255,))
        for i, l in enumerate(ls): dr.text((x0 + 38, y + 12 + i * 78), l, font=fp, fill=CREMA + (255,))
        y += len(ls) * 78 + 62; fo = _f(fuente, 60); resp = estado == "resuelta"
        if q.get("opciones") and estado != "pregunta":
            for i, o in enumerate(q["opciones"]):
                ok = i == q["correcta"]; w = dr.textlength(o, font=fo) + 190
                col = OSC + (222,) if not resp else (VERDE + (242,) if ok else OSC + (120,)); tx = CREMA + ((255,) if not resp or ok else (120,))
                dr.rounded_rectangle((x0, y, x0 + w, y + 92), 18, fill=col)
                dr.ellipse((x0 + 14, y + 12, x0 + 82, y + 80), fill=(AMA if not resp or ok else (120, 112, 90)) + (255 if not resp or ok else 130,))
                l = "ABC"[i]; dr.text((x0 + 48 - dr.textlength(l, font=fn) / 2, y + 18), l, font=fn, fill=OSC + (255,)); dr.text((x0 + 108, y + 10), o, font=fo, fill=tx); y += 108
        elif resp and q.get("respuesta"):
            fr = _f(fuente, 84); w = dr.textlength(q["respuesta"], font=fr) + 84
            dr.rounded_rectangle((x0, y, x0 + w, y + 122), 20, fill=VERDE + (244,)); dr.text((x0 + 42, y + 10), q["respuesta"], font=fr, fill=(255, 255, 255, 255))
    a = np.array(im, np.float32) / 255; _c[k] = (a[..., [2, 1, 0]], a[..., 3:])
    if len(_c) > 12: _c.pop(next(iter(_c)))
    return _c[k]


def tapar(f, cajas, fuente):
    """Tapa la respuesta en la imagen: recuadro oscuro con un signo de pregunta (posición en fracciones de pantalla)."""
    H, W = f.shape[:2]; f = f.copy()
    for x0, y0, x1, y1 in cajas:
        a, b, c, d = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H); m = np.zeros((H, W), np.uint8); r = min(18, (d - b) // 3)
        cv2.rectangle(m, (a + r, b), (c - r, d), 255, -1); cv2.rectangle(m, (a, b + r), (c, d - r), 255, -1)
        for p in ((a + r, b + r), (c - r, b + r), (a + r, d - r), (c - r, d - r)): cv2.circle(m, p, r, 255, -1, cv2.LINE_AA)
        al = (m.astype(np.float32) / 255)[..., None]; f = (f * (1 - al) + np.array([0.08, 0.067, 0.055], np.float32) * al).astype(np.float32)
        im = Image.new("L", (c - a, d - b), 0); dr = ImageDraw.Draw(im); ft = _f(fuente, max(24, int((d - b) * 0.72))); bb = dr.textbbox((0, 0), "?", font=ft)
        dr.text(((c - a - bb[2] - bb[0]) / 2, (d - b - bb[3] - bb[1]) / 2), "?", font=ft, fill=255); g = (np.array(im, np.float32) / 255)[..., None]
        reg = f[b:d, a:c]; g = g[:reg.shape[0], :reg.shape[1]]; f[b:d, a:c] = reg * (1 - g) + np.array(AMA[::-1], np.float32) / 255 * g
    return f


def dibujar(L, fuente, f, s, lt, t):
    q = s["quiz"]; cuenta = s.get("cuenta"); res = s.get("resuelta")
    estado = "resuelta" if res else ("cuenta" if cuenta or s.get("con_opciones") else "pregunta")
    if q.get("tapa") and not res and not q.get("cartel"): f = tapar(f, q["tapa"], fuente)
    ini = s.get("quiz_desde", s["t0"]); u = 1.0 if s.get("quiz_fijo") else min(1.0, max(0.0, (t - ini) / 0.3))
    if res and s.get("quiz_hasta") is not None: u *= min(1.0, max(0.0, (s["quiz_hasta"] - t) / 0.35))
    if u > 0:
        rgb, a = _panel(L, fuente, q, estado); f = f * (1 - a * u) + rgb * a * u
    if cuenta and s["cuenta_t0"] <= t < s["cuenta_t0"] + cuenta:
        r = cuenta - (t - s["cuenta_t0"]); cx, cy, R = L.W - 176, 176, 112; f = np.ascontiguousarray(f.astype(np.float32))
        m = np.zeros((L.H, L.W), np.float32); cv2.circle(m, (cx, cy), R + 16, 0.87, -1, cv2.LINE_AA); m = m[..., None]
        f = f * (1 - m) + np.array([0.078, 0.067, 0.055], np.float32) * m
        col = (0.4, 0.84, 1.0) if r > 3 else (0.24, 0.32, 0.95)
        cv2.circle(f, (cx, cy), R, (0.25, 0.25, 0.25), 15, cv2.LINE_AA)
        cv2.ellipse(f, (cx, cy), (R, R), -90, 0, 360 * r / cuenta, col, 15, cv2.LINE_AA)
        im = Image.new("L", (240, 200), 0); dr = ImageDraw.Draw(im); n = str(max(1, math.ceil(r - 1e-3))); ft = _f(fuente, 128); bb = dr.textbbox((0, 0), n, font=ft)
        dr.text(((240 - bb[2] - bb[0]) / 2, (200 - bb[3] - bb[1]) / 2), n, font=ft, fill=255); g = (np.array(im, np.float32) / 255)[..., None]
        reg = f[cy - 100:cy + 100, cx - 120:cx + 120]; f[cy - 100:cy + 100, cx - 120:cx + 120] = reg * (1 - g) + np.array(CREMA[::-1], np.float32) / 255 * g
    return f
