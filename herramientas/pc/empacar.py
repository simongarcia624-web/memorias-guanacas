import json,os,zipfile,glob
R='/home/claude/memorias-guanacas/'; O='/mnt/user-data/outputs/hv/paquetes/'; os.makedirs(O,exist_ok=True); V='06-colon-70-80'
v=json.load(open(R+f'videos/{V}/video.json')); n=set()
for s in v['secciones']:
    for t in s['tomas']: n.add(t.get('clip') or t['img'])
    for q in s.get('sonidos',[]): n.add(q['clip']); n.add(q.get('video') or q['clip'])
    if s.get('placa_img'): n.add(s['placa_img'])
A=R+f'medios/{V}/archivo/'; fs=sorted(f for f in os.listdir(A) if os.path.splitext(f)[0] in n and not f.startswith('v_g_'))
print(len(fs),sum(os.path.getsize(A+f) for f in fs)/1e6,'MB', 'mayor',max((os.path.getsize(A+f)/1e6,f) for f in fs))
g=[];t=1e9
for f in sorted(fs,key=lambda f:-os.path.getsize(A+f)):
    for b in g:
        if b[0]+os.path.getsize(A+f)<23.5e6: b[0]+=os.path.getsize(A+f); b[1].append(f); break
    else: g.append([os.path.getsize(A+f),[f]])
for i,b in enumerate(g,1):
    with zipfile.ZipFile(O+f'archivo_{i:02d}.zip','w',zipfile.ZIP_STORED) as z:
        for f in b[1]: z.write(A+f,f'medios/{V}/archivo/{f}')
with zipfile.ZipFile(O+'sistema.zip','w',zipfile.ZIP_DEFLATED) as z:
    for d in ('motor','herramientas'):
        for f in glob.glob(R+d+'/**',recursive=True):
            if os.path.isfile(f) and '__pycache__' not in f: z.write(f,os.path.relpath(f,R))
    z.write(R+f'videos/{V}/video.json',f'videos/{V}/video.json')
for f in sorted(os.listdir(O)): print(f,round(os.path.getsize(O+f)/1e6,1))
