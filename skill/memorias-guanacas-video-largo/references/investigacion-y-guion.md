# Investigación y guion (modelo: video 04, "La televisión en El Salvador en los 70 y 80")

El video 04 es el modelo a seguir. El 01 (comidas) es el contraste: frases de suspenso ("el número uno… no lo vas a encontrar en ningún puesto", "Quedate hasta el final"), descripciones genéricas sin fechas ni fuentes y puntos sin el anuncio del número. No repetir eso.

## 1. Investigación por áreas (`videos/<id>/investigacion/`)

Archivos numerados, uno por frente. Cada uno anota su fecha y sus límites (por ejemplo, "X queda SIN CONFIRMAR").

| Archivo | Qué contiene |
|---|---|
| 01–04 | Temas: canales, infantiles, adultos, comerciales. Cada línea es **dato → fuente (enlace) → confianza → nota** |
| 05_archivo | Material real encontrado por búsqueda (URL, plataforma, qué muestra según el título, año, origen) |
| 06_archivo_verificado | Lo mismo, pero abierto uno por uno: duración, canal, fecha que dice el propio video |
| 07_clips_* | Revisión visual de los clips bajados, con hojas de contacto |
| 08_verificacion_* | Verificación por punto, con dos fuentes independientes por dato y la forma exacta de decirlo |
| 09_material_fuera_de_youtube | Fotos de diarios y galerías, con el pie de foto como fuente del año |
| 10_revision_* | Revisión del guion frase por frase, hecha por 4 agentes independientes, más una lectura "como el público" |

Escala de confianza: **alta** = dos fuentes serias que coinciden; **media** = una sola fuente seria; **baja** = blog, foro, título de video o Wikipedia sin cita. Reglas que salieron de la práctica:
- Wikipedia sirve como pista, no como prueba, salvo que cite una referencia.
- Dos notas del mismo grupo (elsalvador.com, eldiariodehoy.com, historico.elsalvador.com) o dos artículos del mismo autor **no cuentan como dos fuentes**.
- Si las fuentes no coinciden en el año, se dice sin fecha ("a fines de los cincuenta llegó el Canal 4").
- Cada archivo 08 termina con una lista **"NO decir"**: qué canal pasó el Mundial, "el noticiero más antiguo" y nada que tome partido en la guerra.

## 2. Verificación frase por frase (`guion_datos.md`)

Una tabla: **punto | lo que dice el guion | respaldo | confianza**, con A = dos fuentes, M = una fuente seria o testimonio directo, C = lo muestra el propio clip de época, R = recuerdo general. Después, los revisores 10 abren cada fuente de nuevo y ponen un veredicto a cada frase: OK, EXAGERADO, SIN FUENTE o ERRÓNEO. Por ejemplo, "algo que nadie había visto en casa" quedó como EXAGERADO y se cambió por "una novedad".

**Lo que no se puede verificar se dice como recuerdo general**, nunca como dato: "en muchas casas…", "muchos recuerdan…", "dicen que…". Los testimonios van atribuidos: "Él mismo contó años después que… 'nadie lo vio'".

La revisión "como el público" también corrige el habla: "soda" y no "gaseosa", "fue hasta 2020" y no "recién en 2020". Cuando la pronunciación no coincide con la grafía, se usa `texto_voz` en `video.json` (Passarella → "Pasarela") para que los subtítulos salgan bien escritos.

## 3. Puntos, orden y largo

- **Cuenta regresiva de #11 a #1.** El #1 es lo más querido (Fin de Semana con Willie Maldonado) y el #2 es Domingo para Todos. En los primeros puntos va material fuerte de archivo, para cumplir lo que promete el título. Por eso, en la revisión de retención, el Mundial 82 pasó al #10 y la teleclase bajó al #6.
- **Intro de 25 a 30 s que arranca con sonido real**: `[SUENA: c2_jingle…]` y después "Así sonaba la televisión salvadoreña en los ochenta." Adelanta 4 o 5 puntos concretos y promete imágenes reales.
- **Uno o dos [SUENA] por punto** cuando el recuerdo también se escucha: un jingle, una coronación, la canción de Jardín Infantil.
- **Largo**: el 04 tuvo 2.438 palabras y duró 16:49 (unas 145 palabras por minuto en total, contando los [SUENA]). **Para unos 20 minutos hacen falta entre 2.800 y 3.000 palabras** de contenido real. Si sobra tiempo, se agregan puntos: el número de puntos no es fijo.
- Cierre: vuelve a la imagen de la intro (la sala, la antena), le habla al que vive lejos y pregunta por lo que faltó.

