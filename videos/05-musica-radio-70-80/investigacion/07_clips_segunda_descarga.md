# 07 — Revisión de clips de la SEGUNDA DESCARGA (m01, m01b, m01c, m04, m07, m17, m17b, m23, r09)
Revisado el 14/12/2026 con las hojas de contacto, cuadros sueltos a resolución completa (ffmpeg) y análisis de audio con ffmpeg y numpy:
nivel cada 0,5–1 s, espectrogramas, silencios, comparación de envolventes entre clips, tempo y notas dominantes.
**Límite:** no hay transcripción de estos clips (no están en `medios/.../archivo/esc_*.escucha.json`) y en esta máquina no hay
Whisper ni detector de voz. Por eso los puntos de "entra la voz", "entran los metales" o "grito" son **estimados desde el espectrograma
(±2 s)** y no puedo confirmar de oído qué canción suena. Antes de fijar un [SUENA], Simon tiene que escuchar el tramo o hay que
pedir un `escuchar` de estos clips. Lo que se lee en pantalla está copiado textual de los cuadros.

---

## Las tres versiones de "La Bala" (m01, m01b, m01c): conclusión primero
**Ninguna de las tres es, con seguridad, la grabación original de 1970–71.**
- **m01b y m01c son LA MISMA grabación.** Sus envolventes de audio coinciden casi exactas (correlación 0,92, desfase 0,05 s) y las dos
  duran ~8 min 37 s de música continua (0,5–517 s). Solo cambia la imagen.
- Esa grabación **parece posterior a los 70**: sonido de banda completa hasta ~20 kHz, muy denso y brillante, tempo fijo de ~108 BPM
  durante 8,6 minutos seguidos (una versión extendida o una "mezcla", no un sencillo de ~3 min). La portada que trae m01b es de un disco de
  aniversario: "**30 años**" (ver abajo). Por eso la tomo como **regrabación o versión extendida posterior** (probablemente de cerca de
  1990 o después). No puedo darle un año: las fuentes no coinciden en la fundación de la orquesta (1958, 1960 o 1976, ver 02).
- **m01 es una presentación EN VIVO en TV** en una premiación de los años 2000 (ver abajo): tampoco es el original.
- La grabación original documentada es el sencillo de 1971 (Raff EPR-602, México, "Recorded by Dicesa") y el LP de Dicesa DIC/S-1023 (02_musica_salvadorena.md).
  **Recomendación:** para el [SUENA] de "La Bala", buscar un clip de ese vinilo (ej. "Hermanos Flores La Bala LP Dicesa" o "La Fiesta con La Bala")
  y bajarlo con `lista.txt`. Si no aparece, usar m01b diciendo en el guion solo "La Bala" (sin decir "la grabación de 1971").

### m01_la_bala — 640×480, 450 s (TV grabada en VHS/DVD, con franjas negras)
**Qué se ve:** una premiación de TV hispana de EE. UU.
- 0–8 s: público en un auditorio grande.
- 9–29 s: el presentador **Mauricio Zeilic** (sale el rótulo "MAURICIO ZEILIC" a ~10 s) frente a una pantalla que dice "el Prem… / Latin Mu…"
  (cortado; no se lee el nombre completo del premio).
- 30–82 s: presentación animada "LA ORQUESTA DE LOS HERMANOS FLORES GIGANTE DE LA MUSICA" y un montaje rápido de videoclips de los 90
  (músicos con trajes mostaza a ~56 s, cantante mujer a ~50 s, bailarines, playas, fuegos). Con efectos y fundidos: no sirve como archivo.
- 82–420 s: la orquesta tocando en el escenario, todos con **traje blanco y corbata negra**, una cantante de negro al centro, fondo azul en abanico;
  muchos planos del público bailando (gente con ropa de los 2000: gorra de los Yankees, cadenas).
