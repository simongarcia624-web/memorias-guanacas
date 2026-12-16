import json,re,subprocess
R='/home/claude/memorias-guanacas/'; V=R+'videos/06-colon-70-80/'
viejo=json.loads(subprocess.run(['git','-C',R,'show','20987f5:pedidos/imagenes-colon06.json'],capture_output=True,text=True).stdout)
P={x['nombre']:(x['tipo'],x['prompt']) for x in viejo['extra']}
S=' SIN letras, SIN logos, SIN números, SIN carteles, SIN marcas.'
def N(n,t,p): P[n]=(t,p+S)
N('g_huevos10','E','Año 1972. Primer plano cenital: diez huevos de gallina, marrones y blancos, en un huacal de morro sobre una mesa de madera con mantel plástico floreado; luz de la mañana.')
N('g_dos_huevos','E','Año 1988. Primer plano: solo dos huevos de gallina, marrones, sobre la misma mesa de madera con mantel plástico floreado; mucho espacio vacío en la mesa; luz suave de ventana.')
N('g_gallina','E','Año 1975. Patio de una casa salvadoreña humilde: una niña de unos 7 años, agachada, saca con cuidado un huevo de un nido de zacate debajo de una gallina; pared repellada celeste, macetas en latas, luz de la mañana.')
N('g_soda_tienda','E','Año 1975. Dos niños salvadoreños parados en la puerta de una tienda de esquina toman soda roja en botellas de vidrio lisas, sin etiqueta; detrás, un mostrador de madera y una hielera metálica; luz de la tarde.')
N('g_destapador','E','Año 1976. Primer plano: la mano de un hombre abre una botella de vidrio lisa de soda en un destapador metálico atornillado a la pared pintada de una tienda; la tapita sale. Mano anatómicamente correcta.')
N('g_azucar','E','Año 1972. Primer plano: una vendedora de tienda sirve azúcar blanca con una cuchara de metal en una bolsa de papel de empaque, sobre el platillo de una balanza antigua; mostrador de madera.')
N('g_cerveza_mesa','E','Año 1974. Un papá salvadoreño de unos 40 años, con camisa de trabajo, descansa el sábado en el corredor de su casa con una botella de cerveza de vidrio marrón lisa, sin etiqueta, y un vaso sobre la mesa; su hijo de 12 años conversa con él.')
N('g_leche','E','Año 1972. Primer plano: un litro de leche en botella de vidrio lisa y un vaso servido, sobre una mesa con mantel plástico; una mano de niño toma el vaso; luz de la mañana.')
N('g_desayuno','C','Desayuno salvadoreño servido en un plato de peltre: dos huevos estrellados, frijoles refritos, un trozo de queso fresco, dos tortillas gruesas de maíz envueltas en una manta y una taza de café negro, sobre mesa de madera.')
N('g_desayuno2','C','Primer plano de un plato de peltre con frijoles refritos, queso fresco desmoronado y huevo estrellado, y al lado una tortilla salvadoreña gruesa de maíz; vapor suave.')
N('g_fuego','E','Año 1973, antes del amanecer. Una señora salvadoreña con delantal enciende la leña de una plancha de ladrillo repellado con comal, en la cocina de su casa; la única luz es la del fuego y un poco de azul en la ventana; está sola.')
N('g_come_ultima','E','Año 1978. Una señora salvadoreña de unos 45 años, con delantal, se sienta sola a desayunar en la mesa de la cocina, con varios platos vacíos alrededor; luz suave de media mañana.')
N('g_peluqueria','E','Año 1976. Interior de una peluquería de barrio en San Salvador: un peluquero con bata celeste le corta el pelo a un hombre sentado en un sillón antiguo de hierro y cuero; espejo grande, frascos de vidrio, paredes color verde agua, ventilador.')
N('g_pelo_mano','E','Año 1976. Primer plano: un peluquero con tijera y peine de metal corta el pelo negro de la nuca de un hombre salvadoreño cubierto con una capa blanca. Manos anatómicamente correctas.')
N('g_tabla','E','Año 1976. En una peluquería de barrio, un niño salvadoreño de unos 5 años, serio, está sentado sobre una tabla de madera atravesada en los brazos del sillón, con una capa blanca; el peluquero le corta el pelo y el papá mira de pie con los brazos cruzados.')
N('g_verduras','E','Año 1973. Primer plano cenital: papas, tomates, un repollo partido y güisquiles verdes (chayotes) en cuatro montones sobre un canasto de mimbre en un mercado salvadoreño.')
N('g_balanza','E','Año 1974. Una vendedora de mercado salvadoreña con delantal de vuelos pesa papas en una balanza de platillos colgante; canastos de verdura alrededor.')
N('g_carne','E','Año 1972. Puesto de carne en un mercado de San Salvador: un carnicero con delantal blanco corta un trozo de res sobre un tronco de madera; piezas colgadas de ganchos, balanza; una señora con canasto espera. Sin sangre a la vista.')
N('g_sopa','C','Sopa de res salvadoreña servida en un plato hondo, con trozos de carne, elote, güisquil, papa, zanahoria y repollo, con limón y tortillas al lado, sobre una mesa familiar.')
N('g_almuerzo','E','Año 1975. Almuerzo de domingo: una familia salvadoreña de seis personas sentada a la mesa; la mamá le sirve sopa al papá; mantel plástico, platos de peltre, sillas de madera distintas entre sí.')
N('g_cafe_bolsa','E','Año 1977. Primer plano: una mano de mujer recibe en el mostrador de una tienda una bolsita de papel con café molido; granos de café sobre la madera. Mano anatómicamente correcta.')
N('g_helada','E','Año 1975. Un cafetal de Brasil después de una helada: hileras de cafetos con las hojas secas y quemadas color café oscuro, escarcha en el suelo, amanecer frío; un agricultor brasileño de espaldas mira su plantación.')
N('g_cafe_pan','C','Media tarde en una casa salvadoreña: una taza de peltre con café negro humeante y una semita salvadoreña y pan dulce en un plato, sobre una mesa con mantel de cuadros.')
N('g_contador','E','Año 1980. Primer plano de un contador de luz eléctrica antiguo, redondo, de vidrio y metal, en la pared exterior repellada color crema de una casa de colonia, con cables.')
N('g_apagon','E','Año 1984, de noche, durante un apagón. Una familia salvadoreña en la sala de su casa, alrededor de una mesa con dos candelas blancas encendidas; el televisor está apagado al fondo; sombras largas, luz solo de las candelas.')
N('g_gaveta_candela','E','Año 1984, de noche. Primer plano: la mano de una señora saca candelas blancas y una caja de fósforos lisa de la gaveta de un mueble de madera, alumbrada por un fósforo encendido.')
N('g_puerta_noche','E','Año 1984, noche de apagón. Vecinos salvadoreños platican sentados en sillas en la acera, frente a la puerta de una casa de colonia; calle oscura, una candela en el piso, cielo azul oscuro.')
N('g_carro_nuevo','E','Año 1972. En una calle de una colonia de San Salvador, una docena de vecinos, adultos y niños, rodea y admira un carro sedán pequeño, rojo y nuevo, genérico; un hombre con camisa blanca muestra la puerta abierta, orgulloso.')
N('g_anuncio_lee','E','Navidad de 1972. Un hombre salvadoreño sentado a la mesa de su casa lee un periódico abierto, con los textos borrosos e ilegibles; al fondo, un arbolito de Navidad sencillo.')
N('g_remesa_lee','E','Año 1979. Una mamá salvadoreña de unos 50 años lee una carta de papel junto a la ventana de su casa, con un sobre de correo aéreo en la otra mano; emoción contenida; la carta no se lee.')
N('g_billete_mano','E','Año 1972. Un niño salvadoreño de 8 años, visto de espaldas, camina por una calle empedrada de su barrio con el puño cerrado apretando un billete doblado que casi no se ve; lleva una bolsa de manta.')
N('g_espera_puerta','E','Año 1975. Una abuela salvadoreña con delantal espera parada en la puerta de madera pintada de su casa, mirando hacia la calle, con una sonrisa leve; luz de la tarde.')
t=open(V+'guion.md').read()
def txt(i):
    b=[x for x in re.split(r'^## ',t,flags=re.M)[1:]][i].split('\n',1)
    x=re.sub(r'\s*\[(RÓTULO|SUENA)[^\]]*\]','',b[1]); return b[0],re.sub(r'\n{3,}','\n\n',x).strip()