## 4. Tono

Alguien que cuenta lo que vivió. Los hechos llevan la emoción; no hay frases de suspenso, no se dice "no vas a creer", no se promete "lo que pasó después". Las frases son cortas y en voseo salvadoreño, con "cipotes" y "la Selecta". Cada punto explica el porqué y termina en una imagen de casa. Ejemplos reales:

> "Hungría nos ganó diez a uno. Sigue siendo la única vez en la historia de los Mundiales que un equipo le hizo diez goles a otro. […] El resultado se recuerda. Pero el gol de Zapata se recuerda más."

> "Durante décadas, casi nadie supo quién estaba detrás de esa música. Fue hasta 2020 que se hizo público que la canción era suya."

> "El sábado tenía su hora. Se terminaba de comer, se acomodaban las sillas y la casa entera se quedaba frente al televisor."

## 5. Lecciones del público y regla nueva para cerrar la lista

- En un video anterior, un comentario corrigió dónde estaba Plaza Alegre. El público lo vivió y corrige todo.
- En el 04, los comentarios pidieron **"Variedades del 6"**. Ya estaba en la investigación (`01_canales.md`, línea 75, confianza alta, con Davis Rosales) y quedó afuera por criterio. También pidieron **"Las Puntadas de Aniceto"**: Aniceto entró con "Todo Queda en Familia" (de Canal 12, verificado), pero el canal y el horario de "Las Puntadas" no se pudieron confirmar.

**Regla nueva, antes de cerrar la lista:**
1. Hacer una tabla con **todo** lo que encontró la investigación (programas, personajes, marcas, hechos) y, para cada cosa que queda afuera, escribir por qué (sin fuente, es de otra década, se repite con otro punto…). "No entró" no alcanza como justificación.
2. Buscar **qué es lo más nombrado por la gente**: comentarios de videos (los propios y los de la competencia), notas de diarios y grupos de nostalgia. Lo más repetido **tiene que estar sí o sí**. Si no tiene canal o fecha verificados, entra igual, pero como recuerdo general.
3. Si sobra tiempo para llegar a ~20 min, se suman puntos en vez de alargar los que ya están.

## 6. Clips de archivo

1. **05_archivo**: listar todo lo que aparezca (URL, qué muestra, año, origen). Sirven mucho los canales de preservación, como "ES para TO2", que ponen la fecha de emisión en el título.
2. **06_archivo_verificado**: abrir cada video y anotar su duración y la fecha que da el propio video. Marcar las contradicciones, como un título que dice 19/6/1989 y una descripción que dice "19 de enero".
3. **07_clips_***: con las hojas de contacto (un cuadro cada 4 s), anotar por clip qué se ve, el logo o la fecha de época, los agregados modernos (logo del que lo subió, "SUSCRÍBETE", material actual al final), los **tramos útiles con `desde`/`hasta`** (con un margen de ±2 s) y un veredicto: fuerte, usable o no usar.
4. Verificar que el clip muestre lo que se nombra. El "Comercial ADOC 1987" en realidad mostraba BRACOS, y en el render apareció Gillette mientras se nombraba ADOC.

## 7. Plantilla de `guion.md`

```
# <Título>
Guion vN · [SUENA] = suena el audio original del clip

## Intro
[SUENA: <clip>, desde <s> s, <dur> s]
<gancho con sonido real> <2-3 frases> <adelanto de puntos concretos + "con imágenes reales">

## Número N: <Título>
Número N: <título en minúscula>.
<párrafos cortos; cada dato con su respaldo en guion_datos.md>
[SUENA: <clip>, desde <s> s, <dur> s]
<cierre del punto en una imagen de casa>

## Cierre
<vuelta a la intro> <al que vive lejos> <pregunta: qué faltó, desde dónde nos ve>
```

En `video.json` cada [SUENA] pasa a `sonidos: [{clip, desde, dur, recorte, rotulo}]` de su sección.
