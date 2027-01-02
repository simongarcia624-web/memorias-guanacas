# Tomas y sonidos del video 15. Correr desde la raíz del repo: textos.py y después tomas.py
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
DEF = dict(ji_cancion=dict(), tiomemo_intro=dict(recorte=[.13, .05, .87, .87], marco=True), m12_intro=dict(recorte=[.14, .08, .86, .86]),
    m12_show88=dict(recorte=[.13, 0, .87, 1], cy=.12), w01_fds88=dict(recorte=[.125, 0, .875, .84]), c06_pastor_surf=dict(recorte=[0, .05, .56, .84]))
def A(clip, frase=None, desde=0, **k): return {**DEF.get(clip, {}), 'tipo': 'A', 'clip': clip, 'frase': frase, 'desde': desde, **k}
def F(img, frase=None, mov='push', **k): return dict(tipo='F', img=img, frase=frase, mov=mov, **k)
def E(img, frase=None, mov='push', **k): return dict(tipo='E', img=img, frase=frase, mov=mov, **k)
def S(despues, clip, desde, dur, **k): return {**DEF.get(clip, {}), 'despues': despues, 'clip': clip, 'desde': desde, 'dur': dur, **k}
T, SON, P = {}, {}, {}
T['00_intro'] = [
    E('i_suelo_tele'), E('i_mama_regana', 'aunque te digan'),
    F('f08_ji_078', 'A esa gente', c0=[.5, .35], c1=[.5, .35]), F('p01_willie_rucks_ramos', 'más que a los tíos'),
    E('i_tele_apagada', 'Y un día dejaron'),
    F('f06_cast_84c', 'Uno que daba', rotulo='Elecciones de 1984', z=[1.08, 1.16], c0=[.44, .3], c1=[.44, .28]), A('c06_pastor_surf', 'hoy predica', 38.6),
    A('m12_hoy_radios', 'es dueño de', 25.2), A('m12_show88', 'y toca el saxo', 48),
    F('f01_wil_joven', 'Y a otro lo', c0=[.5, .35], c1=[.5, .35]), A('w01_fds88', 'de Estados Unidos', 45), E('i_cerveza', 'por una cerveza'),
    F('f10_chira_diario', 'Los buscamos en'), A('m12_hoy_ninos', 'y en lo que', 17),
    F('f07_chil_aniceto', 'historias'), F('f05_pan_22', 'Seguro que a'), E('i_noticiero_casa', 'en la sala'),
]
SON['00_intro'] = [S('quedar ciego', 'ji_cancion', 2.0, 5.3, video='ji_cancion', video_desde=10.2, rotulo='Jardín Infantil, Canal 2')]
P['p12'] = 'p04_tio_memo_show'
T['p12'] = [
    F('p04_tio_memo_bubu_chanchita', 'Se llama Domingo', c0=[.5, .42], c1=[.5, .42]), A('m12_show88', 'Allá ya había', 31.5, rotulo='El Show del Tío Memo, Canal 12, 1988'),
    A('m12_intro', 'se vino para', 31.6), F('f12_memo_bubu', 'y puso a bailar'),
    A('m12_show88', 'Había una canción', 55.6), A('m12_hoy_colita', 'La Tía Pucherito', 41, rotulo='María Pastora Campos, la Tía Pucherito, 2026'),
    E('i_cabina_italia', 'de un festival'), A('m12_hoy_colita', 'Pero a él', 54),
    A('m12_show88', 'Y la Chanchita', 9), A('m12_show88', 'que compró la', 42), F('p04_tio_memo_show', 'Y del show de'),
    A('m12_show88', 'Después siguió por', 87), A('m12_hoy_radios', 'la televisión para', 36.2), A('m12_hoy_ninos', 'Lo suyo era', 20),
    A('m12_hoy_radios', 'Llegó a tener', 46), A('m12_hoy_ninos', 'y él juega', 30),
    A('m12_show88', 'Y eso no', 4.5, rotulo='1988'), A('m12_show88', 'Mirá bien', 23.5), A('m12_show88', 'el que está', 48),
    A('m12_hoy_ninos', 'Y dice la', 72), A('m12_show88', 'hay niños que', 80),
]
SON['p12'] = [S('el Tío Memo', 'tiomemo_intro', .8, 6.0, rotulo='Canal 12, 1989'), S('cuántas emisoras tiene', 'm12_hoy_radios', 20.75, 4.35, rotulo='Domingo Sandoval, el Tío Memo, marzo de 2026')]
if __name__ == '__main__':
    v = json.load(open(D + 'video.json'))
    for s in v['secciones']:
        s['tomas'] = T.get(s['id'], []); s['sonidos'] = SON.get(s['id'], [])
        if s['id'] in P: s['placa_img'] = P[s['id']]
    json.dump(v, open(D + 'video.json', 'w'), ensure_ascii=False, indent=1)
