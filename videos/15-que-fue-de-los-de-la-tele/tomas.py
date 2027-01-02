# Tomas y sonidos del video 15. Correr desde la raíz del repo: textos.py y después tomas.py
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
DEF = dict(ji_cancion=dict(), tiomemo_intro=dict(recorte=[.13, .05, .87, .87], marco=True), m12_intro=dict(recorte=[.14, .08, .86, .86]),
    m12_show88=dict(recorte=[.13, 0, .87, 1], cy=.12), w01_fds88=dict(recorte=[.125, 0, .875, .84]), c06_pastor_surf=dict(recorte=[0, .05, .56, .84]))
V = [.13, 0, .87, 1]  # 4:3 dentro de 16:9
for c in 'n11_urbina89 g09_entrada94 g09_habla94 g09_saludo2000 h07_chilango_sala c06_buenosdias89 z04_dpto89_set r03_primer_dpto87 r03_puertas87 r03_carro88 a02_cabina a02_puntadas_a a02_puntadas_b a02_sala w01_1977 w01_davis86 f05_tocador f05_picon tp_cortina89 tqef_presenta tqef_elenco tqef_risa tqef_comedor dpt_rucks87 dpt_conductor dpt_puertas dpt_publico dpt_orquesta dpt_set dpt_tribuna dpt_3mayo tp_set'.split(): DEF[c] = dict(recorte=V, cy=.06)
DEF.update(n11_urbina89=dict(recorte=[.13, .11, .87, 1], cy=.12), g09_entrada94=dict(recorte=[.13, .11, .87, 1], cy=.1), g09_habla94=dict(recorte=[.13, .11, .87, 1], cy=.1), z04_dpto89_set=dict(recorte=[.13, .11, .87, .77], cy=.3),
    r03_primer_dpto87=dict(recorte=[.2, .13, .83, .76], cy=.5), r03_carro88=dict(recorte=[.13, .15, .87, 1], cy=.5), r03_puertas87=dict(recorte=[.13, .15, .87, 1], cy=.4), a02_cabina=dict(recorte=V, cy=.45), a02_puntadas_a=dict(recorte=V, cy=.4),
    a02_puntadas_b=dict(recorte=V, cy=.4), a02_sala=dict(recorte=V, cy=.22), h07_chilango_sala=dict(recorte=V, cy=.22), w01_davis86=dict(recorte=V, cy=.25), dpt_publico=dict(recorte=V, cy=.5), dpt_rucks87=dict(recorte=[.2, .13, .83, .76], cy=.5))
