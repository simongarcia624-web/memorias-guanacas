# Tomas, sonidos y preguntas en pantalla del video 13. Correr: python3 textos.py && python3 tomas.py
import json, os
D = os.path.dirname(os.path.abspath(__file__))
TAPA = json.load(open(D + '/tapas.json'))
Z1 = [1, 1]
DEF = dict(   # recortes que sacan marcas y agregados
    c2_jingle=dict(recorte=[0.145, 0, 0.855, 0.79], cy=0.3), c2_familias1=dict(recorte=[0.145, 0, 0.845, 0.79], cy=0.3), c2_familias2=dict(recorte=[0.145, 0, 0.845, 0.79], cy=0.3), c2_familias3=dict(recorte=[0.145, 0, 0.845, 0.79], cy=0.3),
    milagrosa_santa=dict(recorte=[0.035, 0.035, 1, 1], cy=0.5), kola84=dict(marco=True), ap_ventanas=dict(cy=0.2), bus80_calle=dict(recorte=[0.13, 0, 0.85, 1]), bus80_puerta=dict(recorte=[0.13, 0, 0.85, 0.86]), bus80_techo=dict(recorte=[0.13, 0, 0.85, 1]),
    bus80_usulutan=dict(recorte=[0.035, 0, 0.79, 0.6], cy=0.0), yugo_abril=dict(recorte=[0.115, 0.12, 0.9, 0.92], cy=0.3), yugo_agosto=dict(recorte=[0, 0.14, 1, 0.95], cy=1.0), antel89=dict(recorte=[0, 0, 1, 0.76], cy=0.0), g3_70s_calles_gente=dict(recorte=[0.03, 0.12, 0.97, 0.86]), g4_70s_fiesta_mercado=dict(recorte=[0.03, 0.12, 0.97, 0.86]),
    m82_hun_a=dict(recorte=[0.04, 0.08, 0.96, 0.88]), kismet_discos=dict(cy=1.0), c6_1973=dict(recorte=[0.14, 0, 0.865, 0.85], cy=0.4), h01_todo_queda=dict(recorte=[0.1333, 0.1389, 0.8542, 0.8593]),
    h03_aniceto=dict(marco=True), v_ss70b=dict(recorte=[0.07, 0, 0.95, 1]), t29_pilsener=dict(marco=True), v_antel78=dict(recorte=[0, 0, 1, 0.9], cy=0.0), tqef_risa=dict(recorte=[0.045, 0, 0.955, 1]), t30_cherito=dict(recorte=[0, 0, 1, 0.71], cy=0.0))
def A(clip, frase=None, desde=0, **k): return {**DEF.get(clip, {}), 'tipo': 'A', 'clip': clip, 'frase': frase, 'desde': desde, **k}
def F(img, frase=None, mov='push', **k): return dict(tipo='F', img=img, frase=frase, mov=mov, **k)
def FIJA(img, frase=None, **k): return dict(tipo='F', img=img, frase=frase, mov='push', z=Z1, c0=[.5, .5], c1=[.5, .5], rot=[0, 0], **k)
def E(img, frase=None, mov='push', **k): return dict(tipo='E', img=img, frase=frase, mov=mov, **k)
def H(img, frase=None, mov='push', **k): return dict(tipo='H', img=img, frase=frase, mov=mov, **k)
T, SON = {}, {}

def V(d):   # vista de un eslabón: una toma sin frase
    d = dict(d); d.pop('frase', None); return d
def P(n, preg, resp, base, despues, cadena, post, opciones=None, correcta=None, opc=None, final=(), dur=3.2, ancho=None):
    """base: tomas mientras se pregunta · cadena: ('suena', clip, desde, dur, vista|None, extra) / ('tictac', vista) / ('resp', clip, desde, dur, vista|None, extra) · post: tomas después."""
    q = dict(n=n, total=30, pregunta=preg, respuesta=resp)
    if opciones: q.update(opciones=opciones, correcta=correcta)
    if ancho: q['ancho'] = ancho
    b = [dict(x, quiz=q, **({'quiz_fijo': True} if i else {})) for i, x in enumerate(base)]
    if opc: b[-1]['opc_frase'] = opc
    ch, hubo = [], False
    for c in cadena:
        if c[0] == 'tictac': ch.append(dict(tictac=True, dur=10 if opciones else 7, vista=V(c[1]), quiz=q, quiz_fijo=True)); continue
        e = dict(clip=c[1], desde=c[2], dur=c[3], quiz=q, quiz_fijo=c[0] == 'suena'); v = c[4] if len(c) > 4 and c[4] else None
        if v: e['vista'] = V(v)
        else: e.update({k: z for k, z in DEF.get(c[1], {}).items()})
        if len(c) > 5: e.update(c[5])
        if c[0] == 'resp': e['resuelta'] = True; hubo = True
        ch.append(e)
    p = [dict(x) for x in post]
    p[0].update(quiz=q, resuelta=True, quiz_dur=dur)
    if hubo: p[0]['quiz_fijo'] = True
    T[f'q{n:02d}'] = b + p
    SON[f'q{n:02d}'] = [dict(despues=despues, cadena=ch, exacto=True)] + list(final)
