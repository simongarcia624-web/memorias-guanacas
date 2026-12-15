# Arma la línea de tiempo de un video: voz elegida de cada sección + tomas ancladas a frases + placas + anuncios.
# Entrada: videos/<id>/video.json (guion visual aprobado) y videos/<id>/voz_elegida.json (toma de voz por sección).
# Medios: carpeta con voz/<seccion>_t<k>.wav, voz/<seccion>_t<k>.palabras.json, voz/anuncios/<seccion>.wav, imagenes/<img>.jpg
import json, os, re, wave, difflib, unicodedata, subprocess, tempfile
import numpy as np
from .estilo import movimiento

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
    for k in range(len(flat) - len(q) + 1):
        if flat[k][1] < desde: continue
        if _igual(flat[k][0], q[0]) and sum(not _igual(flat[k + j][0], q[j]) for j in range(len(q))) <= len(q) // 3:
            return palabras[flat[k][1]]["a"], flat[k][1]
    raise ValueError(f"No encontré la frase de anclaje: «{frase}»")


def fin_frase(palabras, frase, desde=0):
    """Tiempo en que termina `frase` (última palabra) e índice de esa palabra."""
    _, i = anclar(palabras, frase, desde); n = len(norm(frase)); k = i; c = 0
    while k < len(palabras):
        c += len(norm(palabras[k]["w"])) or 1
        if c >= n: break
        k += 1
    k = min(k, len(palabras) - 1)
    for e in range(k, min(k + 6, len(palabras))):   # llegar al final de la oración
        if re.search(r'[.!?"”»]$', palabras[e]["w"]): k = e; break
    return palabras[k]["b"], k


def audio_clip(ruta, desde, dur):
    """Audio original de un clip (mono 48 kHz) con fundidos cortos."""
    tmp = os.path.join(tempfile.gettempdir(), "_sonido.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{desde:.3f}", "-t", f"{dur:.3f}", "-i", ruta, "-vn", "-ac", "1",
                    "-ar", str(SR), "-af", "afade=t=in:d=0.12,areverse,afade=t=in:d=0.25,areverse", tmp], check=True)
    return leer_wav(tmp)


def leer_wav(ruta):
    with wave.open(ruta) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    if ch == 2: x = x.reshape(-1, 2).mean(1)
    return np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x).astype(np.float32)


def comprimir_pausas(x, pal, pmax=PAUSA_MAX):
    cortes = [(a["b"] + pmax / 2, b["a"] - pmax / 2) for a, b in zip(pal[:-1], pal[1:]) if b["a"] - a["b"] > pmax]
    trozos, pos = [], 0.0
    for c0, c1 in cortes: trozos.append(x[int(pos * SR):int(c0 * SR)]); pos = c1
    trozos.append(x[int(pos * SR):])
    def mapa(t):
        q = 0.0
        for c0, c1 in cortes:
            if t >= c1: q += c1 - c0
            elif t > c0: return c0 - q
        return t - q
    return np.concatenate(trozos), [{"w": p["w"], "a": mapa(p["a"]), "b": mapa(p["b"])} for p in pal]