A='A';F='F'
def T(tipo,n,frase,mov=None,**k):
    d={'tipo':tipo,('clip' if tipo=='A' else 'img'):n,'frase':frase}
    if mov: d['mov']=mov
    d.update(k); return d
def a(n,frase,desde=0,**k): return T('A',n,frase,desde=desde,**k)
def f(n,frase,mov='push',**k): return T('F',n,frase,mov,**k)
def g(n,frase,mov='push',**k): return T(P[n][0],n,frase,mov,prompt=P[n][1],**k)
B80=dict(recorte=[.13,0,.85,1]); C80=dict(recorte=[.04,.1,1,.92])
secs=[]
def sec(id,i,tomas,placa=None,sonidos=(),**k):
    tit,x=txt(i); d=dict(id=id)
    if tit.startswith('Número'): d['numero']=21-i; d['titulo']=tit.split(': ',1)[1]
    d['texto']=x; d['tomas']=tomas
    if placa: d['placa_img']=placa
    if sonidos: d['sonidos']=list(sonidos)
    d.update(k); secs.append(d)
p72=lambda m,d:dict(precio=[m,d])
sec('00_intro',0,[
 g('g_huevos10',None,**p72('1 colón','10 huevos · San Salvador, 1972')),
 a('billete79','con un colón',3,rotulo='Billete de un colón, 22 de febrero de 1979'),
 g('g_dos_huevos','con ese mismo colón',**p72('1 colón','2 huevos · San Salvador, 1988')),
 a('v_gente','Hoy vamos a subir',0,rotulo='San Salvador, 1979'),
 a('n_coca_botellas','La soda',6.6,**C80), f('cine_caribe','el cine',rotulo='Cine Caribe, 1980'),
 a('n_santana_letrero','la entrada para ver',.4,cy=1.0),
 f('toyota2','Son precios de verdad',z=[1.0,1.1],c0=[.5,.3]), a('v_rev79','y casi todos van',4.5),
 a('v_aero2','está la cuenta',0,rotulo='Aeropuerto de Ilopango, 1979'), a('v_sonrisa','se fue a Estados',.2),
 a('v_bill79b','todo lo que cabía',9)])
