# Búsqueda profunda de fotos (IMPORTANTÍSIMO)
Leer ../guion.md (tus puntos) y este archivo. Se busca la imagen que MUESTRA lo que dice cada frase, a pantalla completa en un televisor.
Prioridad por punto: (1) el pueblo en foto vieja (calle, iglesia, parque, mercado; mejor 1900-1990); (2) la persona, objeto o documento que se nombra; (3) grabados, mapas y páginas de libros antiguos para los hechos coloniales; (4) el lugar como se ve hoy SOLO si la frase habla de hoy (marcarlo HOY).
Dónde: Wikimedia Commons (categorías de cada municipio), Library of Congress, archive.org, NYPL, SMU, bibliotecas y archivos universitarios (UES, UCA, MUPI, Museo Nacional), Smithsonian/GVP, David Rumsey, John Carter Brown, FamilySearch, diarios (elsalvador.com, LPG, El Faro, Diario Co Latino, El Mundo, Diario El Salvador), blogs de nostalgia y de pueblos, Flickr, Facebook/Pinterest visibles, hmdb.org, UNESCO.
Reglas:
- Cada foto: URL DIRECTA del archivo de imagen (jpg/png/webp, la versión más grande) y URL de la página. Sin URL directa no sirve. Comprobar que la página diga qué es y de cuándo.
- Lado mayor de 1000 px o más; entre 700 y 1000 solo si es única. Preferir horizontal. Avisar marcas, texto impreso o bordes.
- Nada animado o coloreado con IA, nada de otro país o de otro pueblo, ningún retrato dudoso: si no es seguro que sea esa persona, no va.
- NO descargar por atajos si un sitio bloquea: anotar solo la página y seguir.
- Mínimo 8 fotos buenas por pueblo si existen; seguir buscando con grafías y sinónimos antes de rendirse.
Entrega: `archivo/fotos_<letra>.json` = lista de {"nombre":"f_<pueblo>_<nn>","url":"<directa>","pagina":"...","muestra":"...","anio":"...","confianza":"alta|media","frase":"<frase del guion que ilustra>","px":"ancho x alto si se sabe","ojo":"..."}. JSON válido. Guardar avances por pueblo. Sin git, sin lanzar agentes.
Respuesta final: máximo 8 líneas: cuántas por pueblo, la mejor de cada uno y qué frases quedaron sin imagen.
