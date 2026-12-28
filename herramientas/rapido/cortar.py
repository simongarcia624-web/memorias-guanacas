# Corta UN clip del pedido (lo usa .github/workflows/cortar.yml). Baja solo el original que necesita.
import json, sys, subprocess, os, time, random
p = json.load(open(sys.argv[1])); c = p["clips"][int(sys.argv[2])]; v = p["video"]
url = f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"
R = lambda *a, **k: subprocess.run(a, check=True, **k)
R("git", "config", "--global", "user.name", "memorias-bot"); R("git", "config", "--global", "user.email", "memorias-bot@users.noreply.github.com")
R("git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", "--branch", "medios", url, "medios", timeout=300)
R("git", "-C", "medios", "sparse-checkout", "set", "--no-cone", f"/{v}/crudo/{c['de']}"); R("git", "-C", "medios", "checkout", "-q", "medios", timeout=400)
os.makedirs(f"medios/{v}/archivo", exist_ok=True); sal = f"medios/{v}/archivo/{c['nombre']}.mp4"
vf = ([f"crop={c['crop']}"] if c.get("crop") else []) + [f"scale=-2:{c.get('alto', 720)}"]
R("ffmpeg", "-v", "error", "-y", "-ss", str(c.get("desde", 0)), *(["-t", str(c["dur"])] if c.get("dur") else []), "-i", f"medios/{v}/crudo/{c['de']}",
  "-vf", ",".join(vf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", sal)
if c.get("limpiar"): R(sys.executable, "herramientas/rapido/limpiar_estatica.py", f"medios/{v}/archivo", c["nombre"])
# subir solo este archivo (varias máquinas empujan a la vez: reintenta)
R("git", "-C", "medios", "add", "--sparse", sal[len("medios/"):]); R("git", "-C", "medios", "commit", "-qm", f"Corte {c['nombre']}")
for i in range(12):
    if subprocess.run("git pull -q --rebase origin medios && git push -q origin HEAD:medios", shell=True, cwd="medios").returncode == 0: print("subido", c["nombre"]); break
    time.sleep(2 + random.random() * 5)
else: sys.exit("no pude subir " + c["nombre"])