sec('20_dulces',1,[
 g('g_cartucho',None,'lento'), g('g_pilon_puerta','Eso daban por','izq',**p72('5 centavos','Cartucho de dulces · Santa Tecla, años 70')),
 g('g_dulces_mano','Los quebrados no'), a('v_risas','Pero sabían igual',.3), g('g_pilon_puerta','cipotes y grandes','push',z=[1.2,1.3],c0=[.5,.55]),
 f('cc_dulces','Ahí iban el','baja',c0=[.5,.3],c1=[.5,.5],rotulo='Venta de dulces, Sonsonate, 1977'), f('cc_dulces','los caramelos y las',z=[1.2,1.35],c0=[.4,.75]),
 g('g_camioneta','La fábrica era','der'), f('cc_ninos','El Pilón cerró',rotulo='Sonsonate, 1977'),
 g('g_mandado','Pero el que pasó'), a('v_risas','con los dedos pegajosos',2.5)],'cc_dulces')
sec('19_huevo',2,[
 g('g_huevo',None,**p72('10 centavos','Un huevo · San Salvador, 1972')), a('v_esquina','El gobierno anotaba',5.8,rotulo='San Salvador, 1979'),
 a('ap_precios','muchos de los que',7.2,cy=.35), a('v_cipote','Era una cuenta que',3.2), g('g_mano','una moneda de'),
 g('g_huevos10','Y una docena',z=[1.1,1.2],**p72('1.20 colones','Una docena · 1972')), g('g_huevo','ya costaba quince','lento',z=[1.15,1.2],**p72('37 centavos','Un huevo en 1988 · 15 en 1979')),
 g('g_gallina','en muchas casas'), g('g_gallina','debajo de la gallina',z=[1.2,1.32],c0=[.5,.6])],'g_huevos10')
sec('18_pupusa',3,[
 a('v_comal',None,1,rotulo='El Salvador, 1979'), g('g_portal62','doña Margoth'), a('v_comal2','Unos clientes la vieron',.5), g('g_clientes62','y le preguntaron'),
 g('g_clientes62','a diez centavos cada',z=[1.18,1.28],**p72('10 centavos','Una pupusa · Santa Tecla, 1962')),
 f('cc_tecla75','Así cuenta la familia','lento',rotulo='Santa Tecla, 1975'), a('v_comal2','De los setenta y',5), a('v_comal','Hay quien las recuerda',5),
 a('v_cocinera','Pero la pupusa nunca',3.4), a('v_come','del tamaño',4.2,rotulo='El Salvador, años 70'), f('cc_tecla75','Así que este precio',z=[1.2,1.3],c0=[.35,.8]), a('v_caras','en qué año')],'cc_tecla75')
