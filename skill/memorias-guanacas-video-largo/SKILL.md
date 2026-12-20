---
name: "memorias-guanacas-video-largo"
description: "Produce de punta a punta un video largo (~20 min, 16:9) del canal Memorias Guanacas (nostalgia de El Salvador): análisis previo, investigación verificada, guion, voz, archivo real, render en GitHub, revisión, miniaturas y publicación."
---

# Memorias Guanacas: videos largos

Este es el método con el que se hizo "EL SALVADOR: así era la televisión de los 70 y 80" (video 04), el que mejor arrancó del canal. Seguilo entero: cada paso existe porque algo salió mal sin él.

Hablale siempre en español (Simon es argentino, usa voseo; el público es salvadoreño). Sé eficiente: cada ida y vuelta le gasta el uso. Nunca le mandes nada con errores visuales. Hablá antes de hacer algo grande y no te apures: la calidad gana.

**Uso de tokens (lección del video 05, se quejó con razón):** pocos agentes, mensajes cortos y nada de narrar cada informe que llega. Cuando un paso depende de Simon (el `.bat`, escuchar un audio, aprobar), **pará y esperalo**: no sigas lanzando trabajo ni des por hecho que terminó. Lo que le digas importante (por ejemplo "ya borré X") va en el mensaje final o con `SendUserMessage`, no en texto entre herramientas, que no le llega.

## El público (manda en todas las decisiones)
Más de 55 años, **81 % mira en el televisor**, 48 % desde Estados Unidos y 40 % desde El Salvador, la mitad con subtítulos. Lo vivieron: corrigen cualquier dato. Consecuencias: letras grandes, rótulos legibles a 3 m, narración clara, cero relleno, cero datos inventados.

## Reglas del canal (no se negocian)
- Videos largos de **~20 min** (lo que dé el contenido real). **No hacemos Shorts.** "Parte 2" solo si el video anterior anduvo muy bien y hay ~10 comentarios pidiendo lo que faltó; va al final del título y el video se entiende solo.
- **Precisión ante todo** (más del 70 % del valor): cada dato concreto con fuente revisable; lo no verificable no va, o va como recuerdo general ("en muchas casas…").
- Lista numerada de #N a #1, intro gancho de 25–30 s, cada punto abre con el anuncio hablado ("Número diez: …") sobre la placa.
- Narración 60 %, imagen 40 %. Tono de alguien que cuenta una historia que vivió: nada de frases artificiales de suspenso ("no vas a creer", "lo que pasó después…").
- **Sin música ni efectos.** Sí **momentos de sonido original** [SUENA] (jingle, presentador, cortina, gol): el narrador calla 3–8 s y suena el clip. Usarlos cuando el recuerdo también es sonoro, 1 o 2 por punto.
- **Al menos 40 % de archivo real** (el 04 tuvo ~75 %), a pantalla completa. Marcas de agua no importan. Imágenes generadas solo para lo que no existe en archivo.
- Voz Gemini TTS `gemini-2.5-pro-tts`, **Iapetus**, acento salvadoreño (`motor/voz_estilo.txt`).
- Cámara rígida: sin paralaje, sin desenfoque agregado, zoom ≤ 1.4, sin temblor.
- **$0 de bolsillo**: solo el crédito de prueba de Google Cloud. Nunca pedir claves en el chat. Nunca Higgsfield. No usar la sesión ni las cookies de YouTube del usuario para descargar, ni saltear controles antibots.
- Título que **empieza con "EL SALVADOR:"** y miniatura con **la bandera** (ver `references/revision-y-publicacion.md`).

## Dónde está todo
- Repo **público** `simongarcia624-web/memorias-guanacas` (agregar con `add_repo`, access push; clonar con `--depth 1`). Su `CLAUDE.md` tiene las reglas vigentes: leelo primero, gana sobre esta skill si difieren.
  - Es público desde el video 06 porque en privado se acabaron los ~2.000 min/mes gratis de Actions (todos los procesos fallaban con *"recent account payments have failed or your spending limit needs to be increased"*). En público los minutos son gratis e ilimitados; las claves siguen ocultas en *secrets*. Si un proceso falla al instante sin log, mirá primero las anotaciones del job (`gh api .../check-runs/<job>/annotations`) y decíselo a Simon: **nunca armes un sistema paralelo para hacer el video en su PC** (otra sesión lo hizo, falló y le desordenó la carpeta).
  - Si encontrás cambios de otra sesión en `motor/` o `herramientas/` que no se probaron en un render completo, volvé a la última versión que funcionó (la del último video entregado) y preguntá antes de usar los nuevos.