- ~420–450 s: un integrante de smoking recibe una **estatuilla** y habla al micrófono.
**Agregados:** franjas negras arriba y abajo (la imagen útil está más o menos entre y=76 y y=400 de 480): `recorte` ≈ 16 % arriba y 17 % abajo.
Calidad baja (640×480 recomprimido, colores lavados).
**Qué se oye:** presentador hablando (~9–29 s), música del montaje (~31–80 s), la orquesta en vivo (~82–420 s, ~103 BPM, centro tonal en La/Mi:
es otra tonalidad que m01b), discurso al final. Audio con corte de banda en ~12–13 kHz (copia de TV).
**Fecha real:** **no es de los 70 ni de los 80.** Por Mauricio Zeilic, la escenografía y la ropa del público, es de fines de los 90 o los 2000.
No pude ver el año ni el nombre exacto del premio. El título "La Bala" no lo puedo confirmar de oído.
**Tramos útiles:** ninguno para este video. **Veredicto: NO USAR** (época equivocada; el público lo notaría).

### m01b_la_bala_oficial — 1080×1080 (cuadrado), 519 s, imagen fija
**Qué se ve:** una sola portada fija todo el video: foto de grupo de unas 25 personas con trajes rosados (una mujer sentada en un sillón de mimbre
al centro y un hombre de smoking negro a su lado), fondo de cielo naranja. Textual: arriba "**Orquesta Internacional**", el logo "**30 años**"
(un "30" con espiral y la palabra "años" en cursiva), abajo en rojo "**Hermanos Flores**". Ropa y peinados de fines de los 80 o comienzos de los 90.
No muestra año, sello ni número de catálogo.
**Qué se oye:** la grabación de estudio de ~8 min 37 s (0,5–517 s), sin silencios, buena calidad. En el espectrograma:
- música desde **0,5 s**;
- de ~1,5 a 6 s y de ~29 a 33 s se ven glissandos descendentes (pueden ser metales o voces; no se distingue sin escuchar);
- de **~13,5 a 17 s, 18,5 a 21 s y 22 a 25,5 s** hay bloques de acordes sostenidos en 400 Hz–4 kHz, típicos de una sección de metales.
  **Mi mejor estimación de la intro de metales reconocible: 13,5–21 s**, pero **hay que confirmarlo de oído** (escuchar 0–35 s).
- Cambios de sección visibles en ~175, 200, 270, 440 y 485 s.
**Tramos útiles:** (a) la portada como foto fija (tipo F, un cuadro de 10 s); al ser cuadrada, a pantalla completa 16:9 se corta arriba y abajo
(se perdería "Orquesta Internacional" o "Hermanos Flores"): mejor **con marco**, o recortar solo la foto del grupo. (b) [SUENA] provisorio: 13,5–21 s.
**Fecha real:** la portada dice "30 años": es un disco de aniversario, no de 1970–71. Que el audio sea de ese mismo disco no está probado
(lo subió un usuario), pero el sonido también apunta a una grabación posterior.
**Veredicto: USABLE** (portada real de un disco de la orquesta, sin agregados; el audio sirve como "La Bala", pero sin decir que es la de 1971).

### m01c_la_bala_audio — 1920×1080, 6 fps, 525 s, imagen fija
**Qué se ve:** una bandera de El Salvador gastada (escudo al centro), botón "Suscríbete" con cursor, texto "Descarga DISPONIBLE" y, arriba a la derecha,
"uploaded in HD @ TunesToTube.com". Material moderno.
**Qué se oye:** **la misma grabación que m01b** (misma duración y envolvente). Silencio desde 517 s.
**Veredicto: NO USAR la imagen.** El audio es un duplicado de m01b: usar m01b.

---