def voz_seccion(medios, sec, eleccion, tempo=TEMPO, pmax=PAUSA_MAX):
    """Audio de la voz de una sección (acelerada, recortada y con pausas acortadas) y sus palabras con tiempos."""
    base = os.path.join(medios, "voz", f"{sec['id']}_t{eleccion['toma']}")
    pal = json.load(open(base + ".palabras.json", encoding="utf-8"))
    ruta = base + ".wav"
    if tempo != 1.0:
        tmp = os.path.join(tempfile.gettempdir(), f"_tempo_{sec['id']}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ruta, "-af", f"atempo={tempo}", "-ar", str(SR), "-ac", "1", tmp], check=True)
        ruta = tmp; pal = [dict(p, a=p["a"] / tempo, b=p["b"] / tempo) for p in pal]
    x = leer_wav(ruta)
    if eleccion.get("recorte"):
        _, i = anclar(pal, eleccion["recorte"]); pal = pal[i:]
    x, pal = comprimir_pausas(x, pal, pmax)
    ini = max(0.0, pal[0]["a"] - 0.15)
    x = x[int(ini * SR):int((pal[-1]["b"] + 0.4) * SR)]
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
        sonidos, j = [], 0
        rms_voz = float(np.sqrt(np.mean(voz[np.abs(voz) > 0.02] ** 2))) if np.any(np.abs(voz) > 0.02) else 0.1
        for so in sec.get("sonidos", []):
            if not so.get("clip"): continue
            if so.get("al_inicio"): fin = -0.12
            else:
                if so.get("tras"): _, j = anclar(pal, so["tras"], j)
                fin, j = fin_frase(pal, so["despues"], j)
            corte = max(0.0, min(fin + 0.12, len(voz) / SR)); hueco = PAD_SON * 2 + so["dur"]
            voz = np.concatenate([voz[:int(corte * SR)], np.zeros(int(hueco * SR), np.float32), voz[int(corte * SR):]])
            pal = [dict(p, a=p["a"] + hueco, b=p["b"] + hueco) if p["a"] > fin else p for p in pal]
            sonidos = [dict(s, c=s["c"] + hueco if s["c"] > corte else s["c"]) for s in sonidos]
            sonidos.append(dict(so, c=corte, h=hueco)); j += 1
        total = off + len(voz) / SR + COLA
        pista = np.zeros(int(total * SR), np.float32); pista[int(off * SR):int(off * SR) + len(voz)] = voz
        huecos = []
        for so in sonidos:
            a0 = t + off + so["c"]; t0 = a0 + 0.15; t1 = a0 + so["h"] - 0.1; fade = 0.3
            ini = max(0.0, so["desde"] - (PAD_SON - 0.15 + fade))
            x = audio_clip(os.path.join(medios, "archivo", so["clip"] + ".mp4"), so["desde"], so["dur"])
            rms = float(np.sqrt(np.mean(x ** 2))) or 1.0
            x = x * (rms_voz * 0.9 / rms) * 10 ** (so.get("ganancia_db", 0) / 20)
            k = int((t0 - fade + (so["desde"] - ini) - t) * SR); pista[k:k + len(x)] += x[:len(pista) - k]
            vclip = so.get("video", so["clip"]); vini = so.get("video_desde", ini if vclip == so["clip"] else 0.0)
            huecos.append((t0, t1, dict(clip=vclip, tipo="A", desde=vini, t0=t0, t1=t1, fade=fade, sonido=True,
                                        **{q: so[q] for q in ("rotulo", "recorte", "cy", "marco", "caja") if q in so})))
        idx, tiempos = 0, []
        for tm in sec["tomas"]:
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
            pimg = sec.get("placa_img") or sec["tomas"][0].get("img")
            ptipo = "F" if os.path.exists(os.path.join(medios, "archivo", f"{pimg}.jpg")) else "C"
            plan_sec.append(dict(img=pimg, tipo=ptipo, t0=t, t1=fin, fade=0.0,
                             placa=[sec["numero"], sec["titulo"]], z=[1.05, 1.12]))
        for i, tm in enumerate(sec["tomas"]):
            d = dict(tm); d.pop("frase", None); d.pop("prompt", None); d.pop("prompt_animacion", None)
            d.update(t0=tiempos[i], t1=tiempos[i + 1] if i + 1 < len(sec["tomas"]) else t + total)
            d.setdefault("fade", 0.4 if tm["tipo"] == "A" else 0.5)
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
            cola = d is plan_sec[-1] and limpio and limpio[-1].get("sonido")   # la sección termina en un sonido: no volver a la toma
            if d["t1"] - d["t0"] < (1.4 if cola else 1.0) and "placa" not in d and not d.get("sonido") and limpio:
                limpio[-1]["t1"] = max(limpio[-1]["t1"], d["t1"]); continue
            limpio.append(d)
        for a_, b_ in zip(limpio, limpio[1:]):
            if b_["t0"] > a_["t1"]: a_["t1"] = b_["t0"]
        plan_sec = limpio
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
        if "placa" in s or s["tipo"] == "A" or s.get("animada") or d <= TOMA_MAX: final.append(s); continue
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
