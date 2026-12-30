# Escenas generadas (solo lo que no existe en archivo). (nombre, tipo, prefijo, prompt)
N=' SIN letras, SIN logos, SIN números, SIN carteles, SIN marcas.'
A='A'; X='X'
I=[
# intro
('i_parada','H',None,'Parada de bus en una calle de Los Ángeles, de tarde. Dos hombres salvadoreños de unos 65 años, con gorra y ropa sencilla de trabajo, se acaban de conocer y conversan sonriendo, sentados en la banca. Palmeras y tiendas pequeñas al fondo.'),
('i_parada2','H',None,'Primer plano de un hombre salvadoreño de unos 65 años, con bigote y gorra, que se ríe con ganas mientras conversa con otro hombre en una parada de bus de Los Ángeles, luz de tarde.'),
('i_nieto','H',None,'Sala de un apartamento en Estados Unidos, de noche, lámpara cálida. Un niño de 8 años le pregunta algo a su abuelo salvadoreño; el abuelo, sentado en el sofá, se queda pensativo, mirando hacia la ventana.'),
('i_maria','E',A,'Año 1876. Retrato de una niña salvadoreña de dos años, con vestido blanco sencillo, sentada en una silla de madera en el corredor de una casona con pilares.'),
('i_decreto','E',A,'Año 1854. Primer plano de la mano de un funcionario que firma con pluma de ave un pliego de papel, sobre un escritorio de madera con tintero y lacre rojo. El papel solo tiene líneas borrosas, ilegibles.'),
# 20
('i_techos','E',A,'Año 1856, al amanecer. Seis soldados centroamericanos con pantalón y camisa blancos y sombrero de palma, vistos de lejos, agachados sobre un techo de tejas de barro de una casona colonial; dos de ellos levantan tejas con las manos. Humo de pólvora al fondo. Sin heridos, sin sangre.'),
('i_tejas','E',A,'Primer plano de unas manos morenas que levantan una teja de barro curva de un techo antiguo; por el hueco se ve oscuridad.'),
('i_hueco','E',A,'Interior oscuro de una casona colonial visto desde abajo: en el techo de vigas y tejas hay tres huecos por donde entran rayos de luz con polvo. Sin personas.'),
('i_baile','E',X,'ESTA FOTO ES EN UN SALÓN DE FIESTA DE PUEBLO: año 1965, parejas salvadoreñas de todas las edades bailan sueltas y se ríen, con ropa de domingo; guirnaldas de papel, una marimba y trompetas al fondo.'),
('i_coyote','E',X,'FOTOGRAFÍA DE NATURALEZA, SIN PERSONAS NI CASAS: primer plano de un coyote de pelaje gris y café, grande en el centro del cuadro, que mira de lado, parado sobre una roca entre zacate seco, luz de atardecer.'),
('i_caracoles','E',X,'FOTOGRAFÍA MACRO DE NATURALEZA, SIN PERSONAS: varios caracoles de tierra cafés sobre una piedra húmeda con musgo, en la ladera de un cerro verde.'),
# 19
('i_sin_maiz','E','E','Año 1939. En la cocina, una mujer salvadoreña de unos 40 años, con delantal, mira preocupada un canasto de mimbre casi vacío, con apenas unos granos de maíz en el fondo.'),
('i_arroz','E','E','Año 1939. Primer plano de unas manos de mujer que amasan masa blanca de arroz en una batea de madera; al lado, un guacal con arroz.'),
('i_olotes','C',None,'Montón de olotes de maíz ya desgranados, de colores crema, rojizo y morado, sobre una manta en el corredor de una casa de campo, luz de mañana. Sin platos ni comida servida.'),
# 18
('i_papel_villa','E',A,'Año 1877. En la plaza de un pueblo salvadoreño de montaña, un funcionario de levita negra lee un pliego de papel ante vecinos con sombrero de palma y mujeres con rebozo, frente a una iglesia blanca. Papel ilegible.'),
('i_boda','E',A,'Año 1899. Una pareja joven salvadoreña recién casada sale de una iglesia blanca de pueblo; ella con vestido blanco sencillo y velo, él con traje oscuro; familiares alrededor.'),
('i_orquidea','E',X,'FOTOGRAFÍA DE NATURALEZA, SIN PERSONAS: orquídeas moradas silvestres en la rama de un árbol, a la orilla de un río claro entre montañas verdes.'),
('i_vecinos','E',A,'Año 1906. Grupo de vecinos salvadoreños, hombres con sombrero en la mano y dos mujeres con rebozo, de pie frente al escritorio de un funcionario, en una oficina con ventanal.'),
# 17
('i_cipote_bus','E',X,'ESTA FOTO ES ADENTRO DE UN BUS: año 1978, El Salvador. Un niño salvadoreño moreno de 8 años, de pelo negro lacio y corto, parado junto a su mamá sentada, señala emocionado por la ventana; pasajeros salvadoreños alrededor, se ríen.'),
('i_aliados','E',A,'Año 1524. Columna de guerreros indígenas tlaxcaltecas con trajes de algodón, penachos de plumas y escudos redondos camina por un sendero de montaña, junto a unos pocos españoles con casco. Vista lejana, sin combate.'),
('i_yuca_sra','C',None,'Año 1935. Una señora salvadoreña de unos 50 años, con delantal y trenzas, fríe yuca en una cazuela sobre fuego de leña, en un puesto sencillo en la calle; en la mesa, yuca con curtido servida en hojas de huerta.'),
# 16
('i_barco_faro','E',A,'PAISAJE NOCTURNO EN EL MAR, año 1890: un barco de vela y vapor navega de noche; en el horizonte, en la costa, un volcán lejano de cono perfecto brilla con resplandor rojo en la cumbre y se refleja en el agua.'),
('i_hotel_mira','E',X,'ESTA FOTO ES EN UN MIRADOR DE MONTAÑA: noviembre de 1958, gente salvadoreña elegante, vista de espaldas, se asoma a una baranda y mira un volcán negro de cono perfecto, quieto, sin humo.'),
# 15
('i_milpa','E',X,'ESTA FOTO ES EN EL CAMPO: ladera con milpa alta y elotes tiernos, un campesino salvadoreño con sombrero camina entre las matas, luz de mañana.'),
('i_tortillas_elote','C',None,'Tortillas de elote tierno, amarillas y gruesas, tostándose en un comal de barro sobre fuego de leña; al lado, elotes tiernos con tusa.'),
('i_dominga_cama','E','E','Año 1981. Una señora salvadoreña de unos 70 años, de pelo blanco recogido, sentada en su cama con una colcha tejida, modela con los dedos una figurita de barro muy pequeña; en una mesita, figuritas de barro.'),
# 14
('i_valle_gramal','E',A,'Año 1873. Valle verde cubierto de grama alta al pie de volcanes, con una carreta de bueyes y un par de ranchos lejanos, luz de mañana.'),
('i_presidente','E',A,'Año 1874. Despacho de gobierno: un militar salvadoreño de bigote y patillas, con uniforme oscuro de gala, visto de lado y de lejos, firma papeles en un escritorio.'),
('i_soledad','E',A,'Año 1874. Una señora salvadoreña de unos 30 años, de vestido oscuro largo y mantilla, vista de perfil junto a la ventana de una casona, mira al patio.'),
('i_dos_ninas','E',A,'Año 1880. Dos hermanas salvadoreñas pequeñas, de unos 8 y 5 años, con vestidos claros, juegan en el corredor de una casona con macetas.'),
# 13
('i_playon_1658','E',A,'Año 1658, de noche. Un río de lava roja avanza lento hacia un pueblo pequeño de casas de paja y una iglesia blanca; volcán al fondo. Vista lejana, sin personas heridas.'),
('i_santocristo','E',A,'Año 1658, de noche. Vecinos indígenas de rodillas, vistos de espaldas, sostienen velas ante una cruz con Cristo de madera; al fondo, el resplandor rojo de la lava.'),
('i_mudanza_1658','E',A,'Año 1658, al amanecer, con ceniza en el aire. Familias indígenas caminan por un sendero con bultos en la espalda y canastos en la cabeza; un hombre carga una imagen de santo envuelta en manta.'),
('i_laguna_vapor','E',A,'Año 1658. Una laguna de agua oscura que humea entre rocas negras de lava recién enfriada, al amanecer; vapor espeso. Sin personas.'),
('i_fraile','E',A,'Año 1586. Un fraile franciscano mayor, con hábito café, sandalias y bordón, camina por un sendero polvoriento de Centroamérica; volcán al fondo.'),
('i_fraile_escribe','E',A,'Año 1586, de noche. Primer plano de las manos de un fraile que escribe con pluma en un cuaderno, a la luz de una vela, sobre una mesa rústica. Escritura ilegible.'),
# 12
('i_autores','E',X,'ESTA FOTO ES EN UNA REDACCIÓN DE PERIÓDICO: año 1920, dos hombres salvadoreños de traje y anteojos, de unos 50 años, discuten con el dedo levantado sobre un periódico abierto en la mesa. Texto del periódico ilegible.'),
('i_foco','E','E','Noche. Un foco encendido cuelga en el corredor de una casa salvadoreña de pueblo; debajo, una familia platica sentada en sillas de madera.'),
# 11
('i_villa_1528','E',A,'Año 1530. Villa colonial pequeña sobre una meseta: calles rectas de tierra, casas de adobe con techo de paja, una iglesia sencilla y una plaza con gente indígena y pocos españoles; colinas verdes alrededor.'),
('i_fragua','E',A,'Año 1535. Dentro de una herrería oscura, un herrero golpea al rojo vivo un hierro sobre el yunque; chispas y brasas.'),
('i_pajaro_flor','E',X,'FOTOGRAFÍA DE NATURALEZA, SIN PERSONAS: un colibrí verde brillante suspendido frente a una flor roja, fondo verde desenfocado, muy nítido.'),
('i_mudanza_villa','E',A,'Año 1545. Caravana de carretas de bueyes, caballos y gente a pie que deja una villa colonial en una meseta y baja hacia un valle ancho con un volcán.'),
# 10
('i_barcos_golfo','E',A,'Año 1684. Dos barcos de vela ingleses del siglo XVII anclados en un golfo tranquilo con islas verdes y volcanes, al amanecer.'),
('i_davis_canoa','E',A,'Año 1684. Una canoa con hombres ingleses de barba, casaca y sombrero de ala ancha llega a la playa de una isla; entre ellos, un fraile de hábito con cara seria.'),
('i_secretario','E',A,'Año 1684. Un hombre indígena de unos 50 años, con camisa blanca y manta sobre el hombro, recibe con la mano extendida a unos marineros de casaca frente a una iglesia pequeña de isla.'),
('i_iglesia_entra','E',A,'Año 1684. Gente indígena entra caminando a una iglesia pequeña y oscura de paredes blancas; hombres de casaca, vistos de espaldas, esperan a los lados de la puerta.'),
('i_estampida','E',A,'Año 1684. La gente de un pueblo de isla sale corriendo de una iglesia pequeña hacia los árboles, vista de lejos y de espaldas, polvo en el aire. Sin heridos, sin sangre.'),
('i_capitan_solo','E',A,'Año 1684. Interior de una iglesia pequeña y vacía: un hombre de casaca y sombrero de ala ancha y un fraile, solos, de pie, se miran en silencio; luz que entra por la puerta abierta.'),
# 9
('i_cacao','C',None,'Mazorcas de cacao abiertas y granos de cacao secándose sobre un petate, en un patio colonial, luz de mañana. Sin platos.'),
('i_mercaderes','E',A,'Año 1551. Comerciantes españoles con jubón y sombrero cargan mulas con sacos y salen de un pueblo de casas de paja, mientras indígenas los miran desde lejos.'),
('i_mil_veces','E','E','Año 1975. Una mamá salvadoreña con delantal y la mano en la cintura regaña a su hijo de 9 años, que mira al suelo con cara de travieso; en el piso, un guacal volcado.'),
('i_rio_grande','E',X,'PAISAJE SIN GENTE: río ancho y claro que corre entre piedras y ceibas grandes, muchas caídas de agua pequeñas, luz de mañana.'),
# 8
('i_incendio_sm','E',A,'Año 1586, de noche. Casas de paja de una villa colonial arden a lo lejos, con humo y chispas; siluetas de vecinos con cántaros de agua. Sin heridos.'),
('i_campanas','E',A,'Año 1586. Una carreta de bueyes lleva dos campanas grandes de bronce por un camino de tierra; hombres con sombrero y vecinos caminan alrededor; atrás, humo.'),
('i_gato','E',A,'UNA SOLA ESCENA. Año 1586, de noche. Primer plano de un gato atigrado parado sobre un techo de paja: agarra con los dientes la punta de abajo de UNA sola candela de cera corta, parada casi vertical, con UNA sola llama arriba que le alumbra la cara. Detrás, a oscuras, ranchos de paja.'),
('i_pleito','E',A,'Año 1586. Dos grupos de vecinos españoles y mestizos de una villa colonial discuten en una plaza de tierra, con los brazos levantados, entre casas de paja quemadas.'),
# 7
('i_queja','E',A,'Año 1634. Cuatro hombres indígenas con ropa blanca y sombrero en la mano están de pie, con dignidad, ante un funcionario español sentado tras una mesa con papeles, en un salón de piedra.'),
('i_tempisque','E',A,'Navidad de 1635, al atardecer. Familias españolas con carretas, niños y baúles acampan debajo de un árbol enorme y frondoso a la orilla de un río; fogatas pequeñas.'),
# 6
('i_guerreros','E',A,'Año 1520. Guerreros pipiles con escudos redondos adornados con plumas y banderas de tela de colores, formados en una colina verde al amanecer. Sin combate.'),
# 5
('i_siguanaba','E',A,'De noche, a la orilla de un río con luna: una mujer de pelo larguísimo que le tapa la cara y vestido blanco, vista de espaldas, lava ropa entre la neblina. Misterioso, sin sangre.'),
('i_obispo','E',A,'26 de julio de 1569. Un obispo con mitra y capa celebra misa al aire libre ante gente indígena y unos pocos españoles, en un pueblo de casas de paja; altar sencillo con flores.'),
# 4
('i_naufragio','E',A,'Año 1884, amanecer gris. Un hombre europeo joven, de barba rubia y ropa mojada de marinero, sale caminando del mar en una playa tropical vacía; restos de madera de un barco en la orilla.'),
('i_archivo_vacio','E',X,'ESTA FOTO ES EN UN ARCHIVO: manos de una persona que buscan entre libros viejos y carpetas en un estante de metal; una gaveta abierta, vacía.'),
('i_brennen_cerro','E',A,'Año 1885. Un hombre europeo de barba rubia y sombrero conversa con campesinos salvadoreños en una loma con cafetales y neblina; señala el valle.'),
# 3
('i_lavaplatos','E',X,'ESTA FOTO ES EN LA COCINA DE UN RESTAURANTE EN ESTADOS UNIDOS: año 1968, un hombre salvadoreño de unos 30 años, con delantal blanco, lava platos en un fregadero grande de metal con vapor.'),
('i_carta','E','E','Año 1968. En el corredor de una casa de pueblo, una mujer salvadoreña lee en voz alta una carta a su familia y vecinos, que la escuchan atentos. Texto ilegible.'),
('i_llave','H',None,'Un señor salvadoreño de unos 60 años abre con llave el portón de una casa grande y moderna, cerrada, en un pueblo de El Salvador; hojas secas en la entrada.'),
# 2
('i_terremoto_1854','E',A,'Abril de 1854. Calle de San Salvador con casas de adobe y tejas caídas y una torre de iglesia rajada; vecinos con ropa de la época miran los escombros. Sin heridos.'),
('i_cobrador','E',X,'ESTA FOTO ES EN LA PUERTA DE UN BUS: año 1980, un cobrador salvadoreño joven va colgado de la puerta de un bus de colores, grita la ruta con la mano junto a la boca. El bus no tiene letras.'),
# 1
('i_colon_mar','E',A,'Año 1502. Un barco de vela de Cristóbal Colón en medio de una tormenta en el Caribe, olas altas y cielo negro. Vista lejana.'),
('i_escuela','E',X,'ESTA FOTO ES EN UN AULA: año 1970, una maestra salvadoreña señala un mapa sin letras en la pared; niños con uniforme la escuchan.'),
('i_corrige','H',None,'En una cafetería de Estados Unidos, una mujer salvadoreña de unos 60 años, con uniforme de trabajo, corrige con una sonrisa y el dedo levantado a un compañero de trabajo estadounidense.'),
# cierre
('i_parada3','H',None,'Parada de bus en Los Ángeles al atardecer: tres salvadoreños de unos 65 años, dos hombres y una mujer, conversan y se ríen en la banca, mientras un bus se acerca al fondo.'),
('i_abuelo_cuenta','H',None,'Sala de un apartamento en Estados Unidos: un abuelo salvadoreño le cuenta una historia a su nieto de 8 años con las manos abiertas; el niño lo escucha fascinado; una foto vieja de un pueblo en la mesa.'),
]
import json
if __name__=='__main__':
    assert len({x[0] for x in I})==len(I); print(len(I))
    ex=[dict(nombre=n,tipo=t,prompt=p+N,**({'prefijo':f} if f else {})) for n,t,f,p in I]
    json.dump({"tipo":"imagenes","video":"14-nombres-de-los-pueblos","extra":ex},open('pedidos/imagenes-nombres14.json','w'),ensure_ascii=False,indent=0)