sec('17_soda',4,[
 g('g_soda_tienda',None,**p72('15 centavos','Una soda · San Salvador, 1972')), a('v_manos2','Con un colón alcanzaba',.2), a('v_vitrina','subió a veinte',.3,rotulo='San Salvador, 1979'), a('ap_kiosco','y ahí se quedó',3.5,rotulo='San Salvador, 1979'),
 a('v_quiosco','Después empezó a subir',1), a('n_coca_botellas','casi un colón entero',6.6,**C80,**p72('96 centavos','Una soda en 1988 · 60 en 1984')),
 a('n_coca_botellas','Venía en botella',7,**C80), a('n_coca_botellas','y la botella no',15.6,**C80), g('g_soda_tienda','Había que tomársela',z=[1.15,1.25]), a('ap_coca','o dejar el envase',4.5,cy=.6),
 a('v_esperan','Por eso tanta gente',0,rotulo='San Salvador, 1979'), a('v_quiosco','la banca de la',4), g('g_destapador','y la tapita cayendo')],'pl_tienda')
sec('16_bus',5,[
 a('ap_bus_tecla',None,5.5,**p72('15 centavos','Pasaje urbano · finales de los 70')), a('ap_ventanas','se pagaban',3,cy=.2),
 a('bus80_calle','A comienzos de los',5.6,**B80,**p72('20 centavos','Comienzos de los 80')), a('bus80_puerta','Y en los años de',8.7,recorte=[.13,0,.85,.86],**p72('25 centavos','Años de Duarte')),
 a('v_ss70b','Así se oía',0,recorte=[.07,0,.95,1],rotulo='San Salvador, años 70'),
 a('ap_cobrador','El cobrador iba',7), a('bus80_techo','Y al mediodía',14.8,**B80), a('bus80_usulutan','siempre cabía uno',17.6,recorte=[.03,.2,.97,1],cy=.3)],'pl_bus',
 [dict(despues='Así se oía un bus en San Salvador',clip='ap_cobrador',desde=8.9,dur=4.8,rotulo='San Salvador, 1979')])
sec('15_peseta',6,[
 f('mtodas',None), f('m25','Era la peseta',**p72('25 centavos','La peseta, o la choca')), f('m50','era el tostón',**p72('50 centavos','El tostón')), a('v_manos2','Y al colón',.2,**p72('1 colón','El peso')),
 a('v_uvas','se hacía con una',2.8,rotulo='San Salvador, 1979'), g('g_azucar','comprar una libra',**p72('25 centavos','Libra de azúcar · San Salvador, 1972')),
 a('v_80puesto','una peseta servía',1.2), a('ap_kiosco','La Pepsi tenía',3.5,rotulo='San Salvador, 1979'), f('m25','y una peseta',z=[1.1,1.2]), a('v_nina','Contanos cómo',2,rotulo='San Salvador, 1979')],'mtodas',
 [dict(despues='la anunciaban así',clip='r02_pepsi',desde=3.0,dur=4.4,video='v_g_tapitas',rotulo='Radio Femenina, 1984')])
PIL=dict(cy=0.0)
sec('14_cerveza',7,[
 a('v_gente',None,0,rotulo='San Salvador, 1979'), a('n_pils_vaso','casi no se movió',0,**PIL), a('n_pils_etiqueta','la cerveza costó',0,rotulo='Comercial de Pilsener, 1989',**PIL,**p72('50 centavos','Una cerveza · de 1969 a 1978')), 
 a('v_ninos03','Pensalo un momento',.2), g('g_cerveza_mesa','ya era un muchacho'), a('n_pils_chorro','subió a sesenta',0,**PIL,**p72('1.16 colones','Una cerveza en 1983 · 0.65 en 1979')),
 a('v_puerta','Por eso cuando los',0,rotulo='San Salvador, 1979'), a('v_calle2','Hubo años en que',1,rotulo='San Salvador, 1979'), g('g_leche','Ese mismo tostón',**p72('50 centavos','Un litro de leche · 1972'))],'g_cerveza_mesa')
