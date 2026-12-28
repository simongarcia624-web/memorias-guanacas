# Hoja de cuadros de clips con el segundo EXACTO escrito (el "desde" que va en la toma). Uso: hojas_clips.py <salida.jpg> <paso_s> clip1.mp4 clip2.mp4 ...
import cv2, sys, os, numpy as np
sal, paso = sys.argv[1], float(sys.argv[2]); filas = []
for f in sys.argv[3:]:
    c = cv2.VideoCapture(f); fps = c.get(5) or 30; n = int(c.get(7)); k = max(1, int(round(paso * fps))); cs = []; i = 0
    while c.grab():
        if i % k == 0:
            _, a = c.retrieve(); a = cv2.resize(a, (190, 107), interpolation=cv2.INTER_AREA)
            cv2.putText(a, f"{i / fps:g}", (3, 16), 0, .5, (0, 0, 0), 3); cv2.putText(a, f"{i / fps:g}", (3, 16), 0, .5, (0, 255, 255), 1); cs.append(a)
        i += 1
    while len(cs) % 10: cs.append(np.zeros((107, 190, 3), np.uint8))
    t = np.zeros((20, 1900, 3), np.uint8); cv2.putText(t, os.path.basename(f), (4, 15), 0, .5, (255, 255, 0), 1)
    filas += [t] + [np.hstack(cs[j:j + 10]) for j in range(0, len(cs), 10)]
cv2.imwrite(sal, np.vstack(filas), [1, 86])
