# Saca del guion aprobado el texto hablado de cada sección -> video.json (textos). Las tomas las agrega tomas.py
import re, json, os
D = os.path.dirname(os.path.abspath(__file__))
g = open(D + '/guion.md', encoding='utf-8').read(); g = g[g.index('## Intro'):]
def limpio(s):
    s = re.sub(r'\*\*\[.*?\]\*\*', '', s); s = re.sub(r'\*\*\d+\.\*\*', '', s); s = re.sub(r'^##.*$', '', s, flags=re.M)
    return '\n\n'.join(x.strip() for x in s.split('\n') if x.strip())
def voz(s):   # que la voz diga las letras de las opciones
    return re.sub(r'\bC, ', 'Ce: ', re.sub(r'\bB, ', 'Be: ', re.sub(r'\bA, ', 'A: ', s)))
sec = []
def add(i, s):
    s = limpio(s); d = dict(id=i, texto=s); v = voz(s)
    if v != s: d['texto_voz'] = v
    sec.append(d)
intro, resto = g.split('## Ronda 1', 1); resto, cierre = resto.split('## Cierre', 1)
add('00_intro', intro)
for m in re.finditer(r'^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)', resto, re.M | re.S):
    n = int(m[1]); t = m[2]; corte = None
    if '**[SE VE: "¿Cuántas llevás' in t: t, corte = t.split('**[SE VE: "¿Cuántas llevás', 1); corte = corte.split('**', 1)[1]
    add(f'q{n:02d}', t)
    if corte: add(f'z_corte{n}', corte)
add('99_cierre', cierre)
if __name__ == '__main__':
    est = ("Hablá con acento salvadoreño muy marcado, el de un hombre de San Salvador: voseo, la s final aspirada y suave como en el habla salvadoreña de la calle, la j suave, y la entonación cantadita típica de El Salvador, bien notoria. Nada de español neutro, mexicano ni de locutor de concurso. "
           "Es un señor salvadoreño de unos 50 años que juega a las preguntas con su familia en la sala: cálido, cercano, con picardía y una sonrisa en la voz, ritmo ágil y conversado, sin pausas largas. Misma voz, mismo tono y misma energía de principio a fin.")
    json.dump(dict(id='13-cuanto-te-acordas', titulo='EL SALVADOR: ¿cuánto te acordás? 30 preguntas', voz=dict(nombre='Iapetus', estilo=est), secciones=[dict(s, tomas=[]) for s in sec]),
              open(D + '/video.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for s in sec: print(s['id'], '|', s['texto'].replace('\n\n', ' / ')[:130])
    print(len(sec), sum(len(s['texto'].split()) for s in sec))