sec('13_desayuno',8,[
 a('n_casa_sv',None,0,rotulo='El Salvador, años 80'), g('g_come_ultima','Cuánto costaba el'), g('g_desayuno','un plato de frijoles'), g('g_desayuno2','Con los precios',**p72('56 centavos','Un desayuno · precios de 1973')),
 g('g_desayuno','ese mismo plato','lento',z=[1.15,1.22],**p72('2.64 colones','El mismo desayuno · 1988')), a('v_cocinera','Es una cuenta nuestra',3.4), g('g_fuego','la señora que se'), g('g_come_ultima','y que se sentaba',z=[1.12,1.22])],'g_desayuno')
sec('12_pelo',9,[
 g('g_peluqueria',None,**p72('75 centavos','Un corte de pelo · San Salvador, 1976')), f('m25','le daban de vuelto'), g('g_pelo_mano','De ahí en adelante'),
 g('g_peluqueria','el mismo corte','push',z=[1.15,1.25],c0=[.5,.45],**p72('7.40 colones','El mismo corte · 1988')), a('v_cipotes2','A los cipotes no',.6,rotulo='San Salvador, 1979'), g('g_tabla','Les ponían una tabla'), g('g_tabla','y el papá decidía',z=[1.2,1.3],c0=[.5,.4])],'g_peluqueria')
sec('11_mercado',10,[
 a('v_merc1',None,.2,rotulo='Mercado, El Salvador, años 70'), g('g_verduras','una libra de papas'), g('g_balanza','Cuatro libras de verdura',**p72('98 centavos','Las cuatro libras · 1973')),
 g('g_verduras','esas mismas cuatro',z=[1.15,1.25],**p72('4.10 colones','Las mismas cuatro libras · 1988')), f('cc_cojute','Estas fotos son','baja',c0=[.5,.28],c1=[.5,.4],rotulo='Mercado de Cojutepeque, 1977'),
 f('cc_sonso2','y de Sonsonate','lento',rotulo='Mercado de Sonsonate, 1977'), f('cc_naranjas','La niña de las',c0=[.55,.5],rotulo='Cojutepeque, 1976'), f('cc_pollitos','El cipote de los','baja',c0=[.5,.28],c1=[.5,.55],rotulo='Sonsonate, 1977'),
 f('cc_hierbas2','El hombre que vendía','lento',rotulo='Sonsonate, 1977'), a('v_merc3','Y así sonaba'), a('v_merc6','Ahí se preguntaba'), a('v_merc1','y se pedía un',4)],'cc_sonso2',
 [dict(despues='Y así sonaba un mercado en los ochenta',clip='amb_mercado',desde=0.45,dur=3.4,rotulo='El Salvador, 1984')])
sec('10_cine',11,[
 g('g_cine_cola',None,'izq'), a('v_ss70b','En los de barrio',0,recorte=[.07,0,.95,1],rotulo='San Salvador, años 70',**p72('0.40 a 0.80','Cines de barrio · 1973')), g('g_cine_sala','En el Nacional',**p72('1 colón','Nacional, Fausto y Roxy · 1973')),
 f('cine_apolo','El Apolo','lento',rotulo='El edificio del Apolo, hoy',**p72('1.50 colones','Cine Apolo · 1973')), f('cine_caribe','Y en el Caribe',rotulo='Cine Caribe, 1980',**p72('2.50 colones','Caribe y Deluxe · 1973')),
 a('v_vitrina','O sea que la',.3,rotulo='San Salvador, 1979'), g('g_cine_cola','El que no la',z=[1.15,1.25]), a('v_cipote','Un salvadoreño dejó',.2), g('g_cine_galeria','veía la película'), a('ap_coca','se compraba una soda',4.5,cy=.6), a('ap_ventanas','para el bus',8.5,cy=.2),
 g('g_exorcista','llegó El Exorcista'), g('g_exorcista','El boleto costaba',z=[1.16,1.26],**p72('5 colones','El Exorcista · noviembre de 1974')), g('g_cine_sala','se entraba cinco','pull')],'cine_caribe')
PI=dict(recorte=[.04,.1,1,.92])
sec('09_carne',12,[
 a('n_pollo_indio',None,4.2,rotulo='Comercial de Pollo Indio, años 80',**PI,**p72('99 centavos','Libra de pollo · San Salvador, 1972')), g('g_carne','La libra de posta de res',**p72('1.40 colones','Libra de posta · San Salvador, 1972')),
 a('v_costura','Suena barato',.5,rotulo='San Salvador, 1979'), a('v_fabrica','el salario mínimo',4), g('g_carne','se llevaba casi','push',z=[1.15,1.25]), g('g_almuerzo','Por eso la carne'), g('g_sopa','una libra se estiraba'), g('g_almuerzo','hasta que alcanzara',z=[1.14,1.24]),
 g('g_carne','la libra de posta','lento',z=[1.2,1.28],**p72('9.30 colones','Libra de posta · 1988')), a('n_pollo_indio','La de pollo',4.2,**PI,**p72('4.05 colones','Libra de pollo · 1988')), g('g_almuerzo','Y había un orden','der'), g('g_sopa','la pieza más grande',z=[1.15,1.25]), g('g_come_ultima','Y la mamá casi','lento')],'g_carne')