## m04_hnos_flores_en_vivo_2 — 1920×1080 (imagen 4:3 con franjas a los lados), 1305 s (21:45)
**Qué se ve:** un programa de TV grabado en un estudio con público en gradas. La orquesta completa (unos 12–15 músicos) con **trajes grises cruzados**
y corbata, tres o cuatro cantantes al frente y una **cantante con vestido negro con moños de colores** y el pelo con mucho volumen. Escenografía de
paneles en punta con luces rosas, amarillas y violetas. Calidad de cinta de TV (VHS/U-matic) bastante buena, colores vivos.
- Hay planos generales, primeros planos de cantantes, saxos, trompetas y trombones, tecladista, y **planos del público** (familias, niños,
  camisetas y peinados de época).
- A ~950 s (15:50) aparece abajo a la derecha un rótulo "**Hnos. Flores EN VIVO**" (puede ser del programa original o del que lo subió).
**Agregados:** marca de agua "**MEMORIAS MUSICALES SV503**" en letras celestes, casi siempre en el tercio inferior derecho, **pero cambia de lugar**
y a veces aparece en el centro: no se puede sacar con un recorte. Según las reglas del canal la marca de agua no importa.
Las franjas negras: la imagen útil es `crop=1420:1076:254:2` (x 254–1674). Para llenar 16:9 hay que recortar ~12 % arriba y abajo de la imagen 4:3;
la marca queda visible en muchos planos.
**No hay logo de canal de TV.**
**Fecha real:** sin fecha en pantalla. Por la ropa (sacos grises cruzados con hombreras, cortes "mullet", peinados altos con permanente) y por la
escenografía, parece de **fines de los 80 o primeros 90** (yo diría cerca de 1990–93). **No es de los 70.** Si se usa, decirlo como "la orquesta en la
televisión" sin dar año, o "a comienzos de los 90".
**Qué se oye:** cinco números seguidos, con cortes en ~186–192 s, ~491–496 s, ~742–746 s y ~1007–1010 s:
1. 0–186 s (cantante hombre con bigote) · 2. 192–491 s (otro cantante) · 3. 496–742 s · 4. 746–1007 s (canta la mujer, 13:20–14:50) · 5. 1010–1304 s.
Buen audio en vivo. No puedo decir qué canciones son sin escucharlas.
**Tramos útiles (a) imagen a pantalla completa** (±5 s, la hoja es de 1 cuadro cada 10 s; revisar el corte exacto):
- Plano general de la orquesta: 0–15 s, 60–68 s, 140–178 s, 600–645 s, 1050–1060 s, 1080–1130 s.
- Metales: saxos 18–25 s y 1160–1165 s; trompetas/trombones 368–375 s, 558–565 s, 728–735 s, 998–1004 s.
- **Público de época** (lo más valioso para el tema "salir a bailar"): 208–214 s, 438–444 s, 478–502 s, 768–772 s, 1038–1055 s.
- Cantante mujer en primer plano: 800–815 s, 860–890 s.
**(b) [SUENA]:** se puede, pero recién después de escuchar y saber qué tema es. Los arranques de canción limpios son 192 s, 496 s, 746 s y 1010 s.
**Veredicto: FUERTE para imagen** (video real de la orquesta tocando, muchos planos limpios a pantalla completa), con la condición de no presentarlo
como de los 70: es de fines de los 80 o comienzos de los 90.

---

## m07_carbonero_pancho_lara — 320×240, 182 s (VHS)
**Qué se ve:** un concierto en un teatro grabado en VHS, de muy baja resolución.
- 0–7 s y 64–70 s: escenario completo, con un "**50**" hecho de globos y un corazón de globos arriba (parece un aniversario de 50 años de algo; no dice de qué).
- 8–176 s: dos o tres hombres mayores (de unos 60 o 70 años) con **smoking y moño**: uno canta, otro toca la guitarra; primeros planos de la guitarra,
  de las caras y del cantante caminando. Fondos amarillo y violeta.