def cartel(t, s=None): return dict(cartel=t, sub=s)

# ---------- Intro ----------
T['00_intro'] = [
    A('gallito', None, 12.3),
    H('i_familia_juega', 'este video es para vos'),
    H('i_abuelo_dedos', 'Si lo tenés en la punta', 'der'),
    A('calle79', 'Son treinta preguntas', 201, quiz=cartel('30 preguntas', 'El Salvador, años 70 y 80'), quiz_dur=4.6),
    A('c2_familias2', 'Empiezan fáciles', 0),
    A('kismet_salas', 'y terminan difíciles', 12),
    A('v_risas', 'Cada acierto', .3),
    H('i_abuelo_dedos', 'Contá con los dedos', z=[1.2, 1.3]),
    H('i_familia_suma', 'pedí prestados'),
]
SON['00_intro'] = [dict(al_inicio=True, clip='gallito', desde=9.98, dur=6.12, rotulo='Comercial de televisión, años 80')]

# ---------- Ronda 1 ----------
P(1, 'Terminá la canción', 'El 2', [A('c2_familias1', None, 0, rotulo='Canal 2, años 80')], 'Terminá la canción',
  [('suena', 'c2_jingle', 22.50, 1.74), ('tictac', A('c2_jingle', None, 49.6)), ('resp', 'c2_jingle', 24.24, 3.8)],
  [A('c2_familias2', 'Uno no la aprendió', 2)], dur=1.6)
P(2, '«…La Nueva Milagrosa es una gran…»', 'Una gran cosa', [A('milagrosa_santa', None, 16.7, rotulo='Comercial de La Nueva Milagrosa')], 'es una gran',
  [('tictac', A('milagrosa_santa', None, 22.4)), ('resp', 'milagrosa_santa', 36.18, 4.75)],
  [E('i_ninos_navidad', 'Una gran cosa', 'push')], ancho=1480)
P(3, '«Kolashanpan, el sabor de…»', 'El Salvador', [A('kola84', None, 17, rotulo='Comercial de Kolashanpan, 1984'), A('kola84', 'Un comercial de', 27), A('kola84', 'Al final decía', 41)], 'el sabor de',
  [('tictac', A('kola84', None, 48.5)), ('resp', 'kola84', 56.75, 2.75)],
  [A('amb_corte', 'De El Salvador', 0, marco=True), A('kola84', 'La canción se llama', 5), A('kola84', 'La escribió una santaneca', 29), A('v_aero2', 'cuando ya vivía', 0, rotulo='Aeropuerto de Ilopango, 1979'), A('v_nina', 'Por eso le llega tanto', 0), H('i_primo_houston', 'la escribió una que', 'izq')], dur=2.4)
P(4, '¿De quién es esta voz?', 'Willie Maldonado', [A('kismet_salas', None, 12, rotulo='Kismet, principios de los 80')], 'De quién es',
  [('suena', 'kismet_discos', 11.15, 6.25, A('kismet_discos', None, 17.7)), ('tictac', F('s_tvv', z=[1, 1.05]))],
  [A('kismet_tele', 'Willy Maldonado', 16, cy=1.0), A('kismet_discos', 'Salía tanto', 10), A('kismet_tele', 'Productores', 24, cy=1.0), A('kismet_discos', 'Don Willie', 26)])