sec('08_cafe',13,[
 a('v_corta2',None,4,rotulo='Corta de café, El Salvador, 1979'), a('v_canasto_cafe','Lo cortaba',2), a('v_sacos','y lo mandaba',8.5), a('v_cara','Pero hubo unos',.5),
 g('g_cafe_bolsa','la libra de café',**p72('1.40 colones','Libra de café molido · 1972')), g('g_helada','cayó una helada'), g('g_helada','y quemó buena',z=[1.15,1.25]), a('v_cortadores','El precio subió',4.5), g('g_cafe_bolsa','la misma libra',z=[1.15,1.25],**p72('5 colones','Libra de café molido · 1977')),
 a('v_pesa2','Al país le entró',35), a('v_esquina','Pero en la tienda',2), a('v_canasto_cafe','también para el que',19.5), a('n_cafe_sv','Y aun así',5.6,rotulo='El Salvador, años 80'), g('g_cafe_pan','A media tarde')],'pl_corta')
sec('07_luz',14,[
 g('g_contador',None,**p72('2.10 colones','20 kWh de luz · de 1979 a 1983')), a('ciudad80','Cinco años sin',1,**B80), g('g_contador','eran tres con',z=[1.15,1.22],**p72('3.12 colones','20 kWh de luz · 1988')), a('v_soldado','Pero los que vivieron',1),
 a('bus80_calle','En la guerra botaban',5.6,**B80), g('g_apagon','y barrios enteros'), g('g_gaveta_candela','Entonces aparecían'), g('g_apagon','Se apagaba la tele',z=[1.15,1.25]), g('g_puerta_noche','la familia terminaba'), g('g_puerta_noche','hasta que alguien',z=[1.14,1.24])],'g_apagon')
sec('06_gasolina',15,[
 a('ap_trafico',None,4.2,rotulo='San Salvador, 1979'), g('g_gasolinera','gasolina extra',**p72('2.97 colones','Galón de extra · marzo de 1979')), a('v_trafico2','Ese año el petróleo',1,rotulo='San Salvador, 1979'), a('ap_ventanas','Y aunque uno no',3,cy=.2), a('v_descarga','en el camión',1.5), a('v_merc2','en el precio del',.3),
 a('n_protesta1','vino otro golpe',1.2,cy=1.0,rotulo='San Salvador, mayo de 1986'), g('g_bomba','el galón de súper',**p72('De 6.41 a 9.70','Galón de súper · enero de 1986')), a('n_protesta3','De un día para',.3,cy=1.0),
 g('g_candil','Con ella subió',**p72('De 3.94 a 5.70','Galón de kerosén · enero de 1986')), g('g_candil','donde cada noche','pull',c0=[.45,.5])],'pl_carros')
sec('05_trabajo',16,[
 a('v_puerta',None,0,rotulo='San Salvador, 1979'), a('v_pago','el otro lado',.6), a('v_fabrica','el salario mínimo',4,**p72('3.20 colones','Salario mínimo urbano por día · 1972')), a('v_costura','de casi diecisiete',8,**p72('16.92 colones','Salario mínimo urbano por día · 1988')),
 a('v_campo','En el trabajo del',2.2,**p72('2.25 colones','Día de trabajo en el campo · 1972')), a('v_corta2','En las cortas',4), a('v_canasto_cafe','Por eso cuando llegaba',19.5), a('v_pesa2','con los cipotes',35),
 g('g_frijoles','Midámoslo en frijoles'), a('v_fabrica','un día de salario',14,**p72('11 libras','Lo que alcanzaba en frijol · 1979')), g('g_frijoles','el frijol se disparó','lento',z=[1.18,1.28],**p72('5 libras y media','Lo que alcanzaba en frijol · 1988')), a('v_comida','Se ganaba más del',7.6)],'pl_corta',
 [dict(despues='alcanzaba para cinco y media',tras='se disparó',clip='v_pesa',desde=14.0,dur=5.0,rotulo='Pesa del café, diciembre de 1979')])
