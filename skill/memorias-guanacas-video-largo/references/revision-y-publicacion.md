# Revisión, empaque y publicación

Público: mayoría de 55+, 81 % en el televisor, 48 % en EE. UU., 40 % en El Salvador, la mitad con subtítulos.
Todo se juzga pensando en una persona de 60 años frente a la tele, a tres metros.

## 1. Revisión "swarm" antes de entregar

El primer render del video 04 se revisó con **4 agentes en paralelo**, cada uno con su informe en `videos/<id>/`:
- **Imagen A y B** (`revision_final_A.md`, `_B.md`): el video partido en dos mitades; 1 cuadro por segundo con la hora,
  cuadros a resolución completa ante la duda, luminancia para buscar negros.
- **Ritmo y audio** (`revision_final_ritmo.md`): `plan.json`, `audio.flac`, `palabras.json`, `subtitulos.srt`.
- **Empaque YouTube** (`revision_final_youtube.md`): primeros 30 s, orden de puntos, título, miniatura, descripción.
- **Precisión de datos**: frase por frase contra `investigacion.md` (CLAUDE.md, punto 1). Todo rótulo o dato en pantalla
  sin fuente se marca (ej.: rótulo "Canal 12" sobre un logo que no lo era).

Cada hallazgo lleva hora, toma de `plan.json` (índice y clave), qué está mal y el arreglo concreto (`desde`, `recorte`,
regenerar, borrar). Prioridad: **GRAVE** (un salvadoreño de 60 lo comenta seguro) · MEDIO · MENOR. Al final,
"Revisado y sin problemas", para no volver a mirarlo.

### Checklist (errores reales del video 04)

**Imagen que no coincide con lo narrado**
- [ ] Se nombra una marca o persona y se ve otra (Mike Mike → lonas Marysa; ADOC → Gillette; Diana Verónica Ramos → dos hombres).
- [ ] Equipo, logo o lema equivocado (Hungría al hablar de Argentina; logo de ATELCAP al nombrar el Canal 4).
- [ ] Hechos mezclados (terremoto del 86 sobre el toque de queda del 89).
- [ ] Se nombra algo que nunca se ve (baterías, loncheras, payasos) o el archivo bajado es otro.

**Imágenes generadas**
- [ ] Anacronismos: celular, controles remotos modernos.
- [ ] Texto inventado o al revés, personas cortadas por el borde.
- [ ] Escenas inapropiadas o fuera de tono (un soldado con lanzacohetes, violencia, chozas).
- [ ] Imagen generada donde la voz promete "imágenes reales" (en la intro no va ninguna).

**Clips de archivo**
- [ ] Marcas de usuario tapando ("FOOTY Legend", globo de colores, "4 de Dic.", "elsalvador.com"): `recorte` o cambiar tramo.
- [ ] Franjas negras del original, placas cortadas, cabezas cortadas por el recorte.
- [ ] Fallas de cinta VHS, fundidos a negro del comercial, destellos de otro anuncio al inicio (corregir `desde`).
- [ ] Clips en marco chico que podían ir a pantalla completa.

**Ritmo y montaje**
- [ ] Cuadros negros (0,27 s ya se ve como parpadeo).
- [ ] Micro-tomas de menos de 0,5 s tras un [SUENA]: triple fundido turbio. Borrarlas o absorberlas.
- [ ] Tomas demasiado largas: quietas de más de 8 s o la misma imagen en tomas seguidas (g_candela, 15,5 s).
- [ ] Misma imagen generada más de 2 veces por punto; algún punto con menos de 40 % de archivo real.
- [ ] Placas cortas: deben durar hasta el fin del título hablado + 1 s (mínimo 4 s).
- [ ] Rótulos chicos para TV: mínimo ~4,5 % del alto, sin serifa semigruesa, blancos con sombra o caja.
- [ ] Puntos a más de ~175 palabras por minuto: sumar un [SUENA] para dar respiro.

**Audio**
- [ ] Silencios de más de 1,5 s (c12_logo tenía 3 s de cero digital).
- [ ] Picos: un [SUENA] no debe pasar ~2 LU sobre la voz (había uno a +5,3).
- [ ] Clip que entra seco o se corta antes que la imagen: pausa de 0,25 s y fundido de entrada.

**Subtítulos**
- [ ] Solapados (se pisaban 235 de 401). `armar_video.py` ya corta cada bloque 0,05 s antes del siguiente; comprobarlo igual.
- [ ] Bloques adelantados por una palabra mal alineada dentro de un [SUENA]; nombres partidos ("Willie / Maldonado").

### Controles técnicos (sobre `final.mp4`, no la vista previa)
```bash
ffmpeg -i final.mp4 -vf blackdetect=d=0.1:pix_th=0.10 -an -f null - 2>&1 | grep black_start
ffmpeg -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12   # −14 LUFS; true peak ≤ −1 dBTP
```
- La vista previa AAC llegó a +2,2 dBTP con el FLAC en −1,4: medir lo que se sube. `unir.py` limita el pico de muestra
  (`alimiter=limit=0.84`); si el true peak pasa de −1 dBTP, limitar a −2 antes de codificar.
- Hojas de contacto: `unir.py` deja `hoja_*.jpg` (1 cuadro cada 5 s); para imagen, sacar 1 por segundo con la hora.
- Solapamiento del .srt (tiene que imprimir `[]`):
```python
import re; t=lambda s:sum(float(x)*m for x,m in zip(s.replace(',','.').split(':'),(3600,60,1)))
b=re.findall(r'(\S+) --> (\S+)',open('subtitulos.srt',encoding='utf-8').read())
print([i+1 for i in range(len(b)-1) if t(b[i][1])>t(b[i+1][0])])
```

