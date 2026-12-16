# Subtítulos exactos del guion (frases de hasta ~42 caracteres).
import os


def hms(t): h = int(t // 3600); mi = int(t % 3600 // 60); s = t % 60; return f"{h:02d}:{mi:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


def escribir(pal, ruta):
    bloques = []
    for sid, ws in pal.items():
        cur = []
        for i, w in enumerate(ws):
            if cur and w[1] - cur[-1][2] > 1.0:          # pausa larga (p. ej. un momento de sonido): cerrar el bloque
                bloques.append(cur); cur = []
            cur.append(w)
            if len(" ".join(x[0] for x in cur)) > 38 or w[0][-1] in ".?!…":
                bloques.append(cur); cur = []
        if cur: bloques.append(cur)
    lin = []
    for n, b in enumerate(bloques):
        fin = b[-1][2] + 0.4
        fin = max(fin, b[0][1] + 0.5)
        if n + 1 < len(bloques): fin = min(fin, bloques[n + 1][0][1] - 0.05)
        lin.append(f"{n + 1}\n{hms(b[0][1])} --> {hms(fin)}\n{' '.join(x[0] for x in b)}\n")
    os.makedirs(os.path.dirname(ruta) or ".", exist_ok=True); open(ruta, "w", encoding="utf-8").write("\n".join(lin))