ST=dict(cy=.4)
sec('04_concierto',17,[
 a('n_santana_letrero',None,1.4,cy=1.0), a('n_santana_publico','a beneficio de',4,**ST), a('n_santana_guitarra','La entrada más barata',5,**ST,**p72('De 3 a 15 colones','Santana · 28 de septiembre de 1973')), a('n_santana_avion','Tres colones era',10,**ST), a('n_santana_perc','Y hubo quien',1,**ST),
 f('menudo4','en ese mismo gimnasio','lento',c0=[.5,.35],rotulo='Menudo en El Salvador'), f('menudo_aviso','Las entradas costaban','lento',c0=[.5,.28],**p72('5, 12 y 25 colones','Menudo · diciembre de 1982')), f('menudo3','Si vos estuviste',c0=[.5,.4]),
 g('g_patin','el plan podía ser'), g('g_patin','por una noche',z=[1.15,1.25],**p72('10 colones','Corre Patín · 1984')), g('g_puerta_noche','lo que se discutía','lento')],'menudo3',
 [dict(despues='con orquesta y concurso de break dance',tras='un Corre Patín',clip='r02_patin',desde=3.1,dur=4.85,video='v_g_patin',rotulo='Radio Femenina, 1984')])
sec('03_carro',18,[
 g('g_anuncio_lee',None), f('toyota2','este anuncio',z=[1.0,1.1],c0=[.5,.3]), f('toyota2','en oferta a',z=[1.25,1.38],c0=[.5,.2],rotulo='Anuncio de periódico, Navidad de 1972'), a('v_costura','Hagamos la cuenta',.5), a('v_fabrica','días de trabajo',4,**p72('Casi 7 años','de salario mínimo, de lunes a sábado')), a('v_comida','y sin gastar',7.6),
 g('g_carro_nuevo','Por eso en muchas'), g('g_carro_nuevo','alguien abría la',z=[1.15,1.25]), a('v_80carro','El resto de la'), a('ap_cobrador','Costaba unos centavos',7), a('bus80_usulutan','y uno iba',17.6,recorte=[.03,.2,.97,1],cy=.3)],'toyota2')
sec('02_se_fue',19,[
 a('v_aero',None,0,rotulo='Aeropuerto de Ilopango, 1979'), a('v_manos2','un dólar valía',0,**p72('1 dólar = 2.50','colones · 1979')), g('g_calle_la','en Estados Unidos','der'), g('g_restaurante','salario mínimo federal',**p72('2.90 dólares','la hora · Estados Unidos, 1979')), g('g_restaurante','En colones eran',z=[1.18,1.28],**p72('7.25 colones','la hora · Estados Unidos, 1979')),
 a('v_costura','Lo que en San',10), g('g_restaurante','allá se ganaba','pull'), a('v_cara','Nadie deja su tierra',.5), g('g_apto','Allá la vida'), a('v_soldado','y a muchísimos',1), a('v_usa','Pero esa diferencia',0,rotulo='El Salvador, 1979'), g('g_sobre','lo que pesaba un'), a('v_manos3','dólares de',0,**p72('100 dólares','Más de un mes de trabajo · 1979')), g('g_escuela','Con eso se pagaba'), g('g_pared','Y a veces'), g('g_remesa_lee','Si vos mandaste'), a('v_sonrisa','este número es',.2)],'pl_aero')
sec('01_colon',20,[
 f('cc_mellow',None,'lento',rotulo='San Salvador, 1972'), a('v_bill79b','con un solo colón',2,**p72('1 colón','San Salvador, 1972')), g('g_huevos10','Diez huevos',**p72('10 huevos','Un colón en 1972')), g('g_soda_tienda','sodas y te',**p72('6 sodas','Un colón en 1972')), g('g_frijoles','libras de frijoles',**p72('Casi 3 libras','de frijoles · un colón en 1972')), a('n_pollo_indio','una libra de pollo',4.2,**PI,**p72('1 libra de pollo','Un colón en 1972')), g('g_cine_sala','O una entrada'),
 a('billete79','con el mismo colón',3,**p72('1 colón','San Salvador, 1988')), g('g_dos_huevos','huevos O una',**p72('2 huevos','Un colón en 1988')), g('g_frijoles','un tercio de','lento',z=[1.18,1.28],**p72('Un tercio de libra','de frijoles · un colón en 1988')), a('n_protesta2','En el medio pasaron',1.2,cy=1.0,rotulo='San Salvador, mayo de 1986'), a('v_soldado','la guerra y',2), a('v_manos3','el dólar oficial',2.5), a('v_bill79b','El billete seguía',9),
 a('v_billetes200','entró el dólar',.8), g('g_gaveta','y el colón se'), g('g_manda','Pero antes de ser'), g('g_mano','Andá a la tienda'), g('g_billete_mano','Uno iba repitiendo'), g('g_billete_mano','apretado en la',z=[1.2,1.3],c0=[.5,.6])],'pl_bill')