## 2. Miniaturas

Análisis del nicho: nuestro video de 57K usaba foto real + "EL SALVADOR DE LOS 80" + "¿LO VIVISTE?"; el competidor usa
blanco y negro + amarillo; un canal de Bogotá de 205K usaba una familia frente a la tele con el logo del canal en pantalla.

**Fórmula:** televisor u objeto de época **generado** que muestra un **cuadro REAL** de archivo.
- Texto grande a la **izquierda**: línea blanca, año en **amarillo gigante** ("70 Y 80") y etiqueta roja **"¿TE ACORDÁS?"**.
- Objeto a la **derecha**.
- Bandera (`herramientas/bandera_sv.png`) en círculo con borde blanco **arriba a la derecha**.
- **Esquina inferior derecha libre** (ahí va la duración).
- Fuente **Anton**: npm `@fontsource/anton` trae woff/woff2; convertir a TTF (p. ej. fontTools) y ponerla en la carpeta `F`.
- Probar a tamaño estampilla (~240 px de ancho): si el año y la etiqueta no se leen, agrandar o quitar texto.

**`herramientas/miniatura.py`** (se importa desde un script corto):
- `BASES`: bases generadas (`sola` = televisor, `fam` = familia de espaldas). `quad` = 4 esquinas de la pantalla en
  píxeles de la imagen original (arriba-izq, arriba-der, abajo-der, abajo-izq); `rad` = redondeo del tubo;
  `crop` = recorte 16:9 (x, y, ancho).
- Las esquinas se **midieron a mano** sobre la base a resolución completa y se ajustaron dibujando el `quad` encima hasta
  que el cuadro calzó sin bordes. Base nueva = medir de nuevo.
- `cuadro(clip, segundo, recorte)` saca el cuadro real; `pantalla(base, cuadro)` lo pone en la pantalla con viñeta y
  reflejo (1280×720); `sombra_lateral(im, 'izq')` oscurece el lado del texto; `texto()` y `etiqueta()` escriben.
- Ajustar `A` y `B` al video. Cuadros del video final o del clip, nunca de la vista previa de 480p.
- Versión final lista para usar: `preparar_derecha()` (espeja la base para que la tele quede a la derecha) y
  `miniatura(salida, clip, segundo, recorte, arriba=('LA TELE','DE LOS'), grande='70 Y 80', etiqueta_txt='¿TE ACORDÁS?')`,
  que agrega texto a la izquierda y bandera arriba a la derecha. Fuente: `motor/fuentes/Anton.ttf`. Correr desde la raíz del repo.
- Para otro tema, cambiar el objeto de época (generar una base nueva con la pantalla o superficie en gris plano y "SIN letras")
  y medir de nuevo el `quad`.

**Lección del video 10:** Simon rechazó tres miniaturas armadas con cuadros del video + texto ("muy malas"): gente de espaldas,
recorte de diario, cuadro borroso de un comercial. No reciclar tomas: generar **escenas propias para miniatura** (`extra` en
`pedidos/imagenes-*.json`) con caras de frente y emoción u objetos grandes, un lado oscuro y liso para el texto y colores
fuertes. Ejemplo: `videos/10-ricos-70-80/miniaturas.py`.

## 3. Título, descripción y subtítulos

- **Título:** empieza con **"EL SALVADOR:"** (en el celular se corta). Ej.: *"EL SALVADOR: así era la televisión de los
  70 y 80"*. Hasta ~60 caracteres y nada que el video no cumpla.
- **Descripción:** primera línea con palabras clave (tema, años, canales, nombres que la gente busca y que **están en el
  video**); después recuerdos, aviso de datos verificados y créditos del archivo.
- **Capítulos** desde el plan del render final (inicio de cada placa), empezando en 00:00. Si cambia algo, se recalculan.
- **Comentario fijado** con pregunta: "¿Qué programa no te perdías por nada en tu casa? Contanos cuál era, en qué canal
  pasaba y desde dónde nos estás viendo."
- **Subtítulos:** subir el `.srt` corregido; no depender de los automáticos.

## 4. Publicar

- Subir **programado ~1 h antes** de la salida, para que YouTube procese el HD.
- Horario: **tarde/noche de El Salvador (UTC-6)**, que coincide con la noche de EE. UU.
- Responder comentarios durante la **primera hora**.
- **Probar y comparar:** no al lanzar (reparte impresiones con versiones más débiles). A los **3-4 días**, con **2
  versiones fuertes**. Durante la prueba no se tocan título ni miniatura.

## 5. Difusión y comentarios

- **Grupos de Facebook salvadoreños:** texto con pregunta + enlace; **2-3 grupos por día**, variando el texto. Cuenta con
  foto de perfil, unirse antes y participar (si no, parece spam).
- **Comentarios:** responder preguntando ("¿en qué canal lo veías?"); son fuente de correcciones e ideas.
- Anotar los pedidos (programas que faltaron). **"Parte 2"** solo si el video anduvo muy bien y hay **~10 pedidos o
  más**; "parte 2" al **final** del título y el video se entiende solo.
- **No prometer** nada no verificado ("sí, era en Canal 4", "eso lo sacamos"): agradecer y decir que lo vamos a investigar.
