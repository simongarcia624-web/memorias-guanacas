# p06 Panchimalco - voz: toma 2. c06_palmas = "Panchimalco celebra el día de las palmas" (logo arriba a la derecha: se recorta).
# c06_pueblo_1970s NO se usa: la iglesia que muestra no es la de Panchimalco.
P['p06']='f_panchimalco_06'
AB=[0,0.24,0.76,1]; IZ=[0,0,0.69,0.69]
T['p06']=[
 F('f_panchimalco_01c','Pantli bandera','push','Panchimalco, 1974',pieza=['Panchimalco','Pan','','pantli = bandera']),
 F('f_mejicanos_09pc','Chimalli escudo','push','Escudos en el Lienzo de Tlaxcala, siglo XVI',pieza=['Panchimalco','chimal','','chimalli = escudo']),
 F('f_panchimalco_06','Y al final','push',pieza=['Panchimalco','co','','lugar de escudos y banderas']),
 E('i_guerreros','Parece nombre para'),
 A('c06_palmas',47.35,'pero llegá en','Panchimalco',recorte=AB),
 A('c06_palmas',114.35,'empiezan las',recorte=[0,0.08,0.69,0.77]),
 F('f_panchimalco_07','familias salen','push','Procesión de las palmas, Panchimalco'),
 A('c06_palmas',49.35,'vestidas de flores',recorte=AB),
 A('c06_palmas',28.35,'Las flores se',recorte=IZ),
 A('c06_palmas',32.7,'los cipotes aprenden',recorte=[0,0.05,0.69,0.74]),
 F('f_panchimalco_08c','De eso se','push','Panchimalco'),
 A('c06_palmas',110.0,'la de las Flores','Cofradía de las Flores y las Palmas · Unesco, 2025',recorte=IZ),
 A('c06_palmas',119.3,'En diciembre de',recorte=AB),
 A('c06_palmas',125.3,'la Unesco la',recorte=IZ),
 F('f_panchimalco_07vc','Fue la primera','push')]