- Copia de referencia de esta skill en el repo: `skill/memorias-guanacas-video-largo/` (fecha en `skill/VERSION`). Si la tuya es distinta, avisá y seguí la del repo; si cambiás la skill, actualizá esa copia.
- Medios en la rama `medios` (clon sparse por video). Video final y `subtitulos.srt` en los Releases.
- Carpeta `Memorias Guanacas` conectada a Claude en la PC de quien trabaja (la ruta cambia en cada PC: usá la real, también en `carpeta=` de `lista.txt`), con `Videos\`, `Investigacion\`, `Archivo\<tema>\` (clips) y `Sistema\`.

## Flujo (en este orden)
Marcá cada etapa en la lista de tareas. Entre corchetes, el archivo con el detalle.

1. **Análisis previo y elección del tema** [`references/estrategia.md`]. YouTube Studio, competidor, comentarios, nicho. Proponé 2–3 temas con por qué y cuánto archivo real hay. Simon decide.
2. **Investigación verificada** [`references/investigacion-y-guion.md`]. Carpeta `videos/<id>/investigacion/` por áreas, dato → fuente → confianza. Agentes: como dice "Agentes en paralelo" (máximo 2). Listá también **lo que más nombra la gente** (comentarios, grupos, notas de diarios).
3. **Lista de archivo real**: enlaces de YouTube/Facebook con fecha y canal verificados y tramos útiles. Escribí `Sistema\descargas\lista.txt`. Los de **YouTube** los graba `GRABAR_CLIPS.bat` (OBS abierto con el servidor WebSocket sin autenticación; usa el reproductor `docs/reproductor.html` publicado en GitHub Pages, sin subtítulos y en negro al terminar), porque desde diciembre de 2026 YouTube le pide iniciar sesión a yt-dlp en la PC de Simon; **poné siempre `desde` y `hasta`**. Los de Facebook, TikTok y archive.org siguen con `BAJAR_CLIPS.bat`. Todo queda en `Archivo\<tema>\` (con una foto de control por clip en `_control\`). Volvé a listar la carpeta antes de decir cuántos hay. **Una sola tanda bien pensada** (con alternativas para los que suelen fallar) en vez de tres pasadas; y esperá su "listo".
   - Desconfiá de la fecha del título: en el 05 varios "en vivo" y "jingles antiguos" eran de los 90 o 2000 (Siempre en Domingo 1994, consola con CD y pantalla de Windows, entrevistas con celular). Mirá cuadros antes de dar un clip por "de época".
   - **Cada clip de la lista tiene que pasar tres filtros, y los verificás vos mirando cuadros (capturas con el navegador integrado), nunca solo por título o descripción**:
     1. **Es de la época del video**: filmado o fotografiado en esos años. Un video actual sobre un objeto viejo **no** es archivo (en el 07 entraron una nota de 2013 sobre zapatos ADOC, un artesano dibujando un bolsón hoy, un tutorial de capirucho y una selfie cantando: Simon los descartó todos). Tampoco sirven fotos viejas **animadas con IA** ni reuniones actuales de exalumnos.
     2. **Muestra lo que dice la narración** en ese momento, no algo "del tema" en general.
     3. **Se ve bien a pantalla completa**: sin pantallas congeladas, carteles grandes ni subtítulos pegados (o anotá el `recorte`).
   - Si para un objeto o momento no hay archivo de época, va una **imagen generada de época** (tipo E), no un video actual. El 40 % de archivo real nunca justifica relleno: mejor menos clips y todos buenos.
   - Los agentes no pueden ver YouTube: la lista de archivo la arma y la verifica el principal. Si la investigación trae candidatos marcados "Actual", se descartan.
   - Para ubicar letra y voces dentro de un clip largo (por ejemplo, en qué segundo empieza "La Bala" en un LP de 34 min): pedido `escuchar` con `"modelo": "small"` sobre una copia liviana `esc_<clip>.mp4` (160 px, audio mono). En esta sesión no hay Whisper local (huggingface está bloqueado).
4. **Guion** con [SUENA] y revisión de datos frase por frase (`guion_datos.md`). Antes de cerrar la lista: mostrá TODO lo que encontró la investigación y justificá cada exclusión (en el 04 faltaron "Variedades del 6" y "Las Puntadas de Aniceto" y lo comentaron). No hay número fijo de puntos. **Simon aprueba el guion.**
5. **Prueba de ~1 min** (intro + un punto) con voz, archivo e imágenes reales → Simon aprueba. Lanzá la voz de todo apenas se aprueba el guion, en paralelo con lo demás, para no tardar. Si después pide un ajuste puntual, corregilo y pasá directo al video entero: **no le mandes otra prueba** salvo que la pida.
   - **La intro es donde más público se pierde** (Simon la rechazó en el 06 por arrancar con un dato y un índice): 0–3 s un momento que todos vivieron ("Tomá un colón. Andá a la tienda…"), 3–8 s el contraste que sorprende, 8–18 s qué trae el video y por qué creerle en una frase, y al final un pago concreto para el que está o tuvo familia en Estados Unidos. Nada de "hoy vamos a…". En la intro ninguna imagen queda quieta más de 2–3 s: intercalá archivo real entre las imágenes generadas.
6. **Producción completa** [`references/produccion.md`]: voz → revisar con Whisper → elegir tomas; cortes de archivo; imágenes en un solo pedido; `video.json`; chequeo de anclas; render parcial local de los tramos dudosos; render completo en GitHub.
   - Anclas (`frase`, `despues`): sin números ni palabras que cambian con `texto_voz` (Whisper escribe cifras: "En mil novecientos" no ancla nunca).
   - **Antes del render, chequeo automático de los [SUENA]**: compará `desde`/`dur` de cada sonido con las palabras del `.escucha.json` del clip y corregí los cortes que muerden una palabra al empezar o al terminar (en el 05 hubo 10: "la preferida en el *hogar*", "sí *señor*"…). Es un script de pocas líneas, sin agentes.
   - Fotos con pie de foto impreso: recortarlas (`fNNc.jpg`) antes de usarlas; un `z` no alcanza porque las tomas largas se parten en detalles.
   - Portadas cuadradas: como clip quieto con fondo (`v_fNN.mp4`), no como F (se recortan). Audio sin imagen útil: `video` = un `v_` de foto real.
   - En medios solo entran archivos < 100 MB: cortá tramos, no subas el clip entero. **Todo clip que use `video.json` tiene que estar en medios**: en el 06 los recortes `n_*` vivían solo en la PC y se perdieron al limpiar (hubo que volver a cortarlos de los originales de `Archivo\<tema>`). Para el push a medios usá un clon nuevo `--no-checkout` + `sparse-checkout --no-cone '/<id>/archivo/<archivo>'` + `git add --sparse`.
   - **Chequeo de anclas antes del render** (en el 06 el primer render falló por esto): un script que recorra cada sección con `anclar()` y `fin_frase()` de `motor/armado.py` sobre las `.palabras.json` de la toma elegida. Si el texto tiene la cifra ("En 1988"), el ancla con cifra funciona; lo que falla son números escritos en letras ("a diez centavos", "De los setenta"). Después de tocar `video.json`, el render solo se dispara con un **pedido nuevo** (`render-<algo>b.json`).
   - Elegir voz: un script que puntúe las 3 tomas ignorando diferencias de números y acentos. Si ninguna sale limpia, pedí 3 más solo de esas secciones (`{"tipo":"voz","secciones":[...],"tomas":6}` + `revisar` con las mismas secciones).
   - **Prueba de 1 min en local**: filtrar `v['secciones']` a la intro y un punto, `armar()` + `render()` + ffmpeg con el audio (un minuto tarda ~2 min acá). El render del video entero, siempre en GitHub.
   - Carteles de precio: la toma acepta `"precio": ["1 colón", "10 huevos · San Salvador, 1972"]` (cartel grande arriba a la izquierda, ya en el motor).
   - Un [SUENA] de audio sin imagen útil necesita `video`: que lo que se ve coincida con lo que suena (en el 06 la radio hablaba de Pepsi y el clip mostraba tapitas de Coca-Cola: se cambió por una imagen genérica). A los comerciales resubidos por canales, `recorte` `[0.16,0.12,0.84,0.88]` para sacar logos y botones de suscripción.
7. **Revisión del render** [`references/revision-y-publicacion.md`]: la hacés vos con las hojas de contacto (`hoja_*.jpg`) + el chequeo de cortes de [SUENA]. Buscá sobre todo anacronismos en el archivo (pantallas, CD, celulares), imágenes generadas que no muestran lo que dice la narración y rótulos sobre la persona equivocada. Arreglá y renderizá de nuevo en GitHub. Agentes solo si Simon los pide.
8. **Empaque**: título, descripción con capítulos (sacalos de `medios/<id>/render/plan.json` y `palabras.json`), **comentario fijado** (una pregunta concreta que haga comentar + invitación a suscribirse y activar la campanita "para no perderte los próximos recuerdos"), subtítulos, 2–3 miniaturas. Copiá todo a `Videos\<nn> - <tema>\` en la PC. El `final.mp4` pesa más de 400 MB y no pasa por el puente: dejá un `BAJAR_VIDEO.bat` que lo baja con `curl -L` desde el Release (el repo es público) y avisá que se puede borrar después. Con la PC apagada, dejá todo listo y esperá a que diga "pasalo".
   - **Miniatura**: el diseño depende del tema, no hay un formato obligatorio. Lo fijo: tipografía gruesa blanca y amarilla, recuadros rojos, bandera (`herramientas/bandera_sv.png`) arriba a la derecha y **la esquina de abajo a la derecha libre** (ahí YouTube pone la duración). Ejemplos que funcionaron: en el 05, collage de tapas de discos en abanico + el objeto principal grande con luz cálida; en el 06, comparación 1972 vs 1988 con la pregunta arriba y dos escenas con el mismo encuadre. Si usás imágenes generadas, cada escena es **una sola imagen**, nunca parches (fondos pintados o desenfocados a mano se notan "tipo PicsArt"); para objetos, tipo `C` con "bodegón, sin personas, fondo liso", porque con tipo `E` el prefijo de época mete familias y casas.
9. **Publicación y difusión**: programado ~1 h después de subir (procesado HD), tarde/noche de El Salvador; responder comentarios; enlace en grupos de Facebook salvadoreños (2–3 por día); "Probar y comparar" recién a los 3–4 días.
10. **Después**: anotá en `videos/<id>/pedidos_publico.md` las correcciones y los pedidos de los comentarios (insumo del próximo tema y de una posible parte 2).

## Agentes en paralelo: lo mínimo (cada agente gasta el uso de Simon)
En el 05 se lanzaron ~20 agentes y Simon se quedó sin uso. Regla: **por defecto, cero agentes**; hacé vos la investigación con búsquedas y lecturas puntuales. La calidad no baja: lo que se recorta es lo repetido. Agentes solo donde rinden, y así:
1. **Máximo 2 agentes en todo el video**: uno de investigación (paso 2, el frente más pesado de fuentes escritas: diarios, PDFs, libros) y uno de verificación del guion (paso 4, datos frase por frase contra las fuentes; es el que más vale: en el 05 encontró 6 errores reales). La lectura "como el público" la hacés vos.
2. **Modelo más barato**: lanzalos con `model: "sonnet"`. Solo el principal razona con el modelo grande.
3. **Encargo cerrado y corto**: un solo archivo `contexto_<tema>.md` con lo justo (tema, reglas de precisión, qué buscar, dónde escribir) y un límite de salida: "escribí la tabla dato → fuente → confianza en `investigacion/NN_<tema>.md`, máximo 120 filas, y respondé solo con 5 líneas de resumen".
4. **No leas sus archivos enteros en tu contexto**: leé el resumen y buscá con `grep` lo que necesitás.
5. **Sin agentes** para: análisis de mercado y archivo audiovisual (lo buscás y lo verificás vos con el navegador integrado), clips, imágenes, render, miniaturas y revisión (hojas de contacto + scripts).
6. Si un paso parece pedir más agentes, preguntale a Simon antes, diciendo cuántos y para qué. Cuando lleguen los informes, un solo mensaje al final con lo que se corrigió.

## Entregas a Simon
- Antes de producir: el guion para aprobar. Después: la prueba de 1 min. Al final: vista previa, miniaturas y el enlace al Release.
- **El video final llega en UN solo archivo, siempre** (Simon: "no tiene que volver a pasar"). Se renderiza en GitHub: las partes viajan por un Release temporal `tmp-<run>` que se borra solo (no por el almacenamiento de Actions, que tiene 0,5 GB y se llenó en el 04) y `render_parte.py` usa `maxrate 12000k`, así 20 min quedan en ~1,7 GB (límite de un archivo del Release: 2 GB). Desde esta sesión no se pueden crear Releases: no renderices el final en local ni lo partas en pedazos con un `.bat` para unir.
- Cada entrega, revisada antes por vos con hojas de contacto. Si algo tiene un error visual, no se manda.
- Mensajes cortos: qué cambió, qué tiene que hacer él y la siguiente decisión.