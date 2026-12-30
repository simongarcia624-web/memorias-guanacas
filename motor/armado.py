# Arma la línea de tiempo de un video: voz elegida de cada sección + tomas ancladas a frases + placas + anuncios.
# Entrada: videos/<id>/video.json (guion visual aprobado) y videos/<id>/voz_elegida.json (toma de voz por sección).
# Medios: carpeta con voz/<seccion>_t<k>.wav, voz/<seccion>_t<k>.palabras.json, voz/anuncios/<seccion>.wav, imagenes/<img>.jpg
import json, os, re, wave, difflib, unicodedata, subprocess
import numpy as np
from .estilo import movimiento
from .quiz import tictac

SR = 48000
COLA = 0.9        # silencio al final de cada sección
PAUSA_MAX = 0.55  # pausas más largas que esto se acortan (Simon: ritmo ágil, sin pausas largas)
TEMPO = 1.06      # voz un 6 % más rápida, sin cambiar el tono
TOMA_MAX = 10.5   # tomas más largas se parten con planos de detalle
TOMA_MIN = 1.3    # tomas más cortas se unen a la anterior
PAD_SON = 0.35    # silencio antes y después de un momento de sonido original


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-zñ ]", " ", s).split()


def _igual(a, b):
    return a == b or (len(b) > 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8) or (len(a) > len(b) + 3 and a.endswith(b))


def anclar(palabras, frase, desde=0):
    """Índice y tiempo de la primera aparición de `frase` (tolera acentos y una palabra distinta cada tres)."""
    flat = [(x, i) for i, p in enumerate(palabras) for x in norm(p["w"])]
    q = norm(frase)
    for tol in (0, len(q) // 3):   # primero la coincidencia completa ("Yo, de Nejapa" no debe caer en "Yo, de Cojutepeque")
        for k in range(len(flat) - len(q) + 1):
            if flat[k][1] < desde: continue
            if _igual(flat[k][0], q[0]) and sum(not _igual(flat[k + j][0], q[j]) for j in range(len(q))) <= tol:
                return palabras[flat[k][1]]["a"], flat[k][1]
    raise ValueError(f"No encontré la frase de anclaje: «{frase}»")


def fin_frase(palabras, frase, desde=0, exacto=False):
    """Tiempo en que termina `frase` (última palabra) e índice de esa palabra."""
    _, i = anclar(palabras, frase, desde); n = len(norm(frase)); k = i; c = 0
    while k < len(palabras):
        c += len(norm(palabras[k]["w"])) or 1
        if c >= n: break
        k += 1
    k = min(k, len(palabras) - 1)
    for e in range(k, k if exacto else min(k + 6, len(palabras))):   # llegar al final de la oración
        if re.search(r'[.!?"”»]$', palabras[e]["w"]): k = e; break
    return palabras[k]["b"], k


def audio_clip(ruta, desde, dur):
    """Audio original de un clip (mono 48 kHz) con fundidos cortos."""
    tmp = f"/tmp/_sonido_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{desde:.3f}", "-t", f"{dur:.3f}", "-i", ruta, "-vn", "-ac", "1",
                    "-ar", str(SR), "-af", "afade=t=in:d=0.05,areverse,afade=t=in:d=0.12,areverse", tmp], check=True)
    return leer_wav(tmp)


def leer_wav(ruta):
    with wave.open(ruta) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    if ch == 2: x = x.reshape(-1, 2).mean(1)
    return np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x).astype(np.float32)


def silencios(x, minimo=0.10):
    """Tramos (inicio, fin) en segundos donde de verdad no hay voz, medidos en el audio (no con los tiempos de Whisper)."""
    n = int(0.01 * SR); m = len(x) // n
    if m < 3: return []
    e = np.sqrt(np.mean(x[:m * n].reshape(m, n) ** 2, axis=1)); e = np.convolve(e, np.ones(3) / 3, "same")
    umbral = max(0.0015, 0.045 * float(np.percentile(e, 90)))
    res, ini = [], None
    for i, q in enumerate(list(e < umbral) + [False]):
        if q and ini is None: ini = i
        elif not q and ini is not None:
            if (i - ini) * 0.01 >= minimo: res.append((ini * 0.01, i * 0.01))
            ini = None
    return res


def comprimir_pausas(x, pal, pmax=PAUSA_MAX):
    """Acorta las pausas largas cortando solo dentro del silencio real, con un empalme de 10 ms: nunca muerde una palabra."""
    m = pmax / 2; k = int(0.01 * SR)
    cortes = [(a + m, b - m) for a, b in silencios(x) if b - a > pmax + 0.04 and a > 0.05 and b < len(x) / SR - 0.05]
    y, pos = [], 0
    for c0, c1 in cortes: y.append(x[pos:int(c0 * SR)]); pos = int(c1 * SR)
    y.append(x[pos:]); sal = y[0].copy()
    for z in y[1:]:
        z = z.copy(); r = np.linspace(0, 1, k, dtype=np.float32)
        if len(sal) > k and len(z) > k: sal[-k:] *= 1 - r; z[:k] *= r
        sal = np.concatenate([sal, z])
    def mapa(t):
        q = 0.0
        for c0, c1 in cortes:
            if t >= c1: q += c1 - c0
            elif t > c0: return c0 - q
        return t - q
    return sal, [{"w": p["w"], "a": mapa(p["a"]), "b": mapa(p["b"])} for p in pal]


def corte_en_silencio(x, fin, sig):
    """Punto para cortar la voz después de una oración: el medio del silencio real más cercano entre `fin` y la palabra siguiente."""
    c = [(a, b) for a, b in silencios(x, 0.08) if b > fin - 0.35 and a < max(sig, fin) + 0.45]
    if not c: return fin + 0.12
    a, b = max(c, key=lambda s: min(s[1] - s[0], 0.6) - 0.5 * abs((s[0] + s[1]) / 2 - (fin + max(sig, fin)) / 2))
    return a + min(0.3, (b - a) / 2)


def voz_seccion(medios, sec, eleccion, tempo=TEMPO, pmax=PAUSA_MAX):
    """Audio de la voz de una sección (acelerada, recortada y con pausas acortadas) y sus palabras con tiempos."""
    base = os.path.join(medios, "voz", f"{sec['id']}_t{eleccion['toma']}")
    pal = json.load(open(base + ".palabras.json", encoding="utf-8"))
    ruta = base + ".wav"
    if tempo != 1.0:
        tmp = f"/tmp/_tempo_{os.getpid()}_{sec['id']}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ruta, "-af", f"atempo={tempo}", "-ar", str(SR), "-ac", "1", tmp], check=True)
        ruta = tmp; pal = [dict(p, a=p["a"] / tempo, b=p["b"] / tempo) for p in pal]
    x = leer_wav(ruta)
    if eleccion.get("recorte"):
        _, i = anclar(pal, eleccion["recorte"]); pal = pal[i:]
    for ini_f, fin_f in eleccion.get("quitar", []):   # sacar oraciones: desde `ini_f` hasta justo antes de `fin_f`
        _, i = anclar(pal, ini_f); _, j = anclar(pal, fin_f, i)
        c0, c1 = [max((q for q in silencios(x, 0.08) if q[0] < pal[k]["a"] + 0.15 and q[1] > pal[k]["a"] - 0.6), key=lambda q: q[1] - q[0]) for k in (i, j)]
        c0 = min(c0[0] + 0.25, sum(c0) / 2); c1 = max(c1[1] - 0.25, sum(c1) / 2)
        x = np.concatenate([x[:int(c0 * SR)], x[int(c1 * SR):]])
        pal = pal[:i] + [dict(q, a=q["a"] - (c1 - c0), b=q["b"] - (c1 - c0)) for q in pal[j:]]
    x, pal = comprimir_pausas(x, pal, pmax)
    ini = max(0.0, pal[0]["a"] - 0.15)
    if not eleccion.get("recorte"):          # empezar donde empieza el SONIDO: Whisper marca "1957" recién en "…y siete" y se comía "mil novecientos"
        s = silencios(x, 0.05); ini = min(ini, max(0.0, s[0][1] - 0.12) if s and s[0][0] < 0.05 else 0.0)
    if eleccion.get("recorte"):              # empezar en el silencio que hay antes de la frase
        s = [q for q in silencios(x, 0.08) if q[0] < pal[0]["a"] + 0.1 and q[1] > pal[0]["a"] - 0.5]
        if s: ini = max(s[-1][0], s[-1][1] - 0.12)
    fin = pal[-1]["b"] + 0.4
    for a, b in silencios(x, 0.08):          # si la última palabra sigue sonando, esperar al silencio
        if b > pal[-1]["b"] and a > pal[-1]["b"] - 0.3: fin = max(a + 0.3, pal[-1]["b"]); break
    x = x[int(ini * SR):int(fin * SR)].copy()
    x[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR), dtype=np.float32)
    return x, [{"w": p["w"], "a": p["a"] - ini, "b": p["b"] - ini} for p in pal]


def alinear_texto(texto, pal):
    """Palabras del GUION (bien escritas) con los tiempos de la transcripción."""
    tok = texto.split(); a = [" ".join(norm(p["w"])) for p in pal]; b = [" ".join(norm(w)) for w in tok]
    res = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            res += [(tok[j], pal[i]["a"], pal[i]["b"]) for i, j in zip(range(i1, i2), range(j1, j2))]
        elif op in ("replace", "insert"):
            ta = pal[i1 - 1]["b"] if i1 > 0 else pal[0]["a"]; tb = pal[i2]["a"] if i2 < len(pal) else pal[-1]["b"]
            n = j2 - j1
            res += [(tok[j], ta + (tb - ta) * q / n, ta + (tb - ta) * (q + 1) / n) for q, j in enumerate(range(j1, j2))]
    return res


def armar(video, elegida, medios):
    """Devuelve (plan de tomas, audio mono 48 kHz, duración, palabras del guion con tiempo absoluto por sección).
    En las secciones numeradas el texto empieza con el anuncio ("Número diez: los vientos de octubre.") y la placa
    se ve mientras el narrador lo dice, hasta la primera toma anclada."""
    cfg = video.get("voz", {}); tempo = cfg.get("tempo", TEMPO); pmax = cfg.get("pausa_max", PAUSA_MAX)
    plan, audio, palabras_abs, t = [], [], {}, 0.0
    for sec in video["secciones"]:
        voz, pal = voz_seccion(medios, sec, elegida[sec["id"]], tempo, pmax)
        hay_placa = sec.get("numero") is not None
        off = 0.3 if hay_placa else 0.0
        # momentos [SUENA]: el narrador calla y suena el clip original
        sonidos, j, tras_resp = [], 0, None
        rms_voz = float(np.sqrt(np.mean(voz[np.abs(voz) > 0.02] ** 2))) if np.any(np.abs(voz) > 0.02) else 0.1
        for so in sec.get("sonidos", []):
            if not so.get("clip") and not so.get("cadena"): continue
            if so.get("cadena"): so = dict(so, dur=sum(e["dur"] for e in so["cadena"]) + 0.3 * (len(so["cadena"]) - 1))
            if so.get("al_inicio"): fin = -0.12
            else:
                if so.get("tras"): _, j = anclar(pal, so["tras"], j)
                fin, j = fin_frase(pal, so["despues"], j, so.get("exacto", False))
            sig = pal[j + 1]["a"] if not so.get("al_inicio") and j + 1 < len(pal) else fin + 0.3
            corte = 0.0 if so.get("al_inicio") else max(0.0, min(corte_en_silencio(voz, fin, sig), len(voz) / SR)); hueco = PAD_SON * 2 + so["dur"]
            voz = np.concatenate([voz[:int(corte * SR)], np.zeros(int(hueco * SR), np.float32), voz[int(corte * SR):]])
            pal = [dict(p, a=p["a"] + hueco, b=p["b"] + hueco) if (p["a"] + p["b"]) / 2 > corte else p for p in pal]
            sonidos = [dict(s, c=s["c"] + hueco if s["c"] > corte else s["c"]) for s in sonidos]
            sonidos.append(dict(so, c=corte, h=hueco)); j += 1
            if so.get("cadena") and tras_resp is None: tras_resp = j
        total = off + len(voz) / SR + COLA
        pista = np.zeros(int(total * SR), np.float32); pista[int(off * SR):int(off * SR) + len(voz)] = voz
        huecos = []
        for so in sonidos:
            a0 = t + off + so["c"]; t0 = a0 + 0.15; t1 = a0 + so["h"] - 0.1; fade = 0.3
            if so.get("cadena"):
                pos = a0 + PAD_SON; ant = t0
                for n_, e in enumerate(so["cadena"]):
                    fin_ = t1 if n_ == len(so["cadena"]) - 1 else pos + e["dur"] + 0.15
                    if e.get("tictac"): x = tictac(e["dur"]) * min(1.0, rms_voz / 0.1)
                    else:
                        x = audio_clip(os.path.join(medios, "archivo", e["clip"] + ".mp4"), e["desde"], e["dur"])
                        x = x * (rms_voz * 0.9 / (float(np.sqrt(np.mean(x ** 2))) or 1.0)) * 10 ** (e.get("ganancia_db", 0) / 20)
                    k = int((pos - t) * SR); pista[k:k + len(x)] += x[:len(pista) - k]
                    v_ = dict(e.get("vista") or dict(tipo="A", clip=e["clip"], desde=max(0.0, e["desde"] - (pos - ant))))
                    if v_["tipo"] != "A": v_.update({q: z for q, z in movimiento(v_).items() if q not in v_})
                    v_.update({q: e[q] for q in ("quiz", "tapa", "resuelta", "quiz_fijo", "con_opciones", "rotulo", "recorte", "marco", "cy", "caja") if q in e})
                    if e.get("tictac"): v_.update(cuenta=e["dur"], cuenta_t0=pos)
                    huecos.append((ant, fin_, dict(v_, t0=ant, t1=fin_, fade=0.0 if e.get("corte_seco") else 0.25, sonido=True)))
                    ant = fin_; pos += e["dur"] + 0.3
                continue
            ini = max(0.0, so["desde"] - (PAD_SON - 0.15 + fade))
            x = audio_clip(os.path.join(medios, "archivo", so["clip"] + ".mp4"), so["desde"], so["dur"])
            rms = float(np.sqrt(np.mean(x ** 2))) or 1.0
            x = x * (rms_voz * 0.9 / rms) * 10 ** (so.get("ganancia_db", 0) / 20)
            k = int((t0 - fade + (so["desde"] - ini) - t) * SR); pista[k:k + len(x)] += x[:len(pista) - k]
            vclip = so.get("video", so["clip"]); vini = so.get("video_desde", ini if vclip == so["clip"] else 0.0)
            huecos.append((t0, t1, dict(clip=vclip, tipo="A", desde=vini, t0=t0, t1=t1, fade=fade, sonido=True,
                                        **{q: so[q] for q in ("rotulo", "recorte", "cy", "marco", "caja") if q in so})))
        if huecos and t + total - huecos[-1][1] < 1.6:     # si la sección termina con un sonido, su imagen queda hasta el final
            h0, h1, dd = huecos[-1]; huecos[-1] = (h0, t + total, dict(dd, t1=t + total))
        idx, tiempos = 0, []
        for tm in sec["tomas"]:
            if tm.get("resuelta") and tras_resp is not None: idx = max(idx, tras_resp)   # la respuesta se busca después de la espera
            if tm.get("frase"):
                x, idx = anclar(pal, tm["frase"], idx); tiempos.append(t + off + max(0.0, x - 0.25))
            else: tiempos.append(t + off)
        plan_sec = []
        if hay_placa:
            fin = tiempos[0] if tiempos and tiempos[0] > t + off + 1.0 else t + off + 2.7
            for p_ in pal[:14]:                      # la placa queda hasta que termina el título hablado
                if re.search(r'[.!?:]$', p_["w"]) and p_ is not pal[0] and p_ is not pal[1]:
                    fin = max(fin, t + off + p_["b"] + 0.8); break
            tiempos[0] = fin
            pimg = sec.get("placa_img") or next((q["img"] for q in sec["tomas"] if q.get("img")), None)
            ptipo = "F" if os.path.exists(os.path.join(medios, "archivo", f"{pimg}.jpg")) else "C"
            plan_sec.append(dict(img=pimg, tipo=ptipo, t0=t, t1=fin, fade=0.0,
                             placa=[sec["numero"], sec["titulo"]], z=[1.05, 1.12]))
        for i, tm in enumerate(sec["tomas"]):
            d = dict(tm); d.pop("frase", None); d.pop("prompt", None); d.pop("prompt_animacion", None)
            d.update(t0=tiempos[i], t1=tiempos[i + 1] if i + 1 < len(sec["tomas"]) else t + total)
            d.setdefault("fade", 0.4 if tm["tipo"] == "A" else 0.5)
            if d.get("quiz"):                        # tiempos fijos del cartel (aunque la toma se parta en planos)
                d["quiz_desde"] = tiempos[i]
                if d.get("quiz_dur"): d["quiz_hasta"] = tiempos[i] + d["quiz_dur"]
                if d.get("opc_frase"): d["opc_t"] = t + off + anclar(pal, d.pop("opc_frase"))[0] - 0.15
            if tm["tipo"] != "A": d.update(movimiento(tm))
            if tm.get("animar") and os.path.exists(os.path.join(medios, "animadas", tm["img"] + ".mp4")): d["animada"] = True
            plan_sec.append(d)
        for h0, h1, dd in huecos:
            nuevo = []
            for d in plan_sec:
                if d["t1"] <= h0 or d["t0"] >= h1: nuevo.append(d)
                elif d["t0"] < h0 and d["t1"] > h1:
                    a = dict(d, t1=h0); b = dict(d, t0=h1, fade=0.3)
                    if d.get("tipo") == "A": b["desde"] = d.get("desde", 0.0)   # el clip vuelve a empezar (puede ser más corto que la toma)
                    nuevo += [a, b]
                elif d["t0"] < h0: nuevo.append(dict(d, t1=h0))
                elif d["t1"] > h1: nuevo.append(dict(d, t0=h1))
            plan_sec = sorted(nuevo + [dd], key=lambda s: s["t0"])
        # restos de menos de 1 s que deja un sonido: se sacan y la toma anterior se estira
        limpio = []
        for d in plan_sec:
            corta = d["t1"] - d["t0"] < (0.4 if "placa" in d else 1.0)   # una placa partida por un sonido no vuelve por un cuadro
            if corta and not d.get("sonido") and limpio:
                limpio[-1]["t1"] = max(limpio[-1]["t1"], d["t1"]); continue
            limpio.append(d)
        if len(limpio) > 1 and limpio[0]["t1"] - limpio[0]["t0"] < 0.6 and "placa" not in limpio[0]:   # resto antes de un sonido al inicio
            limpio[1]["t0"] = limpio[0]["t0"]; limpio.pop(0)
        for a_, b_ in zip(limpio, limpio[1:]):
            if b_["t0"] > a_["t1"]: a_["t1"] = b_["t0"]
        plan_sec = limpio
        for a_, b_ in zip(plan_sec, plan_sec[1:]):          # la respuesta sigue en pantalla aunque cambie la imagen
            if a_.get("resuelta") and a_.get("quiz_hasta", 0) > a_["t1"] + 0.2 and not b_.get("quiz") and not b_.get("sonido"):
                b_.update({k_: a_[k_] for k_ in ("quiz", "resuelta", "quiz_hasta", "quiz_desde")}, quiz_fijo=True)
        plan += plan_sec
        palabras_abs[sec["id"]] = [(w, t + off + a, t + off + b) for w, a, b in alinear_texto(sec["texto"], pal)]
        audio.append(pista); t += total
    audio = np.concatenate(audio)
    plan = _ajustar_duraciones(plan)
    return plan, audio, t, palabras_abs


