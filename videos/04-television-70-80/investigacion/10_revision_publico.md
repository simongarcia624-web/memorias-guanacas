# 10 · Revisión del guion v1 como lo leería el público

Revisión del 11/12/2026. Se leyó `guion.md` como lo leería un salvadoreño de 55 a 75 años que vivió esa televisión
(la mitad vive en EE. UU. y la mitad mira con subtítulos). Se cruzó con `08_verificacion_*.md`, `guion_datos.md` y las notas de clips.
Formato: **frase → problema → cambio propuesto**. Prioridad: 🔴 cambiar antes de grabar · 🟡 conviene · ⚪ opcional.

---

## 0. Lo más urgente (resumen)

1. 🔴 **"Rogaciano Chilango, que en 1987 ya estaba en el escenario del programa"** (punto 1): no tiene fuente. No está en `guion_datos.md`,
   y la nota del clip 21 dice "No nombrar al personaje cómico". Lo que sí hay: Chilango (Óscar Saúl Avelar, murió el 12/08/2025) hizo
   "Todo Queda en Familia" en Canal 12, "El Brindis del Mediodía" en TCS y "¡Qué Pasa!" en Canal 21. Así lo dice Diario El Mundo
   (https://diario.elmundo.sv/escena/fallece-chilango-el-ultimo-gran-comediante-salvadoreno-de-su-generacion), que **no menciona Fin de Semana**.
2. 🔴 **"Mike Mike, la de los cartapacios y las mochilas del colegio"**: en El Salvador, *cartapacio* se entiende casi siempre como **cuaderno**,
   y la lista "NO decir" n.º 13 prohíbe decir cuadernos. Además, la mochila de la escuela se llama **bolsón**: la RAE lo marca para El Salvador,
   Guatemala y Honduras (https://dle.rae.es/?w=bols%C3%B3n).
3. 🔴 **Los nombres raros escritos a la fonética saldrían también en los subtítulos.** `herramientas/voz.py`, `revisar.py` y `armar_video.py`
   usan el mismo `sec["texto"]` para la voz, para Whisper y para el `.srt`. Hay que elegir una de dos (ver sección 5):
   (a) agregar un campo opcional `texto_voz` por sección, o (b) usar solo grafías que también sirvan en pantalla.
4. 🟡 **Miss Universo "se cuenta con orgullo"**: el 30 de julio de 1975, once días después del certamen, ocurrió la masacre estudiantil de la UES.
   Diario El Mundo dice: "Mientras todo esto ocurría, en el país se gestaba el concurso de Miss Universo"
   (https://diario.elmundo.sv/nacionales/hace-medio-siglo-ocurrio-la-masacre-estudiantil-de-la-ues). Parte del público lo va a mencionar.
   Lo que más va a molestar es el "orgullo" dicho como algo de todos.
5. 🟡 **Mundial 82, "el país entero se sentó frente al televisor"**: el comentario seguro es "yo lo oí por radio". Agregar el radio, que es un recuerdo general.

---

## 1. Lo que un salvadoreño que lo vivió discutiría

### Palabras y expresiones que no suenan salvadoreñas

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "Recién en 2020 se hizo público que la canción era suya." (p. 8) | "Recién en…" para decir "no fue sino hasta" suena argentino o uruguayo. En El Salvador se dice "hasta". | "Fue hasta 2020 que se supo que la canción era suya." |
| "Estaba Mike Mike, la de los cartapacios y las mochilas del colegio" (p. 7) | *Cartapacio* = cuaderno para el público (ver 0.2). *Mochila del colegio* suena a otro país; aquí se dice **bolsón**. | "Estaba Mike Mike, la de los bolsones de la escuela…". Quitar "cartapacios". |
| "…llegó a la espalda de miles de cipotes que iban a la escuela" (p. 7) | Está bien, pero repite "escuela" si se toma el cambio anterior. | "…y con los años anduvo en la espalda de miles de cipotes." |
| "la Kolashanpan, la gaseosa de La Cascada" (p. 8) | Se entiende, pero en el habla salvadoreña es más común **soda**. "Gaseosa" suena a Colombia o Argentina. | "la Kolashanpan, la soda de La Cascada", o sin sustantivo: "la Kolashanpan, de La Cascada". |
| "el equipo se paró mucho mejor" (p. 6) | "Pararse bien en la cancha" es jerga del fútbol rioplatense. | "el equipo jugó mucho mejor y perdió apenas por un gol". |
| "Así, a pulso, arrancó la televisión salvadoreña." (p. 11) | "A pulso" se usa en El Salvador, pero "arrancó" junto a "a pulso" suena a locutor. | "Así, a puro pulso, empezó la televisión en El Salvador." |
| "Para todos era 'el Chele' Rucks." (p. 2) | El apodo tiene fuente (03_adultos.md, elsalvador.com). "Para todos" generaliza. | "Todo mundo le decía 'el Chele' Rucks." Es la forma salvadoreña de generalizar y suena a recuerdo, no a dato. |
| "Kiko, el del Chavo del Ocho" (p. 8) | En los subtítulos, la grafía de Chespirito es **Quico**. La prensa salvadoreña usa "Kiko" y el video, "Quico". En voz suena igual. | Dejar "Kiko" (como elsalvador.com) o pasar a "Quico". Da igual en voz; elegir una y usarla siempre en pantalla. |
| "Heidi o Candy" (p. 3) | Aquí la serie se conocía como **Candy Candy**. "Candy" solo suena incompleto. | "como Heidi o Candy Candy". |
| "Chirajito, el payaso de Arístides Alfaro" (p. 3) | Suena a que el payaso era propiedad de Alfaro. | "Chirajito, el payaso que hacía Arístides Alfaro". |
| "¿qué era lo primero que buscabas cuando prendías la tele?" (cierre) | Con tres o cuatro canales no se "buscaba". Suena a control remoto y cable. | "¿qué programa no te perdías por nada?" |

### Generalizaciones que alguien va a refutar

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "Y el país entero se sentó frente al televisor." (p. 6) | Muchos no tenían tele en 1982 y lo oyeron por **radio**. Es el comentario más seguro del video. | "Y medio país lo siguió, frente al televisor o pegado al radio." |
| "la goleada que nadie olvida" (intro) y "un momento que nadie olvida" (p. 6) | "Nadie" dos veces, y en el mismo tema. | Intro: "la goleada del 82". P. 6: "un momento que todavía se cuenta". |
| "Y en muchas casas se gritó como si fuera un gol de victoria." | Correcto ("en muchas casas"). | Mantener. |
| "con un lema que todos recuerdan: 'Canal 12 se atreve'" (p. 4) | Exagera: Canal 12 era el canal nuevo y muchos veían sobre todo el 2, el 4 y el 6. | "con un lema que muchos todavía repiten". |
| "con su '¡Guácata!' que todos repetían" (p. 3) | Pasa, pero va junto a otros "todos". | "que los cipotes repetían". |
| "la TCS que todos conocemos" (p. 11) | Quien se fue en los 80 conoció los canales sueltos. Además "TCS" se dice como sigla (ver 5). | "la TCS de hoy". |
| "la casa entera se quedaba frente al televisor" (p. 1) / "la familia entera" (intro) / "toda la familia junta" (p. 2) / "la familia entera" (p. 1, humoristas) | La misma imagen cuatro veces. Cansa y suena a fórmula. | Dejarla en la intro y en el punto 1. En el p. 2: "el programa del domingo en la tarde". En el p. 1, los humoristas: "que hacían reír a todo el mundo". |
| "Las imágenes de esos días quedaron grabadas en la memoria de todo el país." (p. 5) | Generaliza y suena a noticiero. | "Muchos todavía se acuerdan dónde estaban ese mediodía." Es un recuerdo general y no dice nada de cómo lo cubrió la TV (NO decir n.º 5). |
| "cada mayo, el programa celebraba su aniversario con el público" (p. 2) | Solo está probado el **primer** aniversario (1/5/1988, clip 02). "Cada mayo" durante 35 años no tiene fuente. | "y en mayo de 1988 celebró su primer aniversario con el público en el estudio". |
| "Durante décadas, casi nadie supo quién estaba detrás de esa música." (p. 8) | Ya lo dice "Lo que pocos sabían". Es redundante. | Borrar esta frase y dejar solo la de 2020. |

### Cosas que pueden parecer de otra década o mal ubicadas

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "Hubo un tiempo en que la televisión en El Salvador duraba dos horas por noche. Y la familia entera se juntaba frente a un solo aparato…" (intro) | Las dos horas son de **1956**. Una persona de 55 a 75 años no vivió eso como televidente. Así contado, mezcla 1956 con los 80 y alguien va a decir "en los 80 ya había tele todo el día". | "Cuando la televisión llegó a El Salvador, duraba apenas dos horas por noche. Veinte años después, ya era parte de la casa: la familia entera frente a un solo aparato." |
| Punto 11 completo | Es el punto más largo y casi todo es de los 50 y 60 (1956, 1959, 1965, 1966). En un video "de los 70 y 80" se siente como clase de historia. | Recortar: quitar "El Canal 2 también lo fundó Boris Eserski. Y al año siguiente, en 1966…" (ver tono). Dejar 1956 → 1965 → 1973 a colores → 1986 TCS. |
| "Así, poco a poco, los canales que más veíamos fueron quedando en las mismas manos." (p. 11) | Puede leerse como crítica al monopolio de TCS, un tema con posturas políticas. | Borrar. El dato de 1986 ya lo cuenta sin juicio. |
| "Aniceto … se metía a las casas con 'Todo Queda en Familia'" dentro del punto de Canal 12 (p. 4) | Al estar en el punto 4 queda implícito que era de Canal 12. 08 dice "No decir que fue de Canal 12", aunque el clip 31 muestra el logo de Canal 12 (retransmisión de homenaje) y Diario El Mundo (nota de Chilango) lo pone en Canal 12. "En los ochenta" tampoco tiene año. | Aceptable con la nueva fuente (El Mundo + logo del clip 31). Anotarlo en `guion_datos.md`. Mantener "a fines de los ochenta" y no dar años. |
| "Carlos Álvarez Pineda murió en 1993. Pero Aniceto sigue apareciendo cada vez que alguien recuerda cómo nos reíamos en los ochenta." (p. 4) | Bien. | Mantener. |
| "Fin de Semana siguió al aire, con pausas, hasta 2009." / "Domingo para Todos duró hasta diciembre de 2021" | Correcto y con fuente. | Mantener (sirve para cerrar). |
| "El sábado tenía su hora. Se terminaba de comer…" (p. 1) | No hay fuente del **horario** de Fin de Semana. "Se terminaba de comer" sugiere una hora (¿almuerzo o cena?) y alguien va a decir "era en la tarde" o "era en la noche". | "El sábado tenía su programa. Se acomodaban las sillas y la casa entera se quedaba frente al televisor." |

---

## 2. Sensibilidad

### Guerra (punto 5 y otros)

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "con la violencia de fines de los setenta, fue ahí donde se vieron las primeras imágenes de la guerra" (p. 5) | Es neutra y va atribuida ("un investigador"). Riesgo bajo. Para algunos la guerra empieza en 1980 o 1981. | "…fue ahí donde se vieron las primeras imágenes del conflicto." Mantener la atribución. |
| "radios y canales tenían que encadenarse para leer los comunicados del gobierno" (p. 5) | En 1980 gobernaba la **Junta**. "Gobierno" es neutro y correcto. | Mantener sin adjetivos. |
| "Y en noviembre de 1989, en medio de la ofensiva, volvió el toque de queda." | "La ofensiva" a secas: quien la vivió sabe cuál es, pero los subtítulos y los más jóvenes no. No hay que poner adjetivos de ningún lado (NO decir n.º 17). | "Y en noviembre de 1989, durante la ofensiva de noviembre, hubo estado de sitio y volvió el toque de queda." |
| "Por eso, para muchos, la tele de esos años … de quedarse en casa y de esperar juntos a que pasara." | Bien: no toma partido. | Mantener. |
| "Con los años, y ya en tiempos de guerra, la teleclase se fue apagando." (p. 10) | Bien. No mencionar las torres que voló la guerrilla (está en 08): eso sí se leería como toma de partido. | Mantener tal cual. |
| "un país que, en medio de tiempos tan difíciles, se juntó a ver a su selección" (p. 6) | Bien. | Mantener. |

### Miss Universo 1975 (punto 9)

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "Medio siglo después, sigue siendo uno de esos recuerdos que se cuentan con orgullo." | Para una parte del público, 1975 es también el año de la masacre estudiantil del 30 de julio (once días después), con un gobierno criticado por el gasto en el certamen. "Con orgullo" dicho para todos va a provocar respuestas. **No hay que agregar la masacre** si no se investiga a fondo: abre un tema que el video no puede tratar bien. | "Medio siglo después, muchos todavía lo cuentan." Opcional: dejar el foco en la tele ("y muchos lo vieron en su casa"). |
| "con la emoción de saber que ese día otros países estaban mirando a El Salvador" | Está bien. | Mantener. |

### Canuto y muertes de personajes

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "Y a su lado estaba Mario Segura, el inolvidable Canuto." (p. 2) | Por la acusación que hubo (NO decir n.º 15), "el inolvidable" invita a comentarios que la saquen. No hay que nombrarla ni elogiar de más. | "Y a su lado estaba Canuto, Mario Segura." Neutro y sin adjetivo. |
| "Pizarrín, Carlos Sandoval, el único de aquel elenco que sigue con nosotros" (p. 3) | Está probado. Da a entender que murieron Chirajito (2010), Tío Periquito (2007) y Prontito (2000, confianza media). Correcto. | Mantener. No dar los años de muerte. |
| "Carlos Álvarez Pineda murió en 1993." | Correcto ("en 1993", sin día). | Mantener. |
| "Como Rogaciano Chilango…" (p. 1) | Sin fuente para 1987 ni para Fin de Semana (ver 0.1). Además Chilango murió en agosto de 2025; la familia y los seguidores están atentos. | Borrar la frase. Si se quiere nombrarlo, ponerlo en el punto 4: "junto a Rogaciano 'Chilango', Saúl Avelar", con la fuente de Diario El Mundo. |
| "el acuerdo lo hicieron su papá y su tío, sin consultarla a ella" (p. 8) | Es un asunto de familia, con **una sola fuente**. Puede leerse como reproche al papá. | "La agencia eligió su canción, y el trato se hizo sin consultarla a ella." Sin nombrar al papá ni al tío. |

---

## 3. Ausencias que van a generar el "¿y X?"

Ordenadas de más a menos probable. **Solo** las marcadas ✅ tienen datos en la investigación para nombrarlas al pasar.

| # | "¿Y …?" | ¿Hay datos? | Cómo nombrarlo al pasar (si se decide) |
|---|---|---|---|
| 1 | **Chespirito / El Chavo** | ✅ Parcial. Sus shows en vivo en San Salvador (El Poliedro, 1/12/1975; Gimnasio Nacional, 3/12/1976) salen en anuncios de prensa de Diario El Mundo (05_archivo n.º 90, **una fuente**). Que pasaba por Canal 2 y Canal 6 lo dicen solo Wikipedia y EDH-C6-40 (media). | P. 8, junto a Kiko: "Kiko, el del Chavo del Ocho, que todos veíamos" no tiene fuente. Mejor: "…de Chespirito, que hasta vino a presentarse a San Salvador a mediados de los setenta". Así lo dice la fuente, sin canal. |
| 2 | **Las telenovelas** | ❌ No hay títulos con fuente salvadoreña (03_adultos, sección 7). | No nombrar títulos. Como mucho, un recuerdo general en el cierre: "…y las telenovelas de la noche". |
| 3 | **Éxitos Musicales (Canal 6) / Sergio Gallardo** | ✅ Desde 1976, más de 15 años, primero con Sergio Gallardo (EDH-C6-40 + TCS Ahora, alta para el año). | Encaja en el p. 11 tras el color: "Y desde 1976, en ese mismo Canal 6, Éxitos Musicales, con Sergio Gallardo." |
| 4 | **TCS Noticias (1987) / "Frente a Frente" con el Chiri Rivas** | ✅ media (galerías de elsalvador.com y eldiariodehoy, mismo grupo). TCS Noticias empezó el 24/8/1987. | P. 5, una línea: "y en 1987 apareció TCS Noticias". No dar la hora. |
| 5 | **Lucha libre, "Sábado Gigante", películas mexicanas de los domingos** | ⚠️ "Sábado Gigante" en Canal 4: clip del 22/7/1989. "Festival Cinematográfico": solo Wikipedia. Lucha libre: sin datos. | Si se usa el clip de Sábado Gigante, sin narrar o con "en 1989, Sábado Gigante también se veía por el 4". |
| 6 | **"Juegue, ría y gane" con Ana María y Aída** | ✅ ya está nombrado (p. 1). Las presentadoras: una fuente (05_archivo n.º 2). | Opcional. |
| 7 | **"Buscando Estrellas", "El Plan de Don Adán", "Lotín de la Fortuna"** | ⚠️ Solo una lista de comentarios en la nota de la demolición de Canal 2 (2022), sin años. | No nombrarlos como dato. Si acaso, en el cierre como pregunta: "¿Te acordás de Buscando Estrellas?" Al ser pregunta, no se afirma nada. |
| 8 | **Supercine / Ciclo del terror (Canal 6, 9 de la noche)** | ✅ EDH-C6-40 (una fuente). | Opcional, en el p. 11. |
| 9 | **"Las Puntadas de Aniceto"** | ⚠️ Solo Wikipedia. | No nombrar. |
| 10 | **El himno y la carta de ajuste al cierre de la transmisión** | ❌ Sin fuente para los 70 y 80. | No decir nada. Si aparece en comentarios, se podría investigar para otro video. |
| 11 | **Canal 4 y los deportes / quién narró el Mundial** | ❌ (NO decir n.º 1). | Nada. |
| 12 | **Cocolito** | Es de los 90 (NO decir n.º 13). | Nada. Alguien lo va a pedir; está bien que no esté. |

**Recomendación:** nombrar al pasar el 1 (Chespirito en San Salvador), el 3 (Éxitos Musicales) y el 4 (TCS Noticias). Los tres tienen datos y
desactivan los "¿y X?" más probables con una línea cada uno. Las telenovelas van como recuerdo general en el cierre.

---

## 4. Tono: frases de "YouTube artificial", relleno y partes largas

| Frase | Problema | Cambio propuesto |
|---|---|---|
| "Lo que pasó ese día ya es parte de la historia:" (p. 6) | Fórmula de suspenso. | "Ese día, Hungría nos ganó diez a uno." |
| "La historia es curiosa." (p. 8) | Fórmula. | Borrar. Pasar directo a "La agencia de publicidad eligió su canción…". |
| "Lo que pocos sabían en ese entonces es que…" (p. 8) | Fórmula, y queda repetida con "casi nadie supo". | "La música de ese jingle salió de una canción de una santaneca, Celina Batlle, que se llamaba 'Patria'." |
| "No era un experimento cualquiera." (p. 10) | Fórmula. | "Se habló de ella fuera del país, y llegó a llevarse buena parte de lo que se gastaba en la reforma." (Lindo-Fuentes: cerca de la mitad del presupuesto, confianza media. Agregar a `guion_datos.md`, que hoy no lo tiene). |
| "El resultado se recuerda. Pero el gol de Zapata se recuerda más. Porque fue el gol de un país…" (p. 6) | Cierre de fórmula que repite lo dicho dos párrafos antes. | "Por eso, más que el diez a uno, lo que se cuenta es el gol de Zapata." |
| "Pero los que lo vieron nacer, a fines de los ochenta, saben que esos primeros domingos tenían algo especial." (p. 2) | Relleno ("algo especial" no dice nada). | Borrar, o cambiar por algo concreto que se vea en el clip 02. |
| "Por eso, para tantos salvadoreños que se fueron del país, escuchar ese jingle no es escuchar un anuncio. Es escuchar un pedacito de su tierra." (p. 8) | Funciona con este público (la mitad en EE. UU.), pero es la frase más "emotiva fabricada". | Mantener una sola de estas frases en todo el video, esta o la del cierre ("Quizás hoy vivís lejos…"), no las dos. Sugiero quedarse con la del cierre. |
| "Y la canción tampoco se quedó quieta:" (p. 8) | Va bien, pero alarga un punto que ya es largo. | Ver "partes largas". |
| "Eran anuncios hechos con lo que había. Muchos tenían una canción pegajosa que se quedaba todo el día dando vueltas en la cabeza." (p. 7) | Relleno genérico. | "Eran anuncios hechos con lo que había, y con un jingle que se te pegaba todo el día." |
| "Muchos recuerdan los concursos, los premios, el público del estudio y la voz de Willie Maldonado presentando a cada artista." (p. 1) | Lista genérica que repite el párrafo anterior. | Dejar solo: "Y la voz de Willie Maldonado presentando a cada artista." Enseguida, [SUENA]. |
| Párrafo de Mike Mike: "La fundó en septiembre de ese año un matrimonio, Miguel Elías Miguel y Lilian Bahaia de Miguel…" (p. 7) | Suena a ficha de enciclopedia en medio de un recuerdo. | "Estaba Mike Mike, la de los bolsones de la escuela, una empresa salvadoreña que venía desde 1965." Los nombres pueden ir en un rótulo. |

### Partes largas
- **Punto 11** (≈ 2:30 sin el [SUENA]): quitar "El Canal 2 también lo fundó Boris Eserski… mismas manos" (2 frases), "Empezó con muy poco: un transmisor usado…"
  (una sola fuente; es detalle) y dejar Canal 4 en media frase.
- **Punto 8** (Kolashanpan): son dos comerciales, la historia de Celina Batlle y la versión de los Hermanos Flores. Quitar "Durante décadas…",
  "La historia es curiosa" y la línea de los Hermanos Flores (que además es de 2016, fuera de época y con una sola fuente). Mover
  "Hoy la Kolashanpan se sigue tomando…" al final del punto, como cierre.
- **Punto 6**: la frase "Después perdimos uno a cero con Bélgica y dos a cero con la Argentina de Maradona, y quedamos fuera en la primera ronda."
  y el párrafo siguiente cuentan **lo mismo dos veces**. Unir así: "Cuatro días después, también en Elche, el equipo jugó mucho mejor y Bélgica
  ganó apenas uno a cero. Y en Alicante, contra la Argentina de Maradona, campeona del mundo, perdimos dos a cero, con goles de Pasarela, de penal,
  y de Bertoni. Quedamos fuera en la primera ronda."
- **Punto 5**: el título es "Teleprensa…", pero el terremoto y la OTI no tienen que ver con Teleprensa. Funciona porque el título dice "y las
  noticias en tiempos difíciles"; no cambiarlo.

---

## 5. Pronunciación para Gemini TTS

### Primero, cómo aplicarla (problema de los subtítulos)
`herramientas/voz.py` (línea 44) manda `sec["texto"]` al TTS; `revisar.py` lo compara con Whisper y `armar_video.py` arma el `.srt` con
**ese mismo texto**. Si escribimos "Pójtamo" en `texto`, el subtítulo dice "Pójtamo" (y la mitad del público lee subtítulos).
- **Opción A (recomendada):** campo opcional `texto_voz` por sección en `video.json`. Cambio chico en el motor: `voz.py` usa
  `sec.get("texto_voz", sec["texto"])`, y `revisar.py` compara contra el mismo campo. `armar_video.py` sigue con `texto` para el `.srt`.
  Regla: `texto_voz` tiene que tener **la misma cantidad de palabras** que `texto`, porque `alinear_texto` empareja palabra por palabra.
  (Es un cambio de motor: avisar a Simon antes de hacerlo.)
- **Opción B:** usar en `texto` solo las grafías que también sirven en pantalla (marcadas "B ok" abajo) y probar el resto en la prueba de 1 minuto.

### Tabla

| Palabra en el guion | Cómo la leería mal | Escribir para la voz | ¿Sirve en subtítulo? |
|---|---|---|---|
| Pohtamo | "Pota-mo" o "Po-tá-mo" | **Pójtamo** (así lo dice 08) | No (solo en `texto_voz`) |
| Anne Marie | "Ane Marie" en español, sílaba por sílaba | **Án Marí** | No |
| Helen O'Connell | "Elen O-Con-nel", con el apóstrofo raro | **Jélen O Cónel** | No |
| Bob Barker | "Bob Barquér" | **Bob Bárker** | B ok (la tilde molesta poco) |
| Passarella | "Pasa-re-ya" | **Pasarela** (así se pronuncia en Argentina) | No (en pantalla, "Passarella") |
| Bertoni | bien casi siempre | **Bertóni** si en la prueba lo acentúa mal | No |
| Eserski | "É-ser-ski" o "E-ser-es-ki" | **Esérski** | No |
| Rucks | "Ruks" o "Rú-ques" | **Ruks** | No |
| Béneke | bien (ya lleva tilde) | Béneke | B ok |
| Celina Batlle | "Bat-le" o "Bá-ye" | **Preguntar al socio cómo se dice en El Salvador.** La pronunciación catalana es "Bátye", pero en El Salvador puede decirse "Batle". No adivinar. | — |
| Willie Maldonado | "Vi-lie" | **Güili Maldonado** | No |
| Gerardo Parker | "Parquer" | **Párker** | B ok |
| Miami | "Mi-a-mi" | **Mayami** (así se dice en El Salvador y en EE. UU.) | No |
| Miss Universo | "Mis" está bien | Miss Universo | — |
| St. Jack's | "Ese-te punto Jacks" | **Sein Yaks** (confirmar con el socio cómo lo decía el comercial) | No (en pantalla, "St. Jack's") |
| ADOC | "A-De-O-Ce" | **Adóc** (se dice como palabra) | No |
| Mike Mike | "Mi-ke Mi-ke" | **Maik Maik** | No |
| Marysa | "Ma-rí-sa" está bien | **Marisa** | B ok |
| Kolashanpan | puede cortar en "Kolas-hanpan" | **Kolashánpan**; probar en el minuto de prueba | B ok |
| Édgar Vivar | bien | — | — |
| Porsisoca | bien | — | — |
| TCS | "tecs" o "te-ce-ese" en inglés | **Te Ce Ese** (como se dice aquí) | No |
| OTI | "o-te-i" letra por letra | **la Óti** (como palabra) | No |
| Canal 2, 4, 6, 8, 10, 12 | bien | Escribir en letras solo si en la prueba dice "dos" con una pausa rara | — |
| 219 aulas | "doscientos diecinueve" (masculino) | **doscientas diecinueve aulas** | B ok |
| 71 candidatas | "setenta y uno candidatas" | **setenta y una candidatas** | B ok |
| 1956, 1965, 1973, 1986… | a veces "uno nueve cinco seis" | **mil novecientos cincuenta y seis**, etc. Escribir en letras **todos** los años en `texto_voz`; en `texto` pueden quedar en cifras. | En pantalla, cifras |
| "30 de noviembre", "6 de abril", "19 de julio", "3 de mayo", "5 de junio", "10 de octubre" | bien en general; "6 de abril" a veces "sexto" | en letras en `texto_voz` | — |
| "Canal 6 en El Salvador" (coro) | bien | — | — |
| "¡Guácata!", "¡Marachitos!" | bien, pero puede gritarlo | sin signos de exclamación en `texto_voz` si sale exagerado | — |
| "Número once: …" | bien | — | — |
| "(…) en vivo... pero" (puntos suspensivos, p. 5) | pausa larga o tono raro | usar coma | B ok |

---

## 6. Datos que quedaron sin respaldo en `guion_datos.md` (para la revisión frase por frase)

- "Como Rogaciano Chilango, que en 1987 ya estaba en el escenario del programa" → **sin fuente** (sacar).
- "cada mayo, el programa celebraba su aniversario" → solo el primero (1988) → cambiar.
- "Llegaban circos de gira por el país" → clip "Circo Aguilar Hnos., Domingo para Todos", 24/01/1988 (05_archivo n.º 31): agregarlo a `guion_datos.md`.
- "la Televisión Educativa llegó a llevarse buena parte de lo que se gastaba en aquella reforma" → Lindo-Fuentes (01_canales.md, media): agregarlo.
- "Se habló de él fuera del país" → sin fila propia. Lindo-Fuentes es un estudio extranjero; está bien como recuerdo, pero anotarlo.
- "en Alicante, contra la Argentina campeona del mundo" → Argentina ganó el Mundial de 1978: es correcto.

## Fuentes nuevas usadas en esta revisión
- Diario El Mundo, "Fallece Chilango, el último gran comediante salvadoreño de su generación" (2025): https://diario.elmundo.sv/escena/fallece-chilango-el-ultimo-gran-comediante-salvadoreno-de-su-generacion
- RAE, "bolsón" (1.b, El Salvador, Guatemala y Honduras: mochila escolar): https://dle.rae.es/?w=bols%C3%B3n
- Diario El Mundo, "Hace medio siglo ocurrió la masacre estudiantil de la UES" (2025): https://diario.elmundo.sv/nacionales/hace-medio-siglo-ocurrio-la-masacre-estudiantil-de-la-ues
- Diario El Mundo, fallecimiento de Miguel Elías Miguel (productos de Mike Mike: "mochilas, carteras, bolsos, cartapacios, maletas, maletines"): https://diario.elmundo.sv/economia/fallece-el-empresario-miguel-elias-miguel-fundador-de-mike-mike
- "Cartapacio = cuaderno" en El Salvador: es uso común, pero **no se encontró una fuente escrita** en esta búsqueda. Confirmarlo con el socio.
