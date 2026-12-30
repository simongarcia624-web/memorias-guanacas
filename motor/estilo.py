# Identidad visual del canal: prefijos de prompt para las imágenes y movimientos de cámara.
# Cambiar algo acá cambia TODOS los videos: hacerlo solo con aprobación de Simon.

COMIDA = (
    "Fotografía gastronómica cinematográfica e hiperrealista de comida tradicional de El Salvador, preparada y presentada "
    "exactamente como en El Salvador (no la versión de México, Guatemala, Honduras ni de otro país). Luz natural cálida de "
    "ventana, vapor real, texturas muy detalladas, profundidad de campo de lente 85 mm, colores apetitosos y naturales, sin "
    "filtros. Ambiente de cocina de una casa salvadoreña sencilla: pared repellada y pintada, azulejos, plancha de leña de "
    "ladrillo repellado o cocina de gas, comal de barro, mesa de madera o con mantel plástico. Nada de chozas ni paredes de "
    "barro sin pintar. Sin texto, sin logos, sin marcas de agua. Si aparecen manos: manos reales y anatómicamente correctas. "
    "Imagen a sangre completa, sin bordes ni marcos.")

EPOCA = (
    "Fotografía documental realista de El Salvador a fines de los años 80, como una foto familiar auténtica tomada con "
    "película de 35 mm: luz cálida natural, grano fino, colores apenas desvaídos (sin sepia ni filtro exagerado). Gente "
    "salvadoreña real, de rasgos mestizos centroamericanos, con ropa de diario limpia y sencilla de la época, sin poses, sin "
    "mirar a cámara, sin disfraces ni peinados exagerados. Calles, mercados y ferias creíbles de pueblo salvadoreño. "
    "Las casas son viviendas salvadoreñas humildes pero dignas de los años 80, de colonia o de pueblo: paredes de bloque o "
    "bahareque repelladas y pintadas (verde agua, celeste, crema o rosado, con la pintura algo gastada), piso de ladrillo de "
    "cemento de colores, techo de teja o lámina con vigas de madera, puertas y ventanas de madera o metal pintadas, cortinas "
    "de tela floreada, mesa con mantel plástico, sillas de madera, calendario o cuadro religioso en la pared, trastes de "
    "peltre y de plástico. La cocina tiene una plancha de leña de ladrillo repellado con comal, o una cocina de gas. NADA de "
    "chozas, pisos de tierra, paredes de barro sin pintar ni aspecto de aldea africana o prehistórica. Sin texto, sin "
    "carteles legibles, sin marcas de agua. Imagen a sangre completa, sin bordes ni marcos.")

HOY = (
    "Fotografía realista contemporánea, luz cálida y suave, tono íntimo y nostálgico, cine de autor. Salvadoreños que hoy "
    "viven en el extranjero. Sin texto, sin logos, sin marcas de agua. Imagen a sangre completa, sin bordes ni marcos.")

# Época sin casas: para escenas en estaciones, parques, cines, aeropuertos, cerros (EPOCA tira todo hacia casas y cocinas).
EPOCA_AFUERA = (
    "Fotografía documental realista de El Salvador en los años 60 a 80, como una foto auténtica tomada con película de 35 mm: luz "
    "natural, grano fino, colores apenas desvaídos (sin sepia). Gente salvadoreña real, de rasgos mestizos centroamericanos, con ropa "
    "de diario limpia y variada de la época, sin poses, sin mirar a cámara. La escena ocurre EXACTAMENTE en el lugar que se describe; no "
    "agregar casas, cocinas ni salas si no se piden. Sin texto, sin carteles legibles, sin marcas de agua. Imagen a sangre completa, sin bordes ni marcos.")

# Escenas anteriores a la fotografía (siglos XVI a XIX): video 14 en adelante. No cambia los otros prefijos.
ANTIGUA = (
    "Fotograma realista de una película histórica muy cuidada, ambientada en lo que hoy es El Salvador. Luz natural, colores sobrios y "
    "reales (sin sepia), detalle fino, encuadre de cine. Ropa, casas y objetos fieles al año que se indica, SIN anacronismos: nada de "
    "electricidad, plástico, vehículos de motor ni ropa moderna. Gente indígena y mestiza centroamericana de rasgos reales, retratada con "
    "dignidad, sin disfraces ni caricatura. La escena ocurre EXACTAMENTE en el lugar que se describe. Sin texto, sin marcas de agua. "
    "Imagen a sangre completa, sin bordes ni marcos.")

PREFIJO = {"C": COMIDA, "E": EPOCA, "H": HOY, "X": EPOCA_AFUERA, "A": ANTIGUA}

# Movimientos de cámara (todos rígidos). z = zoom inicio/fin (máx 1.4), c0/c1 = centro inicio/fin, rot = giro en grados.
MOVIMIENTOS = {
    "push":  dict(z=[1.0, 1.14]),
    "pull":  dict(z=[1.16, 1.02]),
    "izq":   dict(z=[1.12, 1.12], c0=[0.60, 0.5], c1=[0.40, 0.5]),
    "der":   dict(z=[1.12, 1.12], c0=[0.40, 0.5], c1=[0.60, 0.5]),
    "baja":  dict(z=[1.12, 1.06], c0=[0.5, 0.375], c1=[0.5, 0.575]),
    "sube":  dict(z=[1.08, 1.14], c0=[0.5, 0.60], c1=[0.5, 0.40]),
    "gira":  dict(z=[1.14, 1.10], rot=[-2.5, 2.5]),
    "lento": dict(z=[1.04, 1.10]),
}


def movimiento(toma):
    """Parámetros de cámara de una toma: el movimiento por nombre, con los ajustes propios de la toma encima."""
    d = dict(MOVIMIENTOS[toma.get("mov", "lento")])
    for k in ("z", "c0", "c1", "rot"):
        if k in toma: d[k] = toma[k]
    return d
