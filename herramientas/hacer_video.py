# Hace un video entero en la PC, de una sola vez: voz -> control con Whisper -> imágenes -> armado -> render -> un solo archivo.
# Uso: python hacer_video.py <video> <carpeta_de_salida> [prueba]
# Todo lo terminado se guarda: si se cierra la ventana o se corrige algo, la próxima vez hace solo lo que falta.
import multiprocessing, os, sys, json, time, wave, difflib, re, subprocess, threading, hashlib, shutil, glob
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun
from comun import RAIZ, video, medios

VID, SALIDA = sys.argv[1], sys.argv[2]; PRUEBA = "prueba" in sys.argv[3:]; ENSAYO = "ensayo" in sys.argv[3:]
NUCLEOS = os.cpu_count() or 4
OBREROS = max(2, min(8, NUCLEOS // 2 + 1)) if NUCLEOS > 2 else 2   # deja aire para usar la PC
TOMAS_MAX = 5
t_ini = time.time()


def paso(n, txt): print(f"\n[{n} de 5] {txt}   ({(time.time() - t_ini) / 60:.0f} min)", flush=True)
def huella(x): return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
def leer(r, vacio=None): return json.load(open(r, encoding="utf-8")) if os.path.exists(r) else vacio
def guardar(r, x):
    json.dump(x, open(r + ".tmp", "w", encoding="utf-8"), ensure_ascii=False); os.replace(r + ".tmp", r)


# ---------- voz ----------
def norm(s): return re.sub(r"[^a-záéíóúñü ]", " ", s.lower()).split()
def diferencias(a, b):
    ops = [(a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != "equal"]
    # los números dichos con letras salen como cifras (y se pierden al normalizar): no cuentan como error
    NUM = set("cero un uno una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veinticinco veintiocho treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento doscientos novecientos mil y con de colones centavos millones número".split())
    return [(x, y) for x, y in ops if [w for w in x if w not in NUM] or [w for w in y if w not in NUM]]


_whisper = [None]
def transcribir(ruta, txt):
    import numpy as np
    from faster_whisper import WhisperModel
    if _whisper[0] is None:
        print("  Preparando el control de voz (la primera vez baja 1,5 GB)...", flush=True)
        _whisper[0] = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=OBREROS)
    w = wave.open(ruta); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = np.interp(np.arange(0, len(x), sr / 16000), np.arange(len(x)), x).astype(np.float32)
    mejor = None
    for kw in (dict(initial_prompt=txt[:800]), dict(vad_filter=True, condition_on_previous_text=False)):
        segs, _ = _whisper[0].transcribe(x, language="es", beam_size=5, word_timestamps=True, **kw)
        pal = [{"w": q.word.strip(), "a": round(q.start, 3), "b": round(q.end, 3)} for s in segs for q in s.words]
        d = diferencias(norm(txt), norm(" ".join(p["w"] for p in pal))); malas = sum(max(len(a), len(b)) for a, b in d)
        if mejor is None or malas < mejor[0]: mejor = (malas, pal, d)
        if malas <= 0.1 * len(norm(txt)): break
    return mejor


def voz_seccion(sec, sintetizar, cortada):
    import numpy as np
    txt = sec.get("texto_voz", sec["texto"]); h = huella(txt); dv = medios(VID, "voz"); el = os.path.join(dv, f"{sec['id']}.elegida.json")
    e = leer(el)
    if e and e.get("texto") == h: return e
    n = len(norm(txt)); limite = max(2, round(0.025 * n)); pruebas, cortadas = [], []
    for k in range(1, TOMAS_MAX + 1):
        base = os.path.join(dv, f"{sec['id']}_{h}_t{k}")
        if not os.path.exists(base + ".wav"):
            x = sintetizar(txt)
            if x is None: continue
            if cortada(x):
                print(f"  {sec['id']}: toma {k} con el final cortado, pido otra", flush=True); cortadas.append((base, x)); continue
            with wave.open(base + ".tmp", "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
            os.replace(base + ".tmp", base + ".wav")
        malas, pal, d = transcribir(base + ".wav", txt)
        pruebas.append((malas, k, pal, d)); print(f"  {sec['id']}: toma {k}, {malas} palabras distintas de {n}", flush=True)
        if malas <= limite: break
    if not pruebas and cortadas:                   # todas cortadas al final: se usa la mejor con un cierre suave, en vez de frenar
        for base, x in cortadas:
            m = min(len(x), 1900); x = x.copy(); x[-m:] *= np.linspace(1, 0, m); x = np.concatenate([x, np.zeros(12000, x.dtype)])
            with wave.open(base + ".wav", "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
            malas, pal, d = transcribir(base + ".wav", txt); pruebas.append((malas + 1, int(base.rsplit("_t", 1)[1]), pal, d))
    if not pruebas: raise RuntimeError(f"Google no devolvió la voz de {sec['id']}")
    malas, k, pal, d = min(pruebas, key=lambda p: p[0])
    shutil.copyfile(os.path.join(dv, f"{sec['id']}_{h}_t{k}.wav"), os.path.join(dv, f"{sec['id']}_t{k}.wav"))
    from motor.armado import alinear_texto          # palabras del guion con los tiempos oídos: las cifras que escribe Whisper no rompen las anclas
    pal = [{"w": w, "a": round(a, 3), "b": round(max(b, a + 0.02), 3)} for w, a, b in alinear_texto(txt, pal)]
    guardar(os.path.join(dv, f"{sec['id']}_t{k}.palabras.json"), pal)
    e = dict(toma=k, texto=h, malas=malas, diferencias=[[" ".join(a), " ".join(b)] for a, b in d]); guardar(el, e); return e


def hacer_voz(v):
    if ENSAYO: return {s["id"]: voz_falsa(s) for s in v["secciones"]}
    os.environ.setdefault("PEDIDO", "videos/" + VID + "/video.json")
    import google_voz
    cfg = v["voz"]
    if not cfg.get("estilo"): cfg["estilo"] = open(os.path.join(RAIZ, "motor", "voz_estilo.txt"), encoding="utf-8").read().strip()
    cache = {}; pool = ThreadPoolExecutor(4); dv = medios(VID, "voz")
    for s in v["secciones"]:                       # la primera toma de todas se pide ya, de a cuatro
        txt = s.get("texto_voz", s["texto"]); e = leer(os.path.join(dv, f"{s['id']}.elegida.json"))
        if not (e and e.get("texto") == huella(txt)) and not os.path.exists(os.path.join(dv, f"{s['id']}_{huella(txt)}_t1.wav")):
            cache[txt] = pool.submit(google_voz.sintetizar, txt, cfg)
    def pedir(txt): return cache.pop(txt).result() if txt in cache else google_voz.sintetizar(txt, cfg)
    r = {}
    for i, s in enumerate(v["secciones"]):
        r[s["id"]] = voz_seccion(s, pedir, google_voz.cortada); print(f"  voz {i + 1}/{len(v['secciones'])} lista: {s['id']}", flush=True)
    return r


def voz_falsa(s):
    """Ensayo: una voz muda con tiempos inventados, para probar el armado sin gastar crédito."""
    import numpy as np
    t, pal = 0.1, []
    for w in s["texto"].split():
        d = 0.14 + 0.046 * len(w); pal.append({"w": w, "a": round(t, 3), "b": round(t + d, 3)}); t += d + (0.45 if w[-1] in ".?!:" else 0.12 if w[-1] == "," else 0.02)
    dv = medios(VID, "voz"); x = (np.sin(np.arange(int((t + 0.5) * 24000)) / 24000 * 2 * np.pi * 180) * 2500).astype(np.int16)
    with wave.open(os.path.join(dv, s["id"] + "_t1.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(x.tobytes())
    guardar(os.path.join(dv, s["id"] + "_t1.palabras.json"), pal); return dict(toma=1)


# ---------- imágenes ----------
def hacer_imagenes(v):
    import io
    from PIL import Image, ImageDraw
    from motor.estilo import PREFIJO
    di = medios(VID, "imagenes"); reg_r = os.path.join(di, "_prompts.json"); reg = leer(reg_r, {}); tomas = {}
    for s in v["secciones"]:
        for t in s["tomas"]:
            if t["tipo"] in "CEH" and t.get("prompt"): tomas[t["img"]] = t
        for so in s.get("sonidos", []):
            n = so.get("video", "")
            if n.startswith("v_g_"): tomas.setdefault(n[2:], todas_las_tomas.get(n[2:]))
    faltan = [n for n, t in tomas.items() if not os.path.exists(os.path.join(di, n + ".jpg")) or reg.get(n) != huella([t["tipo"], t["prompt"]])]
    print(f"  {len(tomas) - len(faltan)} ya estaban, {len(faltan)} por hacer", flush=True); candado = threading.Lock(); fallas = []
    if not ENSAYO and faltan: import google_imagenes
    def una(n):
        t = tomas[n]
        if ENSAYO:
            im = Image.new("RGB", (1920, 1080), tuple(int(60 + 12 * int(c, 16)) // 2 for c in huella(n)[:3])); ImageDraw.Draw(im).text((700, 520), n, fill="white", font_size=60)
        else:
            datos, _ = google_imagenes.generar(PREFIJO[t["tipo"]] + "\n\n" + t["prompt"])
            if not datos: return n, False
            im = Image.open(io.BytesIO(datos)).convert("RGB")
        im.save(os.path.join(di, n + ".tmp.jpg"), quality=93); os.replace(os.path.join(di, n + ".tmp.jpg"), os.path.join(di, n + ".jpg"))
        with candado: reg[n] = huella([t["tipo"], t["prompt"]]); guardar(reg_r, reg)
        return n, True
    with ThreadPoolExecutor(4) as p:
        for i, f in enumerate(as_completed([p.submit(una, n) for n in faltan])):
            n, ok = f.result(); print(f"  imagen {i + 1}/{len(faltan)}: {n}{'' if ok else '  FALLÓ'}", flush=True)
            if not ok: fallas.append(n)
    if fallas: raise RuntimeError("No salieron estas imágenes: " + ", ".join(fallas) + ". Volvé a hacer doble clic y se piden de nuevo.")
    for n in tomas:                                # imagen quieta como clip, para los momentos de sonido
        dst = os.path.join(medios(VID, "archivo"), "v_" + n + ".mp4"); org = os.path.join(di, n + ".jpg")
        if any(so.get("video") == "v_" + n for s in v["secciones"] for so in s.get("sonidos", [])) and (not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(org)):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", "9", "-i", org, "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", dst], check=True)
    hojas(sorted(os.path.join(di, n + ".jpg") for n in tomas), os.path.join(SALIDA, "revision", "imagenes"))


def hojas(fs, base, cols=6, w=426, h=240, por=36):
    from PIL import Image, ImageDraw
    os.makedirs(os.path.dirname(base), exist_ok=True)
    for k in range(0, len(fs), por):
        g = fs[k:k + por]; o = Image.new("RGB", (cols * w, ((len(g) - 1) // cols + 1) * (h + 20)), (25, 25, 25)); d = ImageDraw.Draw(o)
        for j, f in enumerate(g):
            x, y = j % cols * w, j // cols * (h + 20); o.paste(Image.open(f).convert("RGB").resize((w, h)), (x, y)); d.text((x + 4, y + h + 2), os.path.basename(f)[:-4], fill="white", font_size=15)
        o.save(f"{base}_{k // por + 1}.jpg", quality=82)


# ---------- render ----------
def parte(a):
    import cv2; cv2.setNumThreads(1)
    sys.path.insert(0, RAIZ)
    from motor.render import render
    plan, m, dst, total, d, h = a
    render(plan, m, dst + ".tmp.mp4", total, desde=d, hasta=h, crf=18, maxrate="12000k", preset="faster", hilos=1); os.replace(dst + ".tmp.mp4", dst); return dst


def hacer_render(plan, total, m, dr):
    lon = 12.0; n = max(1, round(total / lon)); cortes = [round(total * i / n * 30) / 30 for i in range(n)] + [total]
    dp = os.path.join(dr, "partes"); os.makedirs(dp, exist_ok=True); motor = huella([open(os.path.join(RAIZ, "motor", "render.py"), encoding="utf-8").read()]); trabajos, fs = [], []
    for a, b in zip(cortes, cortes[1:]):
        sub = [s for s in plan if s["t1"] > a - 1 and s["t0"] < b + 1]; med = []
        for s in sub:
            for c, e in (("archivo", ".mp4"), ("archivo", ".jpg"), ("imagenes", ".jpg")):
                r = os.path.join(m, c, (s.get("clip") or s["img"]) + e)
                if os.path.exists(r): med.append([r, int(os.path.getmtime(r))])
        f = os.path.join(dp, f"p_{huella([sub, a, b, total, med, motor])}.mp4"); fs.append(f)
        if not os.path.exists(f): trabajos.append((plan, m, f, total, a, b))
    print(f"  {n - len(trabajos)} de {n} partes ya estaban; trabajo con {OBREROS} núcleos a la vez", flush=True); t0 = time.time()
    with ProcessPoolExecutor(OBREROS, mp_context=multiprocessing.get_context("spawn")) as p:   # igual que en Windows
        for i, q in enumerate(as_completed([p.submit(parte, x) for x in trabajos])):
            q.result(); falta = (time.time() - t0) / (i + 1) * (len(trabajos) - i - 1) / 60
            print(f"  parte {i + 1}/{len(trabajos)}  (faltan unos {falta:.0f} min)", flush=True)
    for f in glob.glob(os.path.join(dp, "*.mp4")):
        if f not in fs and not PRUEBA: os.remove(f)
    return fs


def unir(fs, dr, total, nombre):
    lis = os.path.join(dr, "lista.txt"); open(lis, "w", encoding="utf-8").write("".join("file '" + f.replace("\\", "/").replace("'", "'\\''") + "'\n" for f in fs))
    fin = os.path.join(SALIDA, nombre + ".mp4"); q = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
    q("-f", "concat", "-safe", "0", "-i", lis, "-i", os.path.join(dr, "audio.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", fin + ".tmp.mp4"); os.replace(fin + ".tmp.mp4", fin)
    rv = os.path.join(SALIDA, "revision"); os.makedirs(rv, exist_ok=True); cu = os.path.join(dr, "cuadros"); shutil.rmtree(cu, ignore_errors=True); os.makedirs(cu, exist_ok=True); [os.remove(x) for x in glob.glob(os.path.join(cu, "*.jpg"))]
    q("-i", fin, "-vf", "fps=1/3,scale=426:240", os.path.join(cu, "c_%04d.jpg")); cs = sorted(glob.glob(os.path.join(cu, "*.jpg")))
    for i, c in enumerate(cs): os.replace(c, os.path.join(cu, f"{i * 3 // 60:02d}m{i * 3 % 60:02d}s.jpg"))
    for f in glob.glob(os.path.join(rv, nombre + "_hoja_*.jpg")): os.remove(f)
    hojas(sorted(glob.glob(os.path.join(cu, "*.jpg"))), os.path.join(rv, nombre + "_hoja"))
    q("-i", fin, "-vf", "scale=640:360", "-c:v", "libx264", "-crf", "31", "-preset", "veryfast", "-c:a", "aac", "-b:a", "56k", os.path.join(rv, nombre + "_liviano.mp4"))
    return fin


def principal():
    global todas_las_tomas
    from motor.armado import armar, guardar_audio
    os.makedirs(SALIDA, exist_ok=True); v = video(VID); m = medios(VID)
    todas_las_tomas = {t["img"]: t for t in v.get("imagenes_extra", []) + [t for s in v["secciones"] for t in s["tomas"]] if t.get("prompt")}
    if PRUEBA: v["secciones"] = [s for s in v["secciones"] if s["id"] in v.get("prueba", [x["id"] for x in v["secciones"][:2]])]
    print("PRUEBA DE UN MINUTO" if PRUEBA else "VIDEO ENTERO", "-", v["titulo"], flush=True)
    res = {}
    paso(1, "Voz del narrador e imágenes (las hace Google; tu PC casi no trabaja)")
    with ThreadPoolExecutor(1) as p:
        fi = p.submit(hacer_imagenes, v); elegida = hacer_voz(v); paso(2, "Voz lista. Esperando las imágenes"); fi.result()
    paso(3, "Armando la línea de tiempo y los subtítulos")
    nombre = "prueba" if PRUEBA else "final"; dr = medios(VID, "render", nombre)
    plan, audio, total, pal = armar(v, elegida, m); plan = json.loads(json.dumps(plan)); guardar(os.path.join(dr, "plan.json"), dict(total=total, plan=plan))
    guardar_audio(audio, os.path.join(dr, "audio.wav")); from subtitulos import escribir; escribir(pal, os.path.join(SALIDA, "subtitulos.srt" if not PRUEBA else "revision/subtitulos_prueba.srt"))
    print(f"  duración: {int(total // 60)}:{int(total % 60):02d}", flush=True)
    paso(4, "Dibujando el video"); fs = hacer_render(plan, total, m, dr)
    paso(5, "Uniendo todo en un solo archivo"); fin = unir(fs, dr, total, nombre)
    guardar(os.path.join(SALIDA, "revision", nombre + "_informe.json"), dict(total=total, minutos=round((time.time() - t_ini) / 60, 1), voz=elegida, capitulos=[[s["id"], round(pal[s["id"]][0][1], 1)] for s in v["secciones"]]))
    print(f"\nLISTO en {(time.time() - t_ini) / 60:.0f} minutos: {fin}\nAvisale a Claude para que lo revise antes de subirlo.", flush=True)


if __name__ == "__main__":
    try: principal()
    except KeyboardInterrupt: print("\nFrenado. La próxima vez sigue desde acá."); sys.exit(1)
    except Exception as e:
        import traceback; os.makedirs(SALIDA, exist_ok=True); open(os.path.join(SALIDA, "error.txt"), "w", encoding="utf-8").write(traceback.format_exc())
        print(f"\nERROR: {e}\nNo se perdió lo que ya estaba hecho. Avisale a Claude (el detalle quedó en error.txt).", flush=True); sys.exit(1)