P(5, '¿Qué aeropuerto es este?', 'Ilopango', [F('s_ilo_q', z=[1, 1.02])], 'San Miguel', [('tictac', F('s_ilo_q', z=[1.02, 1.05]))],
  [A('g6_postales_60_70', 'Ilopango', 21), A('v_aero', 'De aquí salían', 0, rotulo='Aeropuerto de Ilopango, 1979'), A('v_aero2', 'Si te fuiste', 0), F('s_ilo', 'esa torre fue', z=[1.25, 1.38], c0=[.3, .4], c1=[.27, .4]), E('g_despedida', 'con toda tu familia')],
  ['Comalapa', 'Ilopango', 'San Miguel'], 1, 'Comalapa')
P(6, '¿Quién era el gordo?', 'El de la lotería', [FIJA('s_gordo1', tapa=TAPA['s_gordo1'])], 'Quién era el gordo', [('tictac', FIJA('s_gordo2', tapa=TAPA['s_gordo2']))],
  [FIJA('s_gordo_lot', 'El de la lotería'), E('i_loteria', 'Mucha gente lo buscó', 'der')], ancho=760)
P(7, 'Decí el que falta', 'Tío Periquito', [A('ji_cancion', None, 4, rotulo='Jardín Infantil, Canal 2')], 'Decí el que falta',
  [('suena', 'ji_cancion', 16.10, 5.1), ('tictac', A('ji_cancion', None, 27)), ('resp', 'ji_cancion', 21.22, 1.85)],
  [A('ji_estudio', 'Tío Periquito', 0), A('ji_cancion', 'Salvador Vega', 39)], dur=1.8)
P(8, '¿Cómo se llama ese lugar?', 'La parrilla', [A('ap_cobrador', None, 8.9, rotulo='San Salvador, 1979'), A('ap_ventanas', 'Adentro ya no cabe', 4), A('bus80_puerta', 'Cómo se llama', 2)], 'donde vas a ir',
  [('tictac', A('bus80_puerta', None, 8.7))],
  [A('bus80_usulutan', 'La parrilla', 17.5), A('bus80_techo', 'Arriba, con', 5), A('bus80_usulutan', 'Un señor confesó', 5), F('cc_naranjas', 'se iba comiendo'), A('bus80_techo', 'Si alguna vez', 14)])
P(9, '¿Qué le dice ANTEL a la señora?', 'Cuelgue ya', [A('antel89', None, 4.4, rotulo='Comercial de ANTEL, 1989')], 'Qué le dice',
  [('suena', 'antel89', 10.80, .98), ('tictac', F('s_antel', z=[1, 1.05])), ('resp', 'antel89', 11.90, 4.0)],
  [A('antel89', 'Cuelgue ya', 16.2), A('v_antel78', 'Y tenían por qué', 0, rotulo='Cabinas de ANTEL, 1978')], dur=1.8)
P(10, '¿Cómo le decían, además de peseta?', 'Choca o chimbimba', [F('s_m25', z=[1, 1.03])], 'Decí uno', [('tictac', F('s_m25', z=[1.03, 1.07]))],
  [F('s_m25', 'Choca', z=[1.07, 1.09]), E('i_chocas', 'según de dónde'), A('v_calle2', 'Y si dijiste otro', 0, rotulo='San Salvador, 1979'), A('v_nina', 'con el nombre de tu', 2)])
T['z_corte10'] = [A('v_risas', None, .3, quiz=cartel('¿Cuántas llevás?', 'de 10'))]

# ---------- Ronda 2 ----------
P(11, '«Todos listos para estudiar, pero antes…»', 'Bacaolinita', [A('t11_bacaolinita', None, 4.2, rotulo='Comercial de televisión, años 80')], 'pero antes',
  [('suena', 't11_bacaolinita', 2.42, 4.68, A('t11_bacaolinita', None, 5.5)), ('tictac', A('t11_bacaolinita', None, 12)), ('resp', 't11_bacaolinita', 7.22, 2.6, F('s_baca', z=[1, 1.05]))],
  [F('s_baca', 'Bacaolinita'), A('t11_bacaolinita', 'El maestro no era', 28.2), A('t11_bacaolinita', 'un empresario', 4.4), F('s_maestro', 'Murió en', z=[1, 1.08]), A('t11_bacaolinita', 'con el nombre que', 28.2)], dur=1.8)
P(12, '¿De qué noticiero era?', 'Teleprensa', [F('s_tele', z=[1, 1.03])], 'De qué noticiero era', [('tictac', F('s_tele', z=[1.03, 1.07])), ('resp', 't12_teleprensa', 10.9, 2.75, None, dict(marco=True))],
  [A('t12_teleprensa', 'Teleprensa', 14.8, marco=True), A('g1_1954_avenidas_plaza', 'Empezó en', 24, rotulo='San Salvador, años 50'), A('tp_logo_azul', 'Después vinieron', 0), A('calle79', 'en que uno hubiera', 261)], dur=1.8)