DEF['f05_tocador'] = dict(marco=True); DEF['p10_personajes'] = dict(cy=.06)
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
def H(img, frase=None, mov='push', **k): return dict(tipo='H', img=img, frase=frase, mov=mov, **k)
CQ, CQR = 'Canal 12, 1994', 'Sergio Gallardo'
P['p11'] = 'f11_diana_80b'
T['p11'] = [
    E('i_noticiero_casa', 'a la hora del'), A('n11_urbina89', 'Este muchacho', 17.5, rotulo='Teleprensa, Canal 2, 1989'), F('f11_urbina_joven', 'Había entrado', c0=[.5, .4], c1=[.5, .36]),
    A('t86_escombros', 'antes del terremoto', 0, rotulo='San Salvador, octubre de 1986'), A('n11_urbina89', 'Mirale bien', 23.5), F('f11_urbina_b', 'es Moisés', c0=[.5, .38], c1=[.5, .36]),
    F('f11_urbina_c', 'da el pronóstico', c0=[.5, .4], c1=[.5, .38]), F('m_urbina', 'en la pantalla'), F('f11_diana_80b', 'Diana Verónica', rotulo='Noticiero Tele Diez, 1984'),
    F('f11_diana_80c', 'A esa edad', z=[1.25, 1.35], c0=[.78, .45], c1=[.76, .42]), A('n11_diana_foto89', 'en plena guerra', 33.5), A('n11_diana_foto89', 'Canal', 12.5, rotulo='Diana Verónica Ramos'),
    A('n11_diana_foto_tele10', 'madrugaba para', 12), A('n11_diana_foto89', 'El Corre Corre', 43), F('m_aida', 'Aída'), F('f11_aida_hoy', 'también agarró', c0=[.45, .45], c1=[.42, .42]),
    A('n11_aida_fotos', 'se hizo socia', 45, recorte=[.0, 0, 1, .8]), F('x11_aida_mic', 'Comida para', c0=[.5, .3], c1=[.5, .28], z=[1, 1.05]),
]
SON['p11'] = [S('todo mundo', 'n11_urbina89', 10.43, 6.49, rotulo='Teleprensa, Canal 2, 1989')]
P['p10'] = 'f10_chira_a'
T['p10'] = [
    F('f10_chira_diario'), E('i_lustrabotas', 'fue lustrabotas'), F('f10_ji_072', 'se subió por primera', c0=[.5, .45], c1=[.5, .4]), F('f10_chira_c', 'Después'), F('f10_chira_a', 'el trompudo', c0=[.6, .4], c1=[.65, .35]),
    A('p10_chirajito_ultimo', 'En la calle era', 14, rotulo='Chirajito, 2009'), A('p10_personajes', 'Su compañero', 66), F('f10_chira_b', 'Si un policía'), E('i_bus_jalon', 'Si una mamá'), F('f08_ji_079', 'también se metía', c0=[.3, .35], c1=[.28, .33]),
    F('f10_chira_ninos', 'Y no se le olvidó'), F('f10_chira_ninos2', 'Armó un circo'), F('f10_chira_sinmaq', 'Los juntaba', c0=[.5, .45], c1=[.5, .42]),
    F('m_entierro', 'Murió', rotulo='San Salvador, enero de 2010'), F('f10_ji_075', 'del corazón'), F('f10_chira_c', 'Unos años', z=[1.3, 1.38], c0=[.3, .45], c1=[.3, .42]), F('f10_chira_diario', 'El que lustraba', z=[1.25, 1.35], c0=[.72, .4], c1=[.75, .5]), F('f10_ji_073', 'terminó viajando'),
]
SON['p10'] = [S('el trompudo', 'p10_personajes', 58.57, 5.95)]
P['p09'] = 'f09_cq_b'
T['p09'] = [
    F('m_gallardo'), E('i_pasillo_radio', 'corría por'), E('i_tocadiscos', 'Ponía un disco'), A('g09_cuenta_radio', 'A la hora del almuerzo', 52), A('g09_nota', 'buscaban la canción', 44, recorte=[0, 0, 1, .8]),
    A('c6_1986', 'fue el primer', 0, rotulo='Canal 6'), F('f09_cq_b', 'el que le quedó', rotulo='¿Cómo Quedaron?, Canal 12'),
    A('g09_habla94', 'Había una frase', 28), A('gol_zapata', 'con los jugadores', 3), F('f09_cq_a', 'decía lo que', c0=[.55, .4], c1=[.55, .36]), A('g09_habla94', 'habló mal', 40), A('g09_entrada94', 'Él mismo contaba', 64, rotulo=CQ),
    A('g09_entrada94', 'Duró hasta', 56.5), F('f09_gallardo_b', 'Se fue del canal', c0=[.5, .4], c1=[.5, .36]), F('f09_gallardo_2024', 'con 1900'), F('f09_gallardo_2024b', 'ya enfermo', c0=[.6, .4], c1=[.6, .36]),
    F('f09_gallardo_rucks', 'los músicos'), F('f09_gallardo_c', 'Murió', c0=[.55, .42], c1=[.57, .4]), F('x09_rojo', 'nos quedó la pregunta', c0=[.55, .4], c1=[.55, .37]), A('gol_zapata', 'cada vez que', 0),
]
SON['p09'] = [S('otro en la otra', 'g09_cuenta_radio', 40.02, 5.75, rotulo='Sergio Gallardo'), S('en canal 12', 'g09_entrada94', 20.5, 6.25, video='g09_entrada94', video_desde=20.5, rotulo='¿Cómo Quedaron?, Canal 12, 1994'), S('partido cómo quedaron', 'g09_entrada94', 71.1, 2.35)]
P['p08'] = 'f08_peri_b'
T['p08'] = [
    F('f08_ji_078', 'somos los personajes'), F('f08_peri_b', 'esa canción', c0=[.5, .35], c1=[.5, .32]), F('f08_ji_079', 'el que salía', c0=[.72, .35], c1=[.74, .33]), A('p08_periquito', 'Cantaba desde', 62), F('m_periquito', 'las canciones para'),
    A('p08_periquito', 'le dice', 84), A('ji_cancion', 'Lo que casi', 14), A('ji_volcan', 'El Boquerón', 0), A('ji_lago', 'San Vicente', 0), A('ji_iglesia', 'la catedral', 0), A('ji_cancion', 'Cuenta', 22),
    E('i_canaveral', 'cortadores'), A('v_cortadores', 'les regalaban', 4.5, cy=0), F('f08_ji_079', 'murió en enero', z=[1.3, 1.38], c0=[.74, .35], c1=[.74, .33]), A('ji_cancion', 'cada vez que una', 34), F('f08_ji_071', 'el nieto'), A('p08_periquito', 'vuelve a trabajar', 104),
]
SON['p08'] = [S('estás cantando', 'ji_cancion', 17.62, 5.65, rotulo='Jardín Infantil, Canal 2'), S('las escribía él', 'p08_periquito', 92.73, 8.2, rotulo='El Tío Periquito en televisión')]
P['p07'] = 'f07_chil_em1'
T['p07'] = [
    F('f07_chil_em1', 'Vos sos'), F('f07_chil_b', 'Saúl', rotulo='Óscar Saúl Avelar, Chilango'), F('f07_chil_e', 'En la tele lo', c0=[.6, .35], c1=[.65, .32]), F('f07_chil_aniceto', 'compartiendo'),
    A('h07_chilango_sala', 'Con ese personaje', 40), A('la80_calle', 'por Estados Unidos', 6, rotulo='Los Ángeles, mediados de los 80'), F('f07_chil_cipitio', 'En un festival'), F('f07_chil_em1', 'lo presentaron'),
    A('v_risas', 'no paraba', .3), F('f07_chil_c', 'Y no solo'), F('f07_chil_b', 'al otro lado', z=[1.2, 1.3], c0=[.6, .45], c1=[.62, .45]), F('m_chilem', 'Murió'), F('f07_chil_a', 'El diario El Mundo'),
    A('tqef_presenta', 'un solo capítulo', 0), A('h07_chilango_sala', 'anda por el', 72), A('tqef_risa', 'Se hizo para', 0), H('i_familia_ee', 'ahora lo puede'),
]
SON['p07'] = [S('vos sos', 'h07_chilango_sala', 79.33, 10.5, cy=0, rotulo='Todo Queda en Familia, Canal 12')]
P['p06'] = 'm_cast'
T['p06'] = [
    F('m_cast'), F('f06_cast_81c', 'fue a preguntar', rotulo='Salvador Castellanos, 1981', c0=[.5, .3], c1=[.5, .3]), F('m_castjoven', 'que la prueba'), E('i_tombola', 'Solo tenía que'), F('f06_cast_81c', 'Le temblaban', z=[1.3, 1.38], c0=[.55, .3], c1=[.55, .28]),
    F('m_cast85', 'Cuatro años después', rotulo='Equipo de Al Día, Canal 12'), F('m_castf', 'En noviembre'), F('f06_cast_84c', 'empezaron a', c0=[.45, .3], c1=[.45, .28], z=[1.08, 1.16]), A('c06_buenosdias89', 'Él cuenta', 10), A('taca_pista', 'le ofreció sacarlo', 8, recorte=[.14, .14, .86, .86]),
    E('i_valijas', 'Podían irse'), A('c06_buenosdias89', 'Lo habló con', 32), F('f06_cast_e', 'y se quedaron'), F('f06_cast_c12', 'dormían en'), A('la80_caminan', 'Si vos ya', 1.7, recorte=[0, 0, 1, .75], rotulo='Los Ángeles, mediados de los 80'), A('c06_despedida22', 'Fue corresponsal', 5),
    A('c06_mitch', 'Cuando pasó', 5, rotulo='Centroamérica, 1998'), A('c06_mitch', 'Filmaban', 16), F('f06_cast_tele', 'Por esa cobertura', c0=[.5, .28], c1=[.5, .26], z=[1, 1.05]), A('c06_despedida22', 'Dejó las noticias', 33),
    A('c06_pastor_surf', 'Hoy es pastor', 38.6), F('m_surf25', 'Predica en'), F('f06_cast_surf', 'en la misma costa'), F('m_castd', 'con una tabla'),
]
SON['p06'] = [S('en canal 12', 'c06_buenosdias89', 48.95, 5.5, rotulo='Buenos Días, Canal 12, 1989'), S('a descansar', 'c06_descalzo', 13.97, 8.05, recorte=[.5, .05, 1, .78], rotulo='Salvador Castellanos, 2025')]
P['p05'] = 'f05_pan_0'
T['p05'] = [
    E('i_radio_madrugada'), F('f05_pan_0', 'en el radio'), E('i_radio_madrugada', 'Para la gente', z=[1.2, 1.3]), F('m_pan22', 'Se llamaban'), F('m_pan21', 'ella era locutora'), F('f05_pan_h', 'Su hijo cuenta', c0=[.5, .35], c1=[.5, .33]),
    F('m_pan19', 'Él escribía'), F('f05_pan_20', 'Y él nos dejó', c0=[.5, .35], c1=[.3, .35]), A('f05_tocador', 'arriba con la', 60), A('g3_70s_calles_gente', 'Fue para las', 12, recorte=[.03, .12, .97, .86], rotulo='El Salvador, años 70'),
    F('m_pan14', 'perdieron a una'), F('m_pan13', 'levantaron un circo'), E('i_circo_lona', 'lo sostuvieron'), F('m_pan13', 'una sola regla', z=[1.15, 1.25]),
    F('m_pan16', 'murió en', rotulo='Sello de Correos, 1996'), A('f05_regreso2014', 'Él siguió', 5), F('m_hijos', 'el hijo quiso'), A('f05_regreso2014', 'Le dijeron', 30), A('f05_regreso2014', 'Así que el papá', 12), A('f05_regreso2014', 'Murió en enero', 38), F('f05_pan_22', 'Todavía no habías', c0=[.5, .35], c1=[.5, .33]),
]
SON['p05'] = [S('peleando estos dos', 'f05_tocador', 66.72, 11.6, video='f05_tocador', video_desde=36, marco=True, rotulo='Pánfilo y Doña Terésfora, grabación de un casete'), S('todavía se canta', 'f05_picon', 20.38, 5.44, video='f05_tocador', video_desde=60, marco=True, recorte=[0, 0, 1, 1])]
P['p04'] = 'f04_cuatro'
T['p04'] = [
    E('i_chinaca'), E('i_peluca', 'El hijo del dueño'), A('z04_funcion', 'Se llama Carlos', 5, rotulo='Carlos Sandoval, Pizarrín'), F('f04_piz_a', 'Esa noche nació', c0=[.5, .4], c1=[.5, .36]), F('m_pronto', 'En ese mundo', rotulo='Jorge Alfredo Cárcamo, Prontito'),
    A('z04_prontito_fotos', 'Pansón', 24, recorte=[.15, .1, .87, .87]), F('x04_pronto', 'Antes de ser', c0=[.55, .35], c1=[.55, .33], z=[1, 1.05]), A('z04_dpto89_set', 'En 1984', 26), A('z04_abrazo', 'y él cuenta', 16), F('f08_ji_071', 'Cada niño'), F('f04_piz_b', 'se iba con una', c0=[.5, .4], c1=[.5, .38]),
    F('f04_pron_a', 'En agosto', c0=[.5, .3], c1=[.5, .28], z=[1, 1.05]), A('z04_dpto89_set', 'Ese mismo año', 30), F('f04_cuatro', 'De aquellos', c0=[.5, .32], c1=[.5, .35]), F('f04_piz_25d', 'es el último', c0=[.5, .4], c1=[.5, .36]),
    A('z04_pizarrin2018', 'tuvo un derrame', 32.3, recorte=[0, 0, .85, .71], cy=.2), H('i_familia_ee', 'Ha actuado'), A('z04_abrazo', 'cuenta que una vez', 40), A('ji_cancion', 'Casi no se', 48), F('f04_piz_25b', 'En enero', rotulo='Enero de 2025', c0=[.55, .4], c1=[.55, .36]), F('f04_piz_25a', 'pintándose', c0=[.6, .4], c1=[.62, .4]),
]
SON['p04'] = [S('y salió él', 'z04_funcion', 18.6, 6.75, rotulo='Carlos Sandoval, Pizarrín, 2021'), S('en el circo', 'z04_dpto89_set', 19.17, 5.95, rotulo='Canal 2, 8 de octubre de 1989'), S('acordaba de la canción', 'z04_salupues', 27.88, 4.2, recorte=[.2, .2, 1, 1], rotulo='Carlos Sandoval, 2021')]
P['p03'] = 'x03_dpt2'
T['p03'] = [
    F('m_rucks'), A('t05_ilopango', 'a Ilopango llegó', 8, rotulo='Ilopango'), F('x03_rucks86', 'Su papá trabajaba', c0=[.5, .32], c1=[.5, .3], z=[1, 1.05]), A('taca_pista', 'evacuaron', 8, recorte=[.14, .14, .86, .86]), F('m_staff', 'dijo que se quedaba'), E('i_cuarto_discos', 'con el toque de'), A('r03_hoy_satelite', 'Él lleva la cuenta', 40, rotulo='Daniel Rucks, 2026'),
    A('r03_hoy_satelite', 'A la tele entró', 8), E('i_tele_apagada', 'se cayó el'), A('r03_primer_dpto87', 'Le pusieron la', 62, recorte=[.13, .14, .87, 1], cy=.15), F('p02_rucks_retrato', 'llegaron telegramas'), E('i_pared_pelicula', 'Los domingos'), E('i_pared_pelicula', 'una cámara filmaba', z=[1.2, 1.3]), A('dpt_rucks87', 'Le pidieron', 0),
    A('dpt_publico', 'Llegó a durar', 1), A('r03_carro88', 'Regalaba carros', 24, rotulo='Domingo para Todos, 1988'), A('r03_jirafa98', 'una vez se subió', 5), A('r03_jirafa98', 'No estaba', 12), A('r03_jirafa98', 'rodando', 29),
    F('x03_dpt2', 'Lo dejó', c0=[.5, .4], c1=[.5, .45]), A('r03_hoy_basta', 'Estaba un', 22), F('f03_rucks_hoy', 'Años después', c0=[.45, .35], c1=[.45, .33]), A('r03_hoy_satelite', 'Es arquitecto', 46), A('r03_despedida2000', 'músico', 48.5), F('f03_rucks_86b', 'sigue trabajando', c0=[.55, .45], c1=[.55, .42]), F('m_rucks', 'Aquel cipote'),
]
SON['p03'] = [S('para esas horas', 'r03_primer_dpto87', 52.57, 5.8, rotulo='Primer Domingo para Todos, 3 de mayo de 1987'), S('en el año 2000', 'r03_hoy_basta', 6.18, 11.0, rotulo='Daniel Rucks, junio de 2026')]
P['p02'] = 'xf02_ani_b'
T['p02'] = [
    F('xf02_ani_b', 'uno de cipote', c0=[.5, .35], c1=[.5, .33]), F('m_ani', 'Carlos Álvarez', rotulo='Carlos Álvarez Pineda'), E('i_maestro', 'era maestro'), A('h03_aniceto', 'El campesino le', 73.2, marco=True), F('xf02_ani_d', 'el nombre también', c0=[.5, .35], c1=[.5, .33]), F('xf02_ani_e', 'Con la camisa', c0=[.5, .4], c1=[.5, .36]),
    A('a02_sala', 'la gente se', 53, rotulo='Todo Queda en Familia, Canal 12'), F('p04_aniceto_oficina_para_todos', 'Todos teníamos', c0=[.5, .35], c1=[.55, .35]), A('a02_sala', 'El que se', 40), A('a02_puntadas_b', 'Hasta los anuncios', 50), F('f07_chil_aniceto', 'todavía hay quien'),
    F('m_lentes', 'la Asamblea'), F('m_anibn', 'Al año siguiente'), F('m_portada', 'Murió en junio', rotulo='El Diario de Hoy, junio de 1993'), F('f02_ani_vela', 'Cientos de', z=[1.35, 1.4], c0=[.65, .5], c1=[.65, .5]), F('m_ani', 'Iban a enterrar'),
    A('a02_puntadas_a', 'De toda esta', 50), A('a02_cabina', 'es el que más', 97), F('xf02_ani_b', 'estaba hablando', c0=[.5, .35], c1=[.5, .33]),
]
SON['p02'] = [S('cipote es tonto', 'a02_cabina', 72.88, 6.3, rotulo='Aniceto llama a la radio'), S('salía ganando', 'a02_puntadas_a', 42.23, 8.65, rotulo='Las Puntadas de Aniceto, con el Chele Ávila')]
P['p01'] = 'm_willie'
T['p01'] = [
    A('w01_davis86', 'Lo que mucha', 52, rotulo='Willie Maldonado, 1986'), A('w01_guate60', 'trabajaba en', 21, recorte=V, cy=.25, rotulo='Ciudad de Guatemala, años 60'), F('m_heredia', 'Leonardo Heredia', rotulo='Leonardo Heredia'), F('m_1971', 'le puso una', rotulo='Willie Maldonado, 1971'), E('i_valija_guate', 'y me regreso'),
    F('f01_wil_bn', 'En 1976 estrenó', c0=[.5, .45], c1=[.5, .45]), A('w01_1977', 'con el programa arriba', 92), A('w01_1977', 'Los médicos', 37), A('w01_1977', 'Un sábado de', 57),
    A('w01_davis86', 'Tardó casi', 42), A('w01_fds88', 'volvió en 1987', 6, rotulo='Fin de Semana, Canal 4, 1988'), A('fds_juntos', 'que casi todos', 0), E('i_cerveza', 'lo de la cerveza'), A('w01_hoy_telemundo', 'Él cuenta', 12), A('fds_set', 'un programa de', 0), A('w01_fds88', 'Le pagaban', 24), A('w01_hoy_telemundo', 'Solo había', 5),
    A('fds_general', 'A pocos días', 0), E('i_cerveza', 'una cerveza y', z=[1.15, 1.25]), A('w01_fds88', 'Les dijo', 44),
    F('f01_wil_fds2005', 'Se vino', rotulo='Fin de Semana, 2005', c0=[.5, .4], c1=[.5, .4]), F('m_wilfds', 'Fin de Semana duró'), F('m_esposa', 'perdió a', rotulo='Willie y Magdalena'), F('f01_wil_esposa2', 'ese mismo año', c0=[.5, .42], c1=[.5, .4]), F('m_willie', 'Estuvo mucho'), A('w01_hoy_vigente', 'volvió', 9), F('f01_wil_2026a', 'fue a una', rotulo='Willie Maldonado, 2026'),
    A('w01_hoy_firma', 'él ya no puede', 30), A('w01_hoy_firma', 'el hijo le', 9), F('m_wil26', 'Habló más'), A('w01_hoy_gracias', 'se despidió', 14), A('w01_hoy_gracias', 'el cariño de', 40), F('m_willie', 'Venía por'),
]
SON['p01'] = [S('y me regreso', 'w01_hoy_seis', 16.77, 4.5, rotulo='Willie Maldonado, 2026'), S('estrenó Fin de Semana', 'w01_1977', 49.92, 5.1, rotulo='Fin de Semana, 31 de diciembre de 1977'), S('buscaran a otro', 'w01_hoy_telemundo', 23.82, 7.35), S('de dos horas', 'w01_hoy_gracias', 5.5, 7.9, rotulo='Willie Maldonado, 2026')]
T['99_cierre'] = [
    E('i_tele_apagada'), F('f08_ji_077', 'esperando el otro', z=[1.15, 1.2], c0=[.48, .5], c1=[.48, .5]), E('i_suelo_tele', 'Así lo creíamos'), F('f05_pan_h', 'Tenían dolores', c0=[.5, .35], c1=[.5, .33]), F('m_pan13', 'circos que'), A('r03_carro88', 'programas que', 34), F('f04_piz_25c', 'Pero llegaban'), F('f04_piz_25b', 'se pintaban', c0=[.55, .4], c1=[.55, .36]),
    H('i_abuelos_telefono', 'Si todavía'), A('z04_dpto89_set', 'Preguntales', 66), H('i_familia_ee', 'Y si están'), F('f08_ji_078', 'Nos faltaron'), F('p01_willie_rucks_ramos', 'a quién más'), A('ji_cancion', 'desde dónde', 46), F('f04_piz_a', 'Ya se va', c0=[.5, .4], c1=[.5, .36]),
]
if __name__ == '__main__':
    v = json.load(open(D + 'video.json'))
    for s in v['secciones']:
        s['tomas'] = T.get(s['id'], []); s['sonidos'] = SON.get(s['id'], [])
        if s['id'] in P: s['placa_img'] = P[s['id']]
    json.dump(v, open(D + 'video.json', 'w'), ensure_ascii=False, indent=1)