- 180 s: el escenario con luces azules.
**Qué se oye:** aplausos y público de 0 a ~7 s, la canción en vivo de ~7 a ~176 s, aplausos al final (~176–182 s). Audio de cinta, corte en ~12 kHz.
**Fecha real:** **no es una grabación antigua de Pancho Lara.** Es un video VHS de un concierto (por la calidad, de los 80 o los 90). No hay ningún rótulo
que diga quiénes son; no puedo confirmar que alguno sea Pancho Lara (1900–1989) ni que la canción sea "El carbonero" sin escucharla. No hay que decir
en el guion que es él.
**Tramos útiles:** ninguno seguro. Si Simon confirma de oído que es "El carbonero", un [SUENA] de 3–8 s desde la entrada de la voz serviría, con
la imagen **con marco** (320×240 no aguanta pantalla completa).
**Veredicto: NO USAR** (resolución mínima, intérpretes sin identificar, no es de la época del tema). Para "El carbonero" es mejor la marimba de 1939
o la versión de Hermanos Flores de 1982 (02).

---

## m17_vikings_y_en_cambio_tu — 1920×1080, 60 fps, 156 s
**Qué se ve:** una foto fija en tono sepia de una casa de campo con corredor y jardín (no se sabe dónde es; parece una foto actual virada a sepia),
con **letras de karaoke** grandes en el centro ("Y en cambio tú", "Que me has dado a mí", "Todo aquello que no basta", "A un amor como el nuestro"…)
y la firma "[Detodos Lyrics]" abajo. 4–10 s: título "Y En Cambio Tu - Los Vikings de Usulutan". 152–156 s: placa negra con el mismo título.
**Qué se oye:** la canción de estudio, de ~3 a ~152 s, buena calidad (corte en ~15,5 kHz, típico de una copia digital de un disco). Por las letras en
pantalla, la voz canta "Y en cambio tú / que me has dado a mí" de **~12 a ~20 s**, y el estribillo vuelve a ~64–72 s y ~120–128 s. Hay un "tu-ru-ru-ru"
a ~84–94 s.
**Fecha real:** la imagen no es de época. El audio coincide con la pista 2 del CD de m17b (misma duración, envolventes parecidas, correlación 0,62).
Ojo con la atribución: el 02 marca un **conflicto** (la tesis UES atribuye "Y en cambio tú" a Hielo Ardiente; Wikipedia y Discogs a Los Vikings, LP
"La Inmensidad", Dicesa, 1968).
**Tramos útiles:** (a) imagen: ninguna. (b) **[SUENA] 11,5–19,5 s** ("Y en cambio tú, que me has dado a mí"), a confirmar de oído; alternativa 119,5–127,5 s.
**Veredicto: USABLE solo el audio** (para un [SUENA]); la imagen NO (karaoke y foto sin relación).

## m17b_vikings_vol1 — 854×480, 360 s, imagen fija
**Qué se ve:** una foto fija de la **contratapa de un CD** con el disco al lado, sobre un fondo rojo borroso con collage de fotos en blanco y negro de
músicos (se leen los nombres "TITO", "WILLIE", "LEONARDO" y arriba una palabra en dorado que no se lee bien; no se sabe de qué grupo es).
**Textual de la contratapa** (lo legible):
1. Tu Crees En Mi · 2. Y En Cambio Tu · 3. La Inmensidad · 4. Melodia Para Ti · 5. Historia De Un Amor · 6. La Primera Cosa Bella · 7. Cien Mujeres ·
8. Te Pido Que Te Quedes · 9. Ojos Azules · 10. Pienso · 11. Que Puedo Hacer · 12. Si Alguno Pregunta Por Ti · 13. Dame Una Lagrima Para Llorar ·
14. Fuera De Atención (dudoso) · 15. El Cumbanchero (dudoso) · 16. Regresa A Mi · 17. Es Tan Facil Querer · 18. Se Hundio El Barco (dudoso) ·
19. Camino Al Amor (Solo Por Las Calles) · 20. Que Hago Sin Ti · 21. Toda Es Mia La Ciudad · 22. Comenzaba Asi · 23. Algo Que No Pensé ·
24. Fuimos Felices Los Dos · 25. A Quien.
Abajo hay un texto chico que casi no se lee ("…Salvador S.A.", "…ible law.") y un código de barras ("…22701-01562…", se lee solo en parte).
Al lado, una foto en blanco y negro de dos muchachos acostados en el pasto.
**El disco** dice "**Vikings VOL. 1**" sobre una foto del grupo, y está impreso en un **CD-R marca "maxell"**: es una copia casera o una reedición no oficial,
no el LP original.
**Qué se oye:** pistas del CD: 1 (0–145 s), 2 (147–296 s; coincide con m17, "Y en cambio tú") y el comienzo de la 3 (299–360 s). Calidad digital buena.
**Fecha real:** la foto es de un CD (de los 90 o 2000), no de los 70. Que la pista 1 es "Tú crees en mí" lo da la contratapa; coincide con el LP de 1968 del 02.
**Tramos útiles:** (a) un cuadro fijo de la contratapa solo si hace falta mostrar la lista de canciones, **con marco** (la foto es chica y está sobre un collage).
(b) Audio: el mismo de m17; usar m17.
**Veredicto: NO USAR la imagen** (es un CD-R copiado, no material de época); el audio duplica m17.

