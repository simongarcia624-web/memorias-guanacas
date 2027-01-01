# p08 San Miguel - voz: toma 2
P['p08']='f_sanmiguel_05'
T['p08']=[
 F('f_nejapa_08c','acordaste el','push','Nejapa'),
 E('i_fraile','Siguió su camino'),
 F('f_sanmiguel_02','junio de 1586','push','San Miguel y su volcán'),
 E('i_incendio_sm','Encontró la ciudad','push',z=[1.2,1.3],c0=[0.55,0.45],c1=[0.55,0.45]),
 F('f_nahuizalco_1896c','Las casas eran','push','Casas de paja: Nahuizalco, 1896'),
 E('i_sm_quemada','Los alcaldes y'),
 E('i_campanas','Agarraron las campanas'),
 A('g_1946_san_salvador',106,'con ellas a','Carretas en El Salvador, 1946',recorte=[0,0.05,1,0.8]),
 E('i_pleito','Los demás se'),
 E('i_convento','Del convento no'),
 E('i_fraile_escribe','Y al fraile','push',rotulo='Relación del viaje de fray Alonso Ponce, 1586'),
 E('i_gato','un gato agarró','lento'),
 E('i_gato','la candela en','push',z=[1.3,1.4],c0=[0.5,0.5],c1=[0.5,0.5]),
 F('f_nahuizalco_1896d','una casa que','push'),
 E('i_incendio_sm','Unos vecinos llegaron','lento'),
 F('f_sanmiguel_06c','nombre es por','push','San Miguel arcángel, Guido Reni'),
 F('f_sanmiguel_04c','Pero al nacer','push','Catedral de San Miguel'),
 F('f_sonsonate_06d','San Miguel de','push','Mapa holandés del siglo XVII',pieza=['de la Frontera','frontera','','San Miguel de la Frontera, 1530'],z=[1.35,1.4],c0=[0.39,0.64],c1=[0.39,0.64]),
 F('f_sanmiguel_08c','Se dice que','lento','Volcanes de San Miguel'),
 F('f_sanmiguel_10c','y cuando el','push','San Miguel, foto antigua')]
# Faltan generar: i_sm_quemada e i_convento. Si no salen:
ALT={'Los alcaldes y':E('i_incendio_sm','Los alcaldes y','lento'),'Del convento no':E('i_pleito','Del convento no','push',z=[1.3,1.4],c0=[0.2,0.3],c1=[0.2,0.3])}