P(13, '«Es que uno de cipote es tonto»', 'Aniceto Porsisoca', [E('i_sala_tele', None, z=[1, 1.06])], 'Pánfilo', [('tictac', E('i_sala_tele', None, z=[1.06, 1.14]))],
  [A('h01_todo_queda', 'Aniceto', 56.5), A('h01_todo_queda', 'Murió en', 72), H('i_familia_suma', 'la siguen usando', 'izq')],
  ['Chilango', 'Aniceto Porsisoca', 'Pánfilo'], 1, 'Chilango', final=[dict(despues='tienen nietos', clip='h03_aniceto', desde=73.2, dur=8.4, marco=True, rotulo='Aniceto Porsisoca')])
P(14, '«El Reino del… y la Nube»', 'Del Pájaro', [F('s_telef', z=[1, 1.02])], 'y la Nube', [('tictac', A('gondolas77', None, 52.5))],
  [A('gondolas77', 'Del Pájaro', 62), A('gondolas77', 'sacado de un poema', 80), E('i_gondola', 'Y uno allá arriba')], ancho=700)
P(15, '«Ahí te nació la…»', 'La patria', [A('t15_canal12', None, 5, rotulo='Canal 12, años 80')], 'Ahí te nació la',
  [('suena', 't15_canal12', 55.8, 9.03), ('tictac', A('t15_canal12', None, 12)), ('resp', 't15_canal12', 64.83, 4.9)],
  [A('t15_canal12', 'La patria', 111), E('i_despierto', 'A esa hora')], dur=1.8)
P(16, '«En su tamaño de un…»', 'Un metro', [A('kola_kiko', None, 2.8, rotulo='Comercial de Kolashanpan, 1986')], 'en su tamaño de un',
  [('suena', 'kola_kiko', 7.58, 2.84), ('tictac', F('s_kiko', z=[1, 1.05])), ('resp', 'kola_kiko', 10.42, 3.4)],
  [A('kola_kiko', 'Un metro', 25.8), F('s_kiko', 'tenés razón', z=[1.05, 1.12])], dur=2)
P(17, '¿Qué te regalaban con el pollo?', 'Un pollito vivo', [A('t17_doreno', None, 13.4, rotulo='Comercial de Pollo Doreño'), A('t17_doreno', 'sacó una promoción', 18), FIJA('s_pollitos', 'te regalaban algo', tapa=TAPA['s_pollitos'])], 'pollito vivo', [('tictac', FIJA('s_pollitos', tapa=TAPA['s_pollitos']))],
  [A('t17_doreno', 'Un pollito vivo', 24), E('i_pollitos', 'Alguien contó')], ['Un vaso', 'Un globo', 'Un pollito vivo'], 2, 'un vaso')
P(18, '«Yo de Lido…»', '…no me olvido', [A('t18_lido_galletas', None, 4.5, rotulo='Comercial de Lido, años 80')], 'Yo de Lido', [('tictac', A('t18_lido_galletas', None, 12))],
  [F('s_lido', 'No me olvido', z=[1, 1.04]), E('i_pastel_cumple', 'Y nadie se olvidó'), A('v_calle2', 'A nosotros nos', 0)])
P(19, '¿Quién metió el uno?', 'El Pelé Zapata', [A('m82_hun_a', None, 6, rotulo='Elche, 15 de junio de 1982'), A('m82_hun_a', 'Perdimos', 26)], 'Quién metió el uno', [('tictac', A('m82_hun_a', None, 118)), ('resp', 'm82_gol_zapata', 0.6, 11.5)],
  [A('m82_gol_zapata', 'Luis Ramírez', 11.8), A('m82_hun_a', 'Hay quien dice', 40), E('i_gol_familia', 'Pero el que gritó')], dur=2.5)
