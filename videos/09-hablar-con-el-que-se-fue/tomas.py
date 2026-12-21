# Arma las tomas y sonidos de video.json (video 09). Correr: python3 tomas.py
import json, re, unicodedata

S = " SIN letras, SIN logos, SIN números, SIN carteles."
LA = "ESTA FOTO NO ES EN EL SALVADOR: es en Los Ángeles, California, "
R70 = [0, 0.07, 1, 0.9]          # Huntley: saca la franja de marca de agua y el código de tiempo
RTACA = [0.14, 0.14, 0.86, 0.86]  # TACA: saca botones de suscripción y logo del canal
RCASA = [0.12, 0, 1, 1]           # n_casa_sv: íconos a la izquierda

def E(img, frase, prompt, mov="lento", **k): return dict(tipo="E", img=img, frase=frase, mov=mov, prompt=prompt + S, **k)
def H(img, frase, prompt, mov="lento", **k): return dict(tipo="H", img=img, frase=frase, mov=mov, prompt=prompt + S, **k)
def A(clip, frase, desde=0, **k): return dict(tipo="A", clip=clip, frase=frase, desde=desde, **k)
def F(img, frase, mov="push", **k): return dict(tipo="F", img=img, frase=frase, mov=mov, **k)

T, SON, PLACA = {}, {}, {}

