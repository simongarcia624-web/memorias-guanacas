# Video 04: revisión final para YouTube

Revisión del 12/12/2026 sobre `vista_previa.mp4` (480p, 16:49), `subtitulos.srt`, `plan.json`, `guion.md` y `youtube.md`.
Público: mayoría de 55+, 81 % en televisor, mitad con subtítulos. Referencia del canal: "El Salvador de los 80" retuvo
76 % a los 30 s y 42 % de duración media. Lo que sigue sobre retención son **estimaciones mías**, no datos de YouTube Studio.

Prioridad: 🔴 antes de publicar · 🟡 conviene · ⚪ opcional.

---

## 1. Los primeros 30 segundos

### Qué se ve y qué se oye (medido con `plan.json` y cuadros cada 1 s)

| Tiempo | Imagen | Audio |
|---|---|---|
| 0:00–0:01 | Logo animado de TCS | Arranca la voz: "Hubo un tiempo en que la televisión… duraba apenas dos horas por noche" |
| 0:01–0:05 | Rucks y Canuto riendo, después un señor de lentes (clip `c2_familias1`, rótulo "Canal 2, años 80") | "…Y la familia se juntaba frente a un solo aparato…" |
| 0:05–0:10 | **Imagen generada**: sala con familia frente al televisor | |
| 0:10–0:12 | Foto ByN de la teleclase, chica y con barras negras | "Después vinieron las teleclases, los colores…" |
| 0:12–0:14 | Gol de Zapata (**2 s**) | "…la goleada que nadie olvida…" |
| 0:14–0:15 | Niños de Jardín Infantil (**1,5 s**) | "…los payasos de los domingos…" |
| 0:15–0:18 | Willie Maldonado en Fin de Semana | "…y los sábados con Willie Maldonado." |
| 0:18–0:23 | Logo azul en 3D, rótulo **"Canal 12"** (**5,4 s**, la toma más larga) | "Hoy vamos a recordar once momentos…" |
| 0:23–0:26 | Escenario de Miss Universo, movido | "Con imágenes reales de aquellos años." |
| 0:26–0:32 | [SUENA] jingle de Canal 2 sobre **el mismo clip de Rucks y Canuto del segundo 1** | jingle original |
| 0:32–0:34 | Miss Universo otra vez → placa #11 | |

### Diagnóstico
- 🔴 **La primera frase es de 1956**, no de los 70 y 80. Ya lo marcó `investigacion/10_revision_publico.md` y quedó sin cambiar.
  El que hizo clic por "los 70 y 80" escucha primero algo que no vivió como televidente, mientras ve a Rucks (1987). Las épocas quedan mezcladas.
- 🔴 **Imagen generada en el segundo 5**, justo cuando la voz dice "con imágenes reales" (y la descripción también lo promete).
  Es el momento en que el público decide si se queda.
- 🟡 **Lo más reconocible pasa muy rápido** (gol 2 s, Jardín Infantil 1,5 s) y lo más largo es un logo (5,4 s).
- 🟡 **El sonido original llega en el segundo 26.** Para este público, un sonido que reconoce (coro, cortina, voz de Willie)
  engancha más que la narración, y hoy aparece cuando la decisión ya está tomada. Además repite la imagen del segundo 1.
- 🔴 **Rótulo "Canal 12" sobre el logo azul (0:18–0:23): hay que verificarlo.** `c12_presenta` no figura en ningún archivo de
  `investigacion/`, y el logo de Canal 12 que aparece en el punto 4 (11:12, un "12" amarillo sobre azul) es otro.
  Este público lo va a corregir. Si no se confirma, hay que sacar el rótulo o cambiar la toma.
- ⚪ Canuto es lo primero que se ve (por el tema que anota `10_revision_publico.md`, NO decir n.º 15). Conviene abrir con otra cara.

### Intro propuesta (hay que regrabar solo la sección `intro` y volver a renderizar)
Mismos datos que ya tienen fuente en `guion_datos.md`. Sin frases de suspenso.

> **[SUENA 0:00–0:04: coro "Con la magia del color, Canal 6 en El Salvador", clip `c6_1973`, el tramo del coro]**
> Así se presentaba en 1973 el Canal 6, el primer canal a colores del país. Aunque en muchas casas la tele siguió siendo en blanco y negro por años.
> En los setenta y los ochenta, la tele nos trajo las teleclases, el gol de Zapata en el Mundial del 82, los domingos de Jardín Infantil y los sábados con Willie Maldonado.
> Estos son once recuerdos de la televisión salvadoreña de aquellos años, con grabaciones reales de la época.