P(20, '¿Qué había que abrir para ganarse el carro?', 'Un candado', [A('yugo_abril', None, 17.5, rotulo='Domingo para Todos, 30 de abril de 1989')], 'caja fuerte', [('tictac', A('yugo_agosto', None, 60))],
  [A('yugo_abril', 'Un candado', 33.2), A('yugo_abril', 'Ese domingo lo abrió', 77, recorte=[0.06, 0.13, 0.96, 0.97], cy=1.0), A('yugo_abril', 'Le entregaron', 168)], ['Una puerta', 'Un candado', 'Una caja fuerte'], 1, 'una puerta',
  final=[dict(despues='le preguntaron la edad', clip='yugo_abril', desde=178.3, dur=2.3, recorte=[0.115, 0.12, 0.9, 0.92], cy=0.3, rotulo='30 de abril de 1989')])
T['z_corte20'] = [A('tqef_risa', None, 0, quiz=cartel('¿Cuántas llevás?', 'de 20')), E('i_radio_cocina', 'Ahora vienen')]

# ---------- Ronda 3 ----------
P(21, '¿Cómo le decían a esta moneda?', 'Cuartillo', [A('t21_moneda3', None, 7)], 'Ce Real', [('tictac', A('t21_moneda3', None, 4))],
  [A('t21_moneda3', 'Cuartillo', 8), A('t21_moneda3', 'La última la hicieron', 15), E('i_cuartillo', 'Y con un cuartillo')], ['Cuartillo', 'Tostón', 'Real'], 0, 'cuartillo')
P(22, '¿Cómo se llamaba el muñequito?', 'Colorico', [A('c6_1973', None, 0, rotulo='Canal 6, 1973'), F('s_c6', 'con un muñequito', z=[1, 1.02])], 'Colorico', [('tictac', F('s_c6', z=[1.02, 1.05]))],
  [F('s_c6', 'Colorico', z=[1.05, 1.08]), E('i_tele_gris', 'El pobre pintaba')], ['Pincelín', 'Federico', 'Colorico'], 2, 'Pincelín', ancho=1200)
P(23, '«¡Pulido, primo!»', 'El Primo Chomo', [F('f50', z=[1, 1.06])], 'Pulido primo', [('tictac', E('i_radio_cocina'))],
  [F('s_chomo', 'El Primo Chomo', z=[1, 1.04]), F('s_chomo2', 'Se llamaba', z=[1, 1.05])], final=[dict(despues='la hora de la cucharada', cadena=[dict(clip='t23_chomo_radio', desde=35.15, dur=8.95, vista=V(F('s_chomo', z=[1, 1.05])))])])
P(24, '¿Qué nombre de animal le pusieron a la bota?', 'El Burro', [F('s_burro', z=[1, 1.02])], 'El Venado', [('tictac', F('s_burro', z=[1.02, 1.05]))],
  [F('s_burro', 'El Burro', z=[1.05, 1.08]), F('p24_burro', 'Salió en', z=[1.25, 1.38], c0=[.25, .3], c1=[.25, .27]), E('i_burros_obrero', 'Era para el trabajo'), E('i_burros_escuela', 'más de uno fue')], ['El Toro', 'El Burro', 'El Venado'], 1, 'el Toro')
P(25, '¿De dónde salió el nombre de Roxana?', 'De la hija de la dueña', [F('p25_rox_tres', z=[1, 1.06])], 'una novela', [('tictac', A('t25_roxana_taller', None, 4))],
  [A('t25_roxana_taller', 'De la hija', 23.6), A('t25_roxana_taller', 'La señora pasó', 29.6, cy=1.0), F('p25_rox_vistiendo', 'aprendiendo a hacer'), F('p25_rox_dos', 'en 1971 sacó'), E('i_muneca_cumple', 'A unas se la'), A('t25_roxana_chiquis', 'Otras la conocieron', 4.4)],
  ['De una canción', 'De la hija de la dueña', 'De una novela'], 1, 'una canción')
P(26, '¿Qué dice atrás?', 'Armado en El Salvador', [A('t26_dataman', None, 3.6, rotulo='Comercial de Texas Instruments, 1977'), A('t26_dataman', 'Hay uno guardado', 7.6), F('s_dataman', 'Qué dice atrás', z=[1, 1.02])], 'armado en El Salvador', [('tictac', F('s_dataman', z=[1, 1.04]))],
  [F('s_chip', 'Armado en El Salvador', z=[1, 1.08]), A('t26_planta', 'Texas Instruments tuvo', 14), A('t26_planta', 'trabajaban sobre todo', 92.5), A('la80_caminan', 'Imaginate comprarle', 0, rotulo='Los Ángeles, mediados de los 80'), A('t26_planta', 'que lo haya armado', 96)],
  ['Armado en Japón', 'Armado en Texas', 'Armado en El Salvador'], 2, 'armado en Japón')