T["00_intro"] = [
    E("g_te_hablan", None, "Año 1985. Una muchacha salvadoreña en la puerta de una casa de colonia, con un teléfono negro de disco en la mano y el cable estirado, gritando hacia el patio para llamar a alguien; corredor con macetas.", "push"),
    A("n_casa_sv", "Con esa frase", 0, recorte=RCASA, rotulo="El Salvador, años 80"),
    E("g_mama_delantal", "y la mamá llegaba", "Año 1985. Una señora salvadoreña de unos 45 años, con delantal, cruza apurada el corredor de su casa secándose las manos en el delantal; al fondo la cocina con plancha de leña.", "der"),
    A("ciudad80", "todo El Salvador tenía", 1, rotulo="San Salvador, años 80"),
    E("g_telefono_unico", "Una por cada", "Año 1985. Una sala sencilla de casa salvadoreña: un único teléfono negro de disco sobre una mesita con carpeta tejida, junto a la ventana; nadie en la sala.", "push"),
    A("v_esperan", "Y aun así", 0, rotulo="San Salvador, 1979"),
    E("g_carta_mesa", "con cartas", "Año 1985. Sobre una mesa de madera con mantel plástico, un sobre de correo aéreo con el borde de rayitas rojas y azules, abierto, y una carta escrita a mano doblada al lado.", "push"),
    F("antel78c", "con colas en ANTEL", rotulo="Cabinas de ANTEL, 1978", marco=True),
    A("v_usa", "con viajeros", 0, rotulo="El Salvador, 1979"),
    A("v_aero2", "Si vos fuiste", 0, rotulo="Aeropuerto de Ilopango, 1979"),
    A("v_sonrisa", "esta historia también", 0),
]
T["12_noticia"] = [
    A("h70_calle", None, 0, recorte=R70, rotulo="El Salvador, años 70"),
    A("v_gente", "según el censo", 0, rotulo="San Salvador, 1979"),
    A("h70_procesion", "Era poca gente", 2, recorte=R70, rotulo="El Salvador, años 70"),
    A("h70_musicos", "la procesión, los músicos", 0, recorte=R70),
    E("g_despedida", "Cuando alguien se iba", "Año 1975. En la calle de tierra de un pueblo salvadoreño, una familia despide a un joven con una maleta pequeña que está por subirse a un bus; la mamá le arregla el cuello de la camisa, vecinos mirando desde las puertas.", "izq"),
    A("la80_calle", "ya eran más de", 0, rotulo="Los Ángeles, mediados de los 80"),
    A("la80_caminan", "la cifra se multiplicó", 0, rotulo="Los Ángeles, mediados de los 80"),
    E("g_silla_vacia", "Detrás de cada uno", "Año 1982. Familia salvadoreña cenando en la mesa de la cocina con mantel plástico; una silla de madera vacía en la cabecera, con un plato sin servir; luz de foco amarillo.", "push"),
    A("v_80mama", "Y una pregunta", 0),
]
T["11_intipuca"] = [
    E("g_intipuca_pueblo", None, "Año 1968. Calle principal de un pueblo del oriente de El Salvador, tierra seca y calor: casas de adobe repellado y pintado con techos de teja, una iglesia blanca sencilla al fondo, un señor con sombrero y un burro.", "izq"),
    E("g_hombre_maleta", "un vecino", "Año 1968. Un joven salvadoreño delgado, con camisa blanca planchada y una maleta de cartón, parado al amanecer en la orilla de la calle de su pueblo esperando el bus.", "push"),
    E("g_lavaplatos", "Allá consiguió trabajo", "ESTA FOTO NO ES EN EL SALVADOR: es en Washington, Estados Unidos, año 1969: en la cocina de un restaurante, un joven centroamericano con delantal lava una pila de platos en un lavadero de acero; vapor, azulejos blancos.", "der"),
    E("g_noticias_pueblo", "Las noticias de cómo", "Año 1970. Frente a una tienda de pueblo en el oriente de El Salvador, tres vecinos conversan animados; uno muestra una carta; mostrador de madera y estantes con botellas.", "push"),
    E("g_traje", "prestaba trajes", "Año 1970. Dentro de una casa humilde pero digna de pueblo salvadoreño, un joven se prueba un saco de traje que le queda un poco grande frente a un espejo; un señor mayor se lo acomoda en los hombros.", "push"),
    A("v_aero", "para subirse a un avión", 0, rotulo="Aeropuerto de Ilopango, 1979"),
    A("intipuca_cartel", "Un documental de la comunidad", 0, rotulo="Documental «Intipucá, 40 años de emigración»"),
    E("g_giro_pueblo", "vecinos de Intipucá", "Año 1987. En el corredor de una casa del oriente salvadoreño, una señora abre un sobre de correo aéreo y saca un papel de giro; su hija mira por encima del hombro.", "push"),
    E("g_casa_nueva", "levantaron casas", "Año 1989. En un pueblo del oriente de El Salvador, una casa nueva de dos pisos, de bloque y con balcón, recién pintada, entre casas viejas de teja de un piso; calle de tierra.", "izq"),
    H("g_hoy_washington", "Hoy se calcula", "Un salvadoreño de unos 70 años, hoy, en la sala de su casa en los suburbios de Washington, mira una foto vieja en blanco y negro de su pueblo; estantes con libros y fotos familiares.", "push"),
    A("h70_calle", "Y todo empezó", 3, recorte=R70),
]
T["10_carta"] = [
    E("g_sobre_aereo", None, "Año 1983. Primer plano de un sobre de correo aéreo con el borde de rayitas rojas y azules y sellos postales con dibujos, sobre una mesa de madera; letra manuscrita en el frente, borrosa e ilegible.", "push"),
    E("g_cartero", "El sobre de correo", "Año 1983. Un cartero salvadoreño en uniforme, con su bolso de cuero al hombro, entrega una carta en la puerta de una casa de colonia a una señora; calle soleada.", "der"),
    E("g_senora_carta", "Las cartas eran el único", "Año 1983. Una señora salvadoreña de unos 50 años, sentada en una silla de madera en el corredor de su casa, lee una carta con los anteojos puestos; macetas y hamaca al fondo.", "push"),
    A("v_esquina", "Y si llegaban", 0, rotulo="San Salvador, 1979"),
    E("g_hija_lee", "Para el que no sabía", "Año 1983. Una muchacha joven lee en voz alta una carta a su papá, un señor mayor de sombrero sentado en una hamaca del corredor, que escucha con la mirada baja.", "izq"),
    E("g_escribe_noche", "Las cartas traían de todo", LA + "año 1984: de noche, en la mesa de la cocina de un apartamento pequeño y compartido, un joven salvadoreño escribe una carta a mano bajo una lámpara; ropa colgada al fondo, ventana con luces de la ciudad.", "push"),
    E("g_mama_responde", "Y de este lado", "Año 1984. En la mesa de la cocina con mantel plástico, una madre salvadoreña escribe una carta con lapicero mientras dos niños se asoman a ver; tacita de café al lado.", "der"),
    A("la80_calle", "un poeta de Los Ángeles", 6, rotulo="Los Ángeles, mediados de los 80"),
    E("g_cartas_montón", "Ahí se ve cómo eran", "Año 1988. Un montón de cartas viejas abiertas, sobres de correo aéreo y fotos pequeñas a color de familia, desparramadas sobre una cama con colcha tejida; letra ilegible.", "push"),
    A("v_pago", "llegaban los encargos", 2, rotulo="El Salvador, años 70"),
    E("g_flores_tumba", "En una carta de", "Año 1988. En un cementerio de pueblo salvadoreño, dos niños dejan un ramo de flores de colores en una tumba pequeña pintada de blanco; cruces de hierro, mañana soleada.", "lento"),
    H("g_caja_cartas", "Hay gente que todavía", "Hoy: las manos de una señora salvadoreña mayor abren una caja de zapatos llena de cartas viejas de correo aéreo, atadas con un hule, sobre una mesa de cocina en Estados Unidos.", "push"),
]
T["09_telefono"] = [
    E("g_telefono_negro", None, "Año 1972. Primer plano de un teléfono negro de disco, de baquelita, sobre una mesita con carpeta tejida, en una sala salvadoreña; luz de ventana. Imagen a sangre completa, sin marco ni borde blanco.", "push"),
    A("v_ss70b", "Según un informe", 0, rotulo="San Salvador, años 70"),
    A("ciudad80", "las líneas eran unas", 4, rotulo="San Salvador, años 80"),
    E("g_ventanilla_antel", "cuando se discutía vender", "Año 1990. Una fila de gente salvadoreña frente a una ventanilla de atención de una oficina pública, una señora llena un formulario apoyada en el mostrador; empleado detrás del vidrio.", "izq"),
    A("antel89", "ANTEL, la Administración", 21.5, rotulo="ANTEL, 1989"),
    A("antel89", "ANTEL pasaba en la tele", 4.5, rotulo="Comercial de ANTEL, 1989"),
    E("g_vecina_telefono", "Para la mayoría", "Año 1985. En una colonia salvadoreña, una vecina asoma por la puerta de su casa con el teléfono en la mano y llama a alguien a la calle; dos niños corren hacia ella.", "push"),
    E("g_corre_cuadra", "Muchos recuerdan que en la cuadra", "Año 1985. Una señora salvadoreña con delantal camina rápido por la acera de su colonia, casi corriendo, hacia la casa de la vecina; casas pintadas de colores, mañana.", "der"),
    A("la80_albergue", "Un salvadoreño que se fue", 0, rotulo="Los Ángeles, mediados de los 80"),
    E("g_padrino", "mandaba a alguien", "Año 1989. En la sala de una casa salvadoreña, un señor con el teléfono negro en la mano le hace señas a un muchacho para que vaya a buscar a alguien; el muchacho sale por la puerta.", "push"),
    E("g_mama_contesta", "cuando ella ya estaba", "Año 1989. Una señora salvadoreña de unos 55 años sostiene el auricular de un teléfono con las dos manos y sonríe emocionada, con los ojos húmedos, en la sala de la casa de un vecino.", "push"),
]
SON["09_telefono"] = [dict(despues="la voz de ANTEL la interrumpía", clip="antel89", desde=10.8, dur=5.3, rotulo="Comercial de ANTEL, 1989", que="Señora, por favor, cuelgue ya. Si quiere platicar, hágalo por la noche.")]
T["08_florida"] = [
    E("g_antena", None, "Año 1971. Una torre alta de antenas de radio de metal sobre una loma verde cerca de San Salvador, cielo de la tarde con nubes; casetas de concreto al pie.", "sube"),
    E("g_radio_onda", "las llamadas al exterior salían", "Año 1971. Sala de equipos de radio de una compañía de teléfonos: un técnico salvadoreño con auriculares ajusta perillas de grandes aparatos metálicos con luces y agujas.", "push"),
    A("v_ss70", "Y de ahí seguían", 0, rotulo="San Salvador, años 70"),
    E("g_central_manual", "Las llamadas internacionales se atendían", "Año 1971. Sala de una central telefónica manual en San Salvador: una fila de telefonistas con auriculares y micrófono sentadas frente a un tablero de clavijas y cables, conectando llamadas.", "izq"),
    E("g_torre_micro", "Ese mismo año", "Año 1971. Una torre de antenas de microondas, con platos redondos, en la cima de un volcán salvadoreño con vegetación; vista desde abajo, cielo despejado.", "sube"),
    E("g_grita_tel", "Muchos recuerdan el ruido", "Año 1980. Dentro de una cabina telefónica, un hombre salvadoreño de unos 40 años habla fuerte al auricular, con una mano tapándose la otra oreja, concentrado.", "push"),
    A("v_cara", "Pero era la voz", 5),
]
T["07_telegrama"] = [
    E("g_telegrama", None, "Año 1978. Primer plano de unas manos que sostienen un telegrama de papel con tiras de texto pegadas, ilegible, en la puerta de una casa salvadoreña.", "push"),
    E("g_ventanilla_telegrafo", "El telegrama se cobraba", "Año 1978. En una oficina de telégrafos con mostrador de madera, un empleado con camisa manga larga cuenta palabras con el lápiz sobre un formulario mientras una señora espera del otro lado.", "der"),
    E("g_senora_sale", "La señora del estudio", "Año 1978. Una señora salvadoreña con vestido de salir y cartera sale temprano de su casa de colonia, cerrando la puerta de metal pintada; luz de la mañana.", "izq"),
    A("v_esperan", "Esa cita se cumplía", 1, rotulo="San Salvador, 1979"),
    E("g_familia_vestida", "Se iba temprano", "Año 1978. Una familia salvadoreña con ropa de domingo, la mamá y tres hijos, camina por una acera del centro de San Salvador tomados de la mano.", "der"),
    A("v_risas", "Porque lo era", 0),
]
T["06_cola"] = [
    E("g_telegrafo_edificio", None, "ESTA FOTO NO ES DENTRO DE UNA CASA: año 1980, el gran edificio neoclásico de paredes claras del Telégrafo, en una esquina del centro de San Salvador, con columnas y ventanas altas; gente en la acera, buses de la época.", "sube"),
    E("g_cabinas", "Ahí ANTEL tenía cabinas", "ESTA FOTO NO ES DENTRO DE UNA CASA: año 1980, un salón público con una fila de cabinas telefónicas de aluminio y vidrio, gente salvadoreña haciendo cola frente a ellas.", "izq"),
    F("antel78c", "Hay una postal", rotulo="Cabinas de ANTEL, 1978", marco=True),
    E("g_espera_banca", "Se esperaba el turno", "ESTA FOTO NO ES DENTRO DE UNA CASA: año 1980, una banca larga de madera en una sala de espera pública, señoras y señores salvadoreños sentados esperando, uno mira el reloj de pared.", "der"),
    E("g_antel_pueblo", "No solo en la capital", "Año 1980. En la calle principal de un pueblo del oriente salvadoreño, una pequeña oficina pública de teléfonos con puerta de metal abierta y tres personas esperando afuera.", "push"),
    E("g_senor_pueblo", "lo resumió en pocas palabras", "Año 1980. Un señor salvadoreño de unos 60 años con sombrero de palma, sentado en el corredor de su casa de pueblo, mira a lo lejos.", "push"),
    E("g_cabina_habla", "Por eso se hablaba", "Año 1980. Dentro de una cabina telefónica de vidrio, una señora salvadoreña habla al auricular con la mano apoyada en el vidrio, emocionada.", "push"),
]
SON["06_cola"] = [dict(despues="se quedaba algo sin decir", clip="antel89", desde=16.2, dur=7.1, rotulo="Comercial de ANTEL, 1989", que="El teléfono no es para hablar de más. Es para cortar distancias. ANTEL, símbolo de servicio permanente.")]
T["05_linea"] = [
    A("ops86_a", None, 0, rotulo="San Salvador, octubre de 1986"),
    E("g_torre_volcan", "fue destruido el complejo", "Año 1983. Torres de antenas de microondas en la cima de un volcán salvadoreño al atardecer, vistas de lejos desde un camino; cielo naranja.", "lento"),
    F("p05_t86_ruben_dario", "vino el terremoto", rotulo="Edificio Rubén Darío, octubre de 1986"),
    A("ops86_a", "Según ANTEL", 18, rotulo="San Salvador, octubre de 1986"),
    E("g_tv_noticias", "Para los que estaban en el norte", LA + "año 1986: de noche, una familia salvadoreña sentada en el sofá de un apartamento sencillo mira las noticias en un televisor de los 80 con cara de angustia; la pantalla se ve borrosa.", "push"),
    A("cbs86", "Ese mismo día", 0, rotulo="CBS News, 10 de octubre de 1986"),
    E("g_marca_tel", "Y con las líneas caídas", LA + "año 1986: en la cocina de una casa, una mujer salvadoreña marca un teléfono de pared con el auricular en el hombro, preocupada; una libreta con números al lado.", "push"),
    E("g_madre_hija_tel", "En Santa Ana, California", LA + "año 1986: una madre salvadoreña y su hija joven sentadas junto a un teléfono en la sala, la hija marca otra vez, la madre se tapa la boca.", "der"),
    E("g_consulado", "Al consulado", LA + "año 1986: una oficina llena de gente salvadoreña preocupada; detrás de una mesa, voluntarios escriben nombres a máquina; paredes con paneles de madera.", "izq"),
    E("g_periodico", "Un periódico en español", "Año 1986: un periódico en español abierto sobre una mesa, con columnas de nombres en letra pequeña e ilegible y una foto borrosa de un edificio caído.", "push"),
    E("g_radioaficionado", "Y por la radio de aficionados", LA + "año 1986: de noche, un hombre salvadoreño de unos 40 años habla por el micrófono de un equipo de radioaficionado lleno de perillas, con cara de angustia; paredes lisas sin afiches ni banderines.", "push"),
    F("p05_t86_rescate_ruben_dario", "Así lo contó", rotulo="Rescate en el Rubén Darío, octubre de 1986"),
    A("ops86_e", "Y de este lado", 2, rotulo="San Salvador, octubre de 1986"),
    A("ops86_f", "no poder decirles", 0),
]
SON["05_linea"] = [dict(despues="San Salvador en el suelo", clip="cbs86", desde=3.6, dur=5.1, video="ops86_c", video_desde=0, rotulo="CBS News, 10 de octubre de 1986", que="An earthquake which toppled buildings in the Salvadoran capital San Salvador has killed many people.")]
T["04_viajero"] = [
    E("g_viajero_cajas", None, "Año 1985. En la puerta de una casa de pueblo salvadoreño, un hombre recién llegado con maletas y cajas de cartón amarradas con mecate; vecinos y niños se acercan a saludarlo.", "izq"),
    E("g_entrega", "La señora del estudio", "Año 1985. En el corredor de una casa, un viajero entrega a una señora un sobre y una caja pequeña de cartón; ella le da las gracias con la mano en el pecho.", "push"),
    E("g_paquete_abierto", "Por esas mismas manos", "Año 1985. Una caja de cartón abierta sobre una cama: casetes de música, un vestido de fiesta doblado, fotos a color de familia y un juguete; sin marcas visibles.", "push"),
    E("g_crema_totopostes", "Y de aquí para allá", "Año 1985. Sobre una mesa de madera, crema envuelta en hoja de huerta, totopostes y quesadilla, listos para meterse en una caja de cartón que está al lado.", "push"),
    A("v_usa", "Con los años aparecieron", 0, rotulo="El Salvador, 1979"),
    A("gigante80", "según un estudio sobre remesas", 5.5, rotulo="Comercial de Gigante Express, años 80"),
    A("gigante80", "ya se anunciaba", 13),
    A("dpto2_titulo", "tenía hasta su propio concurso", 1, rotulo="Domingo Para Todos, Canal 2, 1988"),
    A("dpto2_sobre", "Detrás de los concursantes", 0, rotulo="Domingo Para Todos, 25 de septiembre de 1988"),
    A("dpto2_sobre", "Y entre los premios", 9),
    A("dpto2_concurso", "Así de grande", 4),
    A("la80_calle", "solo en Los Ángeles", 2, rotulo="Los Ángeles, mediados de los 80"),
    E("g_agencia_mostrador", "Un domingo de", LA + "año 1989: en el mostrador de una agencia de envíos, salvadoreños con ropa de domingo escriben cartas apurados apoyados en el mostrador; un empleado recibe sobres; letreros ilegibles.", "izq"),
    E("g_agencia_gente", "Y esas oficinas", LA + "año 1989: dentro de una agencia de envíos, un grupo de salvadoreños conversa animado en la sala de espera mientras hace fila; cajas de cartón apiladas.", "der"),
    E("g_radio_locutor", "Para llegar a las zonas", "Año 1989. En una cabina de radio de pueblo en El Salvador, un locutor con audífonos lee una lista de nombres frente a un micrófono antiguo; consola con perillas.", "push"),
    E("g_correo_pueblo", "para que la familia fuera", "Año 1989. En la ventanilla de una oficina de correos de pueblo salvadoreño, una señora recibe un sobre de manos del empleado; casilleros de madera al fondo.", "push"),
]
SON["04_viajero"] = [
    dict(despues="se anunciaba en la televisión salvadoreña", clip="gigante80", desde=0.0, dur=7.0, rotulo="Comercial de Gigante Express, años 80", que="Que me hacen falta unos papeles que dejé en Los Ángeles. Que se los manden por Gigante Express."),
    dict(despues="por el Canal", clip="dpto2_titulo", desde=11.5, dur=5.5, rotulo="Domingo Para Todos, Canal 2, 1988", que="cortina: Gigante Express presenta Buscadestinos"),
]
T["03_vuelo"] = [
    A("taca_pista", None, 0, recorte=RTACA, rotulo="Avión de TACA"),
    E("g_lax_cajas", "le dijo un salvadoreño", LA + "año 1989: en la terminal del aeropuerto, pasajeros centroamericanos hacen fila con carritos cargados de cajas de cartón amarradas y maletas grandes.", "izq"),
    A("taca_cabina", "Ese periodista se fijó", 3, recorte=RTACA),
    E("g_cajas_mostrador", "Los pasajeros llevaban", LA + "año 1989: en el mostrador de una aerolínea, cajas de cartón con un televisor, una licuadora y un equipo de sonido, amarradas con cinta y mecate, junto a la báscula.", "push"),
    E("g_seis_cajas", "Un hombre viajaba solo", LA + "año 1989: un hombre salvadoreño de unos 35 años empuja un carrito con seis cajas grandes y dos maletas en la terminal del aeropuerto.", "der"),
    E("g_horno_micro", "A una pasajera", LA + "año 1989: junto a la báscula del mostrador de una aerolínea, una pasajera salvadoreña y un amigo sacan un horno de microondas nuevo de una caja abierta llena de ropa doblada.", "push"),
    A("v_aero2", "Cada caja era", 3, rotulo="Aeropuerto de Ilopango, 1979"),
    E("g_familia_abre", "Y para la familia", "Año 1989. En la sala de una casa salvadoreña, una familia abre una caja de cartón recién llegada: los niños sacan ropa nueva y la abuela sostiene un radio nuevo, todos sonriendo.", "push"),
]
T["02_giro"] = [
    E("g_cartero_sobre", None, "Año 1986. Un cartero salvadoreño entrega un sobre de correo aéreo en la puerta de metal de una casa de colonia; la señora lo recibe con ansiedad.", "push"),
    E("g_money_order", "Y no llegaba por", "Año 1986. Primer plano de unas manos que sacan de un sobre de correo aéreo un papel de giro postal verde claro, con letra pequeña ilegible.", "push"),
    E("g_encuesta", "el equipo de Segundo Montes", "Año 1987. Un joven encuestador salvadoreño con portapapeles conversa con una señora en la puerta de su casa de colonia, anotando sus respuestas.", "der"),
    A("v_pago", "Más de la mitad", 8, rotulo="El Salvador, años 70"),
    E("g_correo_sacos", "El correo tenía sus riesgos", "Año 1983. En una oficina de correos salvadoreña, sacos de lona con cartas apilados en el piso y un empleado revisando sobres en una mesa larga.", "izq"),
    E("g_cambio", "Muchos cheques se cambiaban", "Año 1986. En una acera del centro de San Salvador, una señora cambia un cheque con un hombre que cuenta billetes de colones.", "push"),
    E("g_mama_cuenta", "una familia recibía", "Año 1987. En la mesa de la cocina, una señora salvadoreña cuenta billetes de colones y los separa en montoncitos; una libreta y un lápiz al lado.", "push"),
    E("g_uniformes", "ese dinero se iba", "Año 1988. Tres niños salvadoreños con uniformes escolares nuevos, camisa blanca y pantalón azul, posan contentos en el patio de su casa con sus mochilas.", "lento"),
    A("ciudad80", "Según las cifras oficiales", 6, rotulo="San Salvador, años 80"),
    E("g_madre_espera", "Pero no a todos", "Año 1987. Una madre salvadoreña mira la calle desde la puerta de su casa, apoyada en el marco, esperando; luz de la tarde.", "push"),
]
T["01_meois"] = [
    E("g_familia_tel", None, "Año 1985. Una familia salvadoreña completa apretada alrededor de un teléfono negro en la sala de una casa, todos atentos a la que habla.", "push"),
    E("g_cabina_noche", "La voz que se cortaba", "Año 1985. De noche, dentro de una cabina telefónica iluminada, un joven salvadoreño tapa el auricular para oír mejor; reflejos en el vidrio.", "push"),
    E("g_fila_casa", "En muchas casas se hacía fila", "Año 1985. En la sala, tres niños y una señora hacen fila junto a la abuela que habla por teléfono, esperando su turno para hablar.", "der"),
    E("g_abuela_tel", "la abuela le echaba", "Año 1985. Una abuela salvadoreña habla por teléfono y con la mano libre hace la señal de la cruz en el aire, como bendiciendo; rosario en la mano.", "push"),
    E("g_nino_tel", "Y el cipote que", "Año 1985. Un niño salvadoreño de unos 6 años sostiene con las dos manos un auricular negro grande junto a la oreja, callado y serio.", "push"),
    E("g_navidad_tel", "Las llamadas más esperadas", "Año 1985, noche del 24 de diciembre. Sala de una casa salvadoreña con luces navideñas de colores y un nacimiento; la familia rodea el teléfono negro esperando que suene.", "lento"),
    A("v_80mama", "Y cuando por fin", 0),
]
T["99_cierre"] = [
    A("la80_caminan", None, 2, rotulo="Los Ángeles, mediados de los 80"),
    A("v_aero", "Que cada vez que alguien", 2, rotulo="Aeropuerto de Ilopango, 1979"),
    E("g_llegue", "por fin llegué", "Año 1984. Una señora salvadoreña lee una carta en el corredor y se lleva la mano al pecho, aliviada, sonriendo con lágrimas.", "push"),
    A("ciudad80", "se levantó un monumento", 8, rotulo="San Salvador, años 80"),
    H("g_videollamada", "Hoy una llamada", "Hoy: una abuela salvadoreña en la sala de su casa en El Salvador hace una videollamada en un celular con su nieto que vive en Estados Unidos; los dos sonríen.", "push"),
    F("antel78c", "Pero los que vivieron", rotulo="Cabinas de ANTEL, 1978", marco=True),
    A("v_sonrisa", "Si vos fuiste", 1),
    A("v_nina", "ese recuerdo no está", 0),
]
PLACA = {"12_noticia":"g_despedida","11_intipuca":"g_intipuca_pueblo","10_carta":"g_sobre_aereo","09_telefono":"g_telefono_negro","08_florida":"g_central_manual","07_telegrama":"g_telegrama","06_cola":"g_cabinas","05_linea":"p05_t86_ruben_dario","04_viajero":"g_viajero_cajas","03_vuelo":"g_lax_cajas","02_giro":"g_money_order","01_meois":"g_familia_tel"}

def norm(s): return re.sub(r"[^a-z0-9ñ ]", " ", unicodedata.normalize("NFD", s.lower()).encode("ascii","ignore").decode()).split()

v = json.load(open("video.json"))
mal = []
for s in v["secciones"]:
    s["tomas"] = T[s["id"]]; s["sonidos"] = SON.get(s["id"], [])
    if s["id"] in PLACA: s["placa_img"] = PLACA[s["id"]]
    txt = " ".join(norm(s.get("texto_voz", s["texto"])))
    for t in s["tomas"] + s["sonidos"]:
        f = t.get("frase") or t.get("despues")
        if f and " ".join(norm(f)) not in txt: mal.append((s["id"], f))
        if f and re.search(r"\d", f): mal.append((s["id"], "NUMERO " + f))
json.dump(v, open("video.json", "w"), ensure_ascii=False, indent=1)
import collections
c = collections.Counter(t["tipo"] for s in v["secciones"] for t in s["tomas"])
print("anclas mal:", mal); print(c, sum(len(s["sonidos"]) for s in v["secciones"]))