sec('99_cierre',21,[
 a('v_calle2',None,1,rotulo='San Salvador, 1979'), a('v_costura','el día entero',3), g('g_espera_puerta','lo que uno extraña'), g('g_espera_puerta','y lo esperaba',z=[1.14,1.24]), g('g_h_abuelo','Si nos estás viendo'), g('g_h_cocina','desde Houston'), f('cc_sonso77','o desde San Miguel','lento',rotulo='Sonsonate, 1977'), a('v_grupo','qué comprabas vos',1.2), a('v_ninos03','Tu precio puede',.2), a('v_bill79b','Y si todavía tenés',2), g('g_mesa79','enseñáselo a tus')],None,
 [dict(despues='cuántos huevos cabían ahí',clip='v_cipotes2',desde=.6,dur=5.5,rotulo='San Salvador, 1979')])
v=json.load(open('/tmp/v6viejo.json')); v['secciones']=secs
for s in secs:
    n=s.get('numero')
    if n: assert int(s['id'][:2])==n,(s['id'],n)
v['imagenes_extra']=[dict(img=n,tipo=P[n][0],prompt=P[n][1]) for n in ('g_tapitas','g_patin')]
v['prueba']=['00_intro','15_peseta']
json.dump(v,open(V+'video.json','w'),ensure_ascii=False,indent=1)
# --- chequeos
import sys,os; sys.path.insert(0,R)
from motor.armado import anclar,fin_frase
AR='/home/claude/m06/06-colon-70-80/archivo/'; usados=set(); real=tot=0; rep={}
import cv2
dur=lambda c:(lambda q:q.get(7)/(q.get(5) or 30))(cv2.VideoCapture(AR+c+'.mp4'))
for s in secs:
    ws=s['texto'].split(); tt=0; pal=[]
    for w in ws: d=.18+.052*len(w)+(.4 if w[-1] in '.?!:' else .15 if w[-1]==',' else 0); pal.append(dict(w=w,a=tt,b=tt+d)); tt+=d
    ts=[];ix=0
    for tm in s['tomas']:
        if tm['frase']:
            try: x,ix=anclar(pal,tm['frase'],ix); ts.append(x)
            except Exception as e: print('ANCLA',s['id'],e); ts.append(ts[-1])
        else: ts.append(0)
    if s.get('numero'): ts[0]=2.7
    for so in s.get('sonidos',[]): 
        j=0
        if so.get('tras'): _,j=anclar(pal,so['tras'],0)
        fin_frase(pal,so['despues'],j)
    for i,tm in enumerate(s['tomas']):
        L=(ts[i+1] if i+1<len(ts) else tt+.9)-ts[i]; tot+=L
        if tm['tipo'] in 'AF': real+=L
        n=tm.get('clip') or tm['img']; rep[n]=rep.get(n,0)+1
        if tm['tipo']=='A':
            if not os.path.exists(AR+n+'.mp4'): print('FALTA',n); continue
            if dur(n)-tm['desde']<L*.8: print('CORTO',s['id'],n,round(dur(n)-tm['desde'],1),'para',round(L,1),'|',tm['frase'])
        if tm['tipo']=='F' and not os.path.exists(AR+n+'.jpg'): print('FALTA',n)
        if L<1.3 or L>9.5: print('LARGO' if L>9 else 'BREVE',s['id'],n,round(L,1),tm['frase'])
    pl=s.get('placa_img'); 
print('total',round(tot/60,1),'real %',round(100*real/tot)); print({k:c for k,c in rep.items() if c>3}); gs={t['img'] for s in secs for t in s['tomas'] if t.get('prompt')}; print(len(gs),'imagenes')
print('max precio',max((len(t['precio'][1]),t['precio'][1]) for s in secs for t in s['tomas'] if t.get('precio')))