Imágenes (todas reales, **sin generadas en la intro**): logo de Canal 6 a colores (como en ~2:10) durante el coro y la primera frase →
foto de la teleclase **a pantalla completa** → gol de Zapata y festejo (≥3 s) → Chirajito/Jardín Infantil (≥2,5 s) → Willie (≥3 s) →
logo de TCS o placa #11. Se pasa de 2 s a 3 s por toma reconocible y se saca el logo de 5 s.
Si se prefiere no repetir el coro (vuelve a sonar en el punto 11), la alternativa es abrir con 3–4 s de Willie presentando (clip 21).

---

## 2. Orden de los puntos y dónde es probable que se vayan

Tiempos reales (del `.srt`) y proporción de material de archivo por punto (calculada con `plan.json`):

| Punto | Empieza | Dura | Archivo (A+F) | Riesgo |
|---|---|---|---|---|
| Intro | 0:00 | 0:34 | 85 % | ver arriba |
| #11 Cuando llegó la tele | 0:34 | 1:50 | 47 % | 🔴 alto: casi todo es de 1956–1966 y la mitad son imágenes generadas |
| #10 La teleclase | 2:24 | 1:24 | 24 % (**0 % video**) | 🔴 alto: la misma imagen generada del estudio ByN se repite unas 5 veces (2:32–3:20) y la del cuaderno 3 veces |
| #9 Miss Universo | 3:48 | 1:14 | 87 % | bajo |
| #8 Kolashanpan | 5:03 | 1:49 | 77 % | 🟡 largo; clips en marco chico (5:04–5:30, Kiko 6:24–6:32) y la imagen generada del estudio repetida 3 veces |
| #7 Comerciales | 6:52 | 1:20 | ~100 % | 🟡 son tres minutos seguidos de anuncios con el #8 |
| #6 Mundial 82 | 8:12 | 1:24 | 85 % | bajo |
| #5 Teleprensa | 9:36 | 1:35 | 65 % | medio: tema pesado (guerra, terremoto) con escenas generadas de familia |
| #4 Canal 12 | 11:11 | 1:26 | 100 % | bajo |
| #3 Las mañanas de los niños | 12:37 | 1:18 | 89 % | bajo; el clip de Jardín Infantil está muy azulado |
| #2 Domingo para Todos | 13:56 | 1:00 | 84 % | bajo |
| #1 Willie Maldonado | 14:55 | 1:15 | 83 % | bajo |
| Cierre | 16:10 | 0:39 | 62 % | se van (es normal) |

**Conclusión:** la caída fuerte más probable está en **0:34–3:48**. Son 3 minutos y 14 segundos en los que la promesa del título
(los 70 y 80, con imágenes reales) se posterga: historia de los 50 y 60 y la parte con menos archivo de todo el video.
Del #9 en adelante el video está bien armado, y el #1 (Willie) sostiene la cuenta regresiva.

### Cambios propuestos (de menor a mayor costo)
1. 🔴 **Acortar el #11 a ~1:10** (regrabar una sección): sacar "Para arrancar compraron un transmisor…", "El Canal 2 también lo fundó…
   en 1966…" y "El primer Canal 6 se apagó…". Queda 1956 en una frase → 1965 Canal 2 → **1973 a colores con el coro** → 1986 TCS.
   Que el #11 cuente sobre todo el color y deje de ser el nacimiento de la tele.