def _ajustar_duraciones(plan):
    unidas = []
    for s in plan:
        if "placa" not in s and not s.get("sonido") and s["t1"] - s["t0"] < TOMA_MIN and unidas and "placa" not in unidas[-1] and not unidas[-1].get("sonido"):
            unidas[-1]["t1"] = s["t1"]; continue
        unidas.append(s)
    final = []
    for s in unidas:
        d = s["t1"] - s["t0"]
        if "placa" in s or s["tipo"] == "A" or s.get("animada") or s.get("quiz") or s.get("sonido") or d <= TOMA_MAX: final.append(s); continue
        n = 2 if d <= 15 else 3; paso = d / n; cx, cy = s.get("detalle") or [0.5, 0.55]
        for i in range(n):
            q = dict(s); q["t0"] = s["t0"] + i * paso; q["t1"] = s["t0"] + (i + 1) * paso
            if i > 0:  # plano de detalle de la misma foto (corte a un acercamiento, nunca más de 1.4)
                q.update(z=[1.32, 1.4] if i == 1 else [1.28, 1.2], c0=[cx, cy], c1=[cx + (0.03 if i == 1 else -0.03), cy], rot=[0, 0], fade=0.35)
            final.append(q)
    return final


def guardar_audio(audio, salida):
    """WAV estéreo normalizado a −14 LUFS con ganancia fija (sin compresión dinámica) y limitador."""
    tmp = salida + ".tmp.wav"
    x = np.stack([audio] * 2, 1)
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = -14.0 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:level=false", salida], check=True)
    os.remove(tmp)
