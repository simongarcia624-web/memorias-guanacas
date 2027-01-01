# guion.md -> video.json (textos). Conserva tomas y sonidos si ya existen. Correr desde la raíz del repo.
import re, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
g = open(D + 'guion.md').read()
VOZ = [('Rucks', 'Rucs'), ('CNN', 'Ce Ene Ene'), ('Emmy', 'Emi'), ('Mitch', 'Mich'), ('Muppets', 'Mápets'), ('Willie', 'Wili'), ('en short y', 'en shor y'), ('1900 Ayer', 'mil novecientos ayer'), ('YouTube', 'yutub')]
viejo = {}
if os.path.exists(D + 'video.json'): viejo = {s['id']: s for s in json.load(open(D + 'video.json'))['secciones']}
secs = []
for b in re.split(r'\n## ', g)[1:]:
    tit, t = b.split('\n', 1)
    t = re.sub(r'\[(SUENA|RÓTULO)[^\]]*\]', '', t); t = re.sub(r'[ ]+\n', '\n', t); t = re.sub(r' {2,}', ' ', t); t = re.sub(r'\n{3,}', '\n\n', t).strip()
    s = {}
    if tit.startswith('Intro'): s['id'] = '00_intro'
    elif tit.startswith('Cierre'): s['id'] = '99_cierre'
    else:
        n = {'doce': 12, 'once': 11, 'diez': 10, 'nueve': 9, 'ocho': 8, 'siete': 7, 'seis': 6, 'cinco': 5, 'cuatro': 4, 'tres': 3, 'dos': 2, 'uno': 1}[tit.split()[1].strip(':')]
        ti = tit.split(': ', 1)[1]; s = dict(id=f'p{n:02d}', numero=str(n), titulo=ti[0].upper() + ti[1:])
    v = t
    for a, c in VOZ: v = v.replace(a, c)
    if s['id'] == '00_intro': v = 'Mirá, te voy a contar una cosa de aquellos tiempos, de cuando éramos cipotes.\n\n' + v
    s['texto'] = t
    if v != t: s['texto_voz'] = v
    o = viejo.get(s['id'], {}); s['tomas'] = o.get('tomas', []); s['sonidos'] = o.get('sonidos', [])
    if 'placa_img' in o: s['placa_img'] = o['placa_img']
    secs.append(s)
est = json.load(open(D + '../14-nombres-de-los-pueblos/video.json'))['voz']['estilo'].replace('de dónde salieron los nombres de los pueblos de El Salvador', 'qué fue de la gente que salía en la televisión cuando eran niños')
json.dump(dict(id='15-que-fue-de-los-de-la-tele', titulo='EL SALVADOR: ¿qué fue de los de la tele?', voz=dict(nombre='Iapetus', estilo=est), prueba=['00_intro', 'p12'], secciones=secs), open(D + 'video.json', 'w'), ensure_ascii=False, indent=1)
for s in secs: print(s['id'], len(s['texto'].split()), s['texto'][-50:].replace('\n', ' '))