2. 🔴 **Intercambiar #10 y #6** (regrabar las dos secciones, porque el número se dice al principio de cada una):
   - El **Mundial 82 pasa a ser el #10** (2:24): 85 % de archivo, el gol de Zapata con su sonido original y lo que la intro promete.
   - La **teleclase pasa a ser el #6** (~8:10): queda entre los comerciales y Teleprensa, y deja de pegarse al bloque de historia.
   - De paso se corta el bloque de tres minutos de anuncios (#8 y #7 siguen juntos, pero ya no detrás del tramo flojo).
3. 🟡 **Teleclase**: no repetir la imagen del estudio más de 2 veces. Hay fotos reales de USAID en el material (`p11_aula_teleclase_usaid_m`):
   usarlas a pantalla completa y con movimiento distinto en cada aparición.
4. 🟡 **Kolashanpan / Kiko**: los clips van a pantalla completa (la regla del canal); el marco chico pierde fuerza en un televisor.
5. 🟡 **Pantalla final**: desde 16:29 (los últimos 20 s), con "El Salvador de los 80" como video sugerido. El cierre ya invita a comentar.

### Otros defectos que se ven en el televisor
- 🔴 **Subtítulos superpuestos**: 235 de 401 bloques terminan unos 0,15 s después de que empieza el siguiente. YouTube muestra los dos a la vez
  y el texto salta (la mitad del público mira con subtítulos). Arreglo: en el `.srt`, terminar cada bloque 0,05 s antes del siguiente.
  También se cortan nombres entre dos bloques ("El / Salvador", "Willie / Maldonado"): conviene no cortar entre palabras que van juntas.
- 🟡 **Rótulos ilegibles en un televisor**: cursiva fina, chica (~2 % del alto), abajo a la izquierda y con poco contraste ("Canal 2, años 80",
  "Domingo para Todos, 1987"). Para gente de 55+ mirando en la tele: al menos ~4,5 % del alto, letra sin serifa semigruesa y con sombra.
- ⚪ Las placas (#10 "La teleclase") se leen, pero el subtítulo de la placa podría ser un 30 % más grande.

---

## 3. Título

**Actual:** "La TELEVISIÓN de El Salvador en los 70 y 80: 11 RECUERDOS que MARCARON una GENERACIÓN" (86 caracteres).
- Bien: las palabras clave ("televisión", "El Salvador", "70 y 80") y la coincidencia con el video de los 70 de El Salvador de Ayer,
  de donde vino el 53 % sugerido del video de los 80.
- Mal: se corta en la pantalla de inicio del televisor y del celular (alrededor de 60 a 70 caracteres visibles). Las mayúsculas salteadas cuestan
  de leer a distancia. "Que marcaron una generación" ocupa un tercio del título y no dice nada concreto.

**Alternativas** (≤ 60 caracteres, una sola palabra en mayúsculas como mucho, nada que el video no cumpla):
1. **Así era la TELEVISIÓN en El Salvador en los años 70 y 80** (56). La recomiendo: es clara, se lee de lejos y es directa con lo que muestra.
2. **La tele salvadoreña de los 70 y 80: Canal 2, 4, 6 y 12** (55). Los números de canal son lo primero que reconoce este público.
3. **Willie Maldonado, Chirajito y la tele de El Salvador de antes** (60). Nombres que la gente busca y reconoce; sirve para probar.

---

## 4. Miniatura (tres conceptos con cuadros reales)

Los cuadros se sacaron de la vista previa para elegirlos. **Para la miniatura final, sacarlos del video del Release** (calidad completa):
`ffmpeg -ss <segundo> -i video_final.mp4 -frames:v 1 base.png` → 1280×720.
Diferencia con el competidor: él usa fotos en **blanco y negro con texto amarillo**. Acá van **color de VHS cálido** y caras de la tele,
con texto **blanco con borde negro grueso** sobre una franja roja oscura. Sin banderas y sin imágenes generadas.

| | Cuadro base | Qué se ve | Texto (máx. 4 palabras) | Composición |
|---|---|---|---|---|
| **A** (principal) | **904 s (15:04)** | Willie Maldonado de traje gris con el micrófono, frente al logo rojo y dorado de Fin de Semana | **LA TELE DE ANTES** | Willie recortado a la derecha, ocupando ~55 % y de pecho para arriba; texto en dos líneas a la izquierda; "70 y 80" chico en la esquina |
| **B** | **904 s + 600 s (10:00) + 533 s (8:53)** | Tres paneles verticales: Willie · set de Teleprensa con su logo y los dos presentadores · foto de la Selecta del 82 | **¿TE ACORDÁS?** | Tres franjas iguales con una línea fina entre ellas y el texto abajo en una franja oscura; cada panel se reconoce por separado aun en un televisor |
| **C** | **600 s (10:00)** | Set de Teleprensa de los 80: escritorio violeta y logo de Canal 2 al centro | **TELE DE LOS 80** | Recorte centrado en el logo y los presentadores; texto arriba |

Por qué funcionarían: en la página de inicio, junto a las miniaturas del competidor (ByN y amarillo), el color del VHS de los 80
y una cara que el público reconoce de inmediato (Willie) se distinguen al toque, y además coinciden con lo que muestra el video.
Recomendación: subir A, B y C a **"Probar y comparar"** de YouTube Studio y dejar que YouTube elija.
Descartados: Kiko con la botella (6:40) porque en baja calidad la etiqueta se confunde con otra marca y el personaje no es de la tele salvadoreña.
Chirajito (12:46) porque la foto tiene la marca de agua de elsalvador.com en el centro y el clip de Jardín Infantil está muy azulado.

---

## 5. Descripción, capítulos y etiquetas

### Primera línea (para búsquedas; reemplaza la pregunta actual)
> La televisión de El Salvador en los años 70 y 80: Canal 2, Canal 4, Canal 6, Canal 12 y TCS, con grabaciones reales de la época.

Segunda línea opcional, con un dato que tiene fuente y es de este año: "En 2026 se cumplen 70 años de la primera transmisión de televisión en El Salvador (septiembre de 1956)."
([El Diario de Hoy, "Y la TV se encendió: a 70 años del nacimiento de la televisión en El Salvador"](https://www.eldiariodehoy.com/arte-y-cultura/y-la-tv-se-encendio-a-70-anos-del-nacimiento-de-la-television-en-el-salvador/92388/2026/)).

### Correcciones
- 🔴 La línea actual, "¿Te acordás de cuando la tele duraba dos horas por noche y se veía en blanco y negro?", repite el error de época de la intro
  (las dos horas son de 1956). Sacarla o pasarla más abajo como "Desde 1956…".
- 🟡 Agregar en el párrafo de los recuerdos los nombres que la gente busca y que **sí están en el video**: Chirajito, Pizarrín, Tío Periquito,
  Daniel Rucks ("el Chele"), Aniceto Porsisoca, el Tío Memo, Pelé Zapata.
- ⚪ Hashtag con tilde: `#TelevisiónSalvadoreña`. Los tres primeros salen arriba del título: dejar `#ElSalvador #Nostalgia #TelevisiónSalvadoreña`.
- Capítulos: **coinciden** con el video (la placa aparece ~1 s antes que la voz). Si se hacen los cambios del punto 2, hay que recalcularlos con el nuevo `.srt`.
  Si se intercambian #10 y #6, renombrar: "#10 El 15 de junio de 1982" y "#6 La teleclase".
- La pregunta para comentar ya está en la descripción; dejarla.

### Etiquetas (sobre la lista actual)
- Agregar: `televisión de El Salvador`, `El Salvador de antes`, `tele salvadoreña antigua`, `Chirajito`, `Pizarrín`, `Daniel Rucks`,
  `Kolashanpan Kiko`, `Teleprensa Canal 2`, `gol Zapata Hungría 1982`.
- Cambiar `Pelé Zapata` por la de arriba. `Canal 2 El Salvador` y `TCS` se quedan.
- Revisar que el total no pase de 500 caracteres (YouTube corta). Las etiquetas pesan poco; lo que importa es el título y la primera línea.

---

## 6. Comentario fijado sugerido

> ¿Qué programa no te perdías por nada en tu casa? Contanos cuál era, en qué canal pasaba y desde dónde nos estás viendo.
> Con lo que nos cuenten armamos los próximos videos.

Es una pregunta concreta y fácil de contestar, invita a nombrar programas que faltaron (hay que leer esas respuestas antes del próximo guion)
y suma el "desde dónde" que sirve para la comunidad de EE. UU. y El Salvador.
Nota: en el cierre del video queda "¿qué era lo primero que buscabas cuando prendías la tele?". `10_revision_publico.md` ya marcó que con tres
o cuatro canales "buscar" suena a control remoto. Si se regraba algo, cambiarlo por "¿qué programa no te perdías por nada?".

---

## Resumen de costo de los cambios
- Solo textos (sin regrabar): título, descripción, etiquetas, miniaturas, comentario fijado, arreglo del `.srt`. **Hacer sí o sí.**
- Regrabar la intro, sacar la imagen generada y verificar el rótulo "Canal 12": 1 sección de voz + render. **Muy recomendado.**
- Acortar el #11 e intercambiar #10 y #6: 3 secciones de voz + render. Es lo que más ayuda a la retención de los primeros minutos.

Fuentes web consultadas: [El Diario de Hoy, 70 años de la televisión (2026)](https://www.eldiariodehoy.com/arte-y-cultura/y-la-tv-se-encendio-a-70-anos-del-nacimiento-de-la-television-en-el-salvador/92388/2026/);
[elsalvador.com, ídolos de la TV de los 70, 80 y 90](https://www.elsalvador.com/fotogalerias/entretenimiento-fotogalerias/willie-maldonado-daniel-rucks-diana-veronica-ramos-presentadores-epoca-de-oro-television-salvadorena/1002915/2022/).
Las búsquedas no devolvieron datos de rendimiento de títulos en YouTube, así que no se usó ninguno.