P(27, '¿Cuánto costaba?', 'Siete con veinticinco', [FIJA('s_maxell', tapa=TAPA['s_maxell'])], 'Ce Quince', [('tictac', FIJA('s_maxell', tapa=TAPA['s_maxell']))],
  [FIJA('s_maxell', 'Siete con'), E('i_casete_grabar', 'Por eso no se botaba')], ['¢2.25', '¢7.25', '¢15.00'], 1, 'dos colones', final=[dict(despues='el locutor ayudaba', cadena=[dict(clip='r01_radios_80', desde=409.85, dur=3.6, vista=V(F('f49', z=[1, 1.05], rotulo='Grabación de radio, años 80')))])], ancho=780)
P(28, '¿A cuál le decían «el Pulgoso»?', 'El Popular', [F('mg11_familia_centro', z=[1, 1.06], c0=[.5, .4], c1=[.5, .38])], 'El Caribe', [('tictac', A('g1_1954_avenidas_plaza', None, 30))],
  [E('i_galera_cine', 'El Popular'), F('s_lucha', 'Pero ahí también', z=[1, 1.06]), E('i_galera_cine', 'por ese escenario', z=[1.2, 1.3]), F('s_libertad', 'En ese mismo terreno', z=[1, 1.05])],
  ['El Apolo', 'El Popular', 'El Caribe'], 1, 'El Apolo')
P(29, '«Antes que nada, una… helada»', 'Una Pilsener', [A('t29_pilsener', None, 4, rotulo='Comercial de fines de los 60')], 'helada', [('tictac', FIJA('s_pils', tapa=TAPA['s_pils'])), ('resp', 't29_pilsener', 20.08, 3.2, FIJA('s_pils'))],
  [FIJA('s_pils', 'Una Pilsener'), A('t29_pilsener', 'Lo hizo un cineasta', 8.5), H('i_familia_juega', 'Si te acordás de este', 'izq')], dur=2, ancho=560)
P(30, '«Más eficiente que cualquier cosa en cuatro…»', 'Patas', [F('p30_cherito_dibujo', z=[1, 1.05]), FIJA('s_cherito', 'Más eficiente', tapa=TAPA['s_cherito'])], 'cosa en cuatro', [('tictac', FIJA('s_cherito', tapa=TAPA['s_cherito']))],
  [FIJA('s_cherito', 'Patas'), A('t30_cherito', 'Era el Cherito', 3.6), F('p30_cherito_dibujo', 'Costaba unos'), F('s_cherito_bus', 'y tenía hermanos', z=[1, 1.04]), A('t30_cherito', 'Quedan pocos', 44), F('s_placa', 'Este todavía trae', z=[1, 1.06])], ancho=640)

# ---------- Cierre ----------
T['99_cierre'] = [
    H('i_familia_suma', None),
    A('v_cipotes2', 'eras muy cipote', 0, quiz=cartel('De 0 a 10', 'Eras muy cipote')),
    A('v_gente', 'te acordás bien', 0, quiz=cartel('De 11 a 20', 'Te acordás bien')),
    A('v_sonrisa', 'a vos es al que llaman', 0, quiz=cartel('De 21 a 29', 'A vos te llaman para preguntar')),
    A('v_risas', 'Y si hiciste', 0, quiz=cartel('Las 30', '¿Quién sos?')),
    H('i_abuelo_dedos', 'Escribí tu número', 'izq'),
    A('la80_calle', 'desde dónde nos estás', 2, rotulo='Los Ángeles, mediados de los 80'),
    H('i_primo_houston', 'Después mandáselo'),
    H('i_familia_juega', 'A ver quién gana'),
    A('gallito', 'y la del principio', 2.2),
    F('s_gallito', 'Mentas Mentas Gallito', z=[1, 1.08]),
]
SON['99_cierre'] = [dict(despues='la del principio', clip='gallito', desde=13.2, dur=5.6)]

if __name__ == '__main__':
    p = D + '/video.json'; v = json.load(open(p, encoding='utf-8'))
    for s in v['secciones']:
        s['tomas'] = T[s['id']]
        s.pop('sonidos', None)
        if SON.get(s['id']): s['sonidos'] = SON[s['id']]
    json.dump(v, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