---

## m23_recordando_grupos_70s — 640×480, 824 s
**Qué se ve:** **no trae ni una foto ni un video de época.** Es un montaje de "**RADIO EPOCAS DE ORO**" ("el Tornillo Loco de El Salvador",
"la voz del amor de el salvador"): logos animados de Blingee, fotos de un señor con lentes, un gato bailando, fotos de una modelo ("Claudia Sandoval
salvadoreña"), un estéreo de carro, una pupusería de noche en Los Planes de Renderos, fotos actuales de San Salvador, del puente fronterizo, de comida
(pupusas, tostadas, sopa, pan dulce) y paisajes (volcanes, Coatepeque, pinos). Todo moderno, con letreros encima.
**Grupos que nombra en pantalla** (placas de texto, segundo de inicio–fin):
- 0–16 s: "AHORA SE QUE ME QUIERES — **Fiebre Amarilla** De El Salvador"
- 179–192 s: "AZUCAR PARA MI DULCE — **Los Christians** de Santa Ana"
- 325–341 s: "BULE BULE — **Luis Lopez y su Grupo Raices**"
- 509–525 s: "CAMELIA — **Luis Lopez y su Grupo Raices**"
- 643–652 s: "COMO UN LOCO — **Los Apaches** De Usulutan"
- 819–824 s: "DIOS LES BENDIGA"
**Qué se oye:** las cinco canciones, una detrás de la otra (los cambios coinciden con las placas). Puede haber voces de locutor de esa radio por
internet encima: no lo pude confirmar sin transcripción.
**Fecha real:** el título dice "70s", pero las canciones no traen año en pantalla. Fiebre Amarilla y Los Apaches sí están documentados en los 70 (02);
Los Christians y Luis López y su Grupo Raíces no están en nuestra investigación: no ponerles año.
**Tramos útiles:** (a) imagen: ninguno. (b) como pista para buscar las grabaciones originales de esos grupos.
**Veredicto: NO USAR** (imagen 100 % moderna y llena de agregados; solo sirve como lista de nombres para investigar).

---

## r09_neto_gol_de_kl — 1920×1080, 237 s (celular, hoy)
**Qué se ve:** una entrevista actual, grabada con celular, a un señor mayor con gorra azul, lentes oscuros y camisa celeste, junto a un muro en un
lugar con gente (al fondo se ve un bus rojo y un evento). 0–2 s: textos "LA VOZ OFICIAL GOOOOOL DE KL" (rojo, arriba) y "A... Continuación".
Desde ~60 s, "Dale like" abajo a la izquierda. 220–237 s: placa final "GRACIAS POR MIRAR / SUBSCRIBE / mira este".
**No hay ninguna foto de época de la cabina ni de la radio:** todo el video es la cara del señor hablando.
**Qué se oye:** el señor hablando todo el tiempo (audio claro de celular). Hay **dos gritos sostenidos** (una vocal larga con tono fijo, como un "Gooool"):
- **9,6–14,9 s** y
- **171,1–176,0 s**.
Son gritos **de él, hoy, en la entrevista**, no el audio original de la radio. No pude confirmar las palabras (puede ser "¡Gol de KL!").
**Fecha real:** el título lo presenta como "la voz oficial" del Gol de KL, pero el 01 dice que el grito grabado lo hizo **Francisco Brizuela Flores** (El Mundo, 2026)
y que Neto Aparicio fue narrador de YSKL (1971–1986). No sé quién es este señor (no lo dice en pantalla) y el "A… Continuación" indica que es la segunda parte de
otra entrevista. **No decir en el guion que este es "el grito original" ni ponerle nombre sin confirmarlo.**
**Tramos útiles:** (a) imagen: no (es material actual). (b) Un [SUENA] de 9,6–14,9 s o 171,1–176,0 s solo si se presenta honestamente como "un narrador de la KL
lo repite hoy", y después de escuchar qué dice. Para el [SUENA] del programa, es mejor r05 (spot de 1982) o r06.
**Veredicto: NO USAR como archivo de época.** Como mucho, USABLE el grito de hoy si se confirma quién es.

---

## Tabla resumen
| Clip | Qué es de verdad | Época real | Imagen (a) | [SUENA] (b) | Veredicto |
|---|---|---|---|---|---|
| m01_la_bala | Hnos. Flores en vivo en una premiación de TV de EE. UU. (Mauricio Zeilic), trajes blancos | fines de los 90 / 2000s | — | — | NO USAR |
| m01b_la_bala_oficial | Portada fija "Orquesta Internacional – 30 años – Hermanos Flores" + "La Bala" de estudio, 8:37 | disco de aniversario, posterior a los 70 | portada como F, con marco | 13,5–21 s (metales, a confirmar de oído) | USABLE |
| m01c_la_bala_audio | Bandera + "Suscríbete"; mismo audio que m01b | moderno | — | (duplicado de m01b) | NO USAR |
| m04_hnos_flores_en_vivo_2 | Programa de TV en estudio, la orquesta con trajes grises y público; marca "MEMORIAS MUSICALES SV503" | fines de los 80 / primeros 90 (sin fecha en pantalla) | 0–15, 140–178, 600–645, 1080–1130 s; público 208–214, 478–502, 1038–1055 s | arranques en 192, 496, 746, 1010 s (falta escuchar) | FUERTE (imagen), sin decir "70" |
| m07_carbonero_pancho_lara | Concierto VHS 320×240, señores de smoking con guitarra, "50" de globos | 80s/90s; no es Pancho Lara confirmado | — | — | NO USAR |
| m17_vikings_y_en_cambio_tu | Karaoke sobre foto sepia; audio de estudio | audio: disco (LP de 1968 según 02); imagen moderna | — | 11,5–19,5 s (a confirmar) | USABLE (solo audio) |
| m17b_vikings_vol1 | Contratapa de CD-R "Vikings VOL. 1" (25 temas) | CD de los 90/2000 | solo con marco, si hace falta | (duplica m17) | NO USAR |
| m23_recordando_grupos_70s | Montaje de "Radio Épocas de Oro" con fotos actuales; nombra Fiebre Amarilla, Los Christians, Luis López y su Grupo Raíces, Los Apaches | moderno | — | — | NO USAR (sirve como pista) |
| r09_neto_gol_de_kl | Entrevista de celular a un señor "la voz oficial Gol de KL" | hoy | — | grito de hoy 9,6–14,9 s / 171,1–176,0 s | NO USAR como archivo |

**Pendientes para Simon:** escuchar m01b 0–35 s (dónde entran los metales) y m17 10–20 s; buscar el vinilo original de "La Bala" (Dicesa / Raff 1971)
para el [SUENA]; si se usa m04, decir "a comienzos de los 90" o no dar año.
