# Producción técnica de un video (repo memorias-guanacas)

Todo sale del código del repo y de los pedidos reales del video 04 (`videos/04-television-70-80/`). Leé también su `CLAUDE.md`.

## 1. Repo, rama `medios` y dónde queda cada cosa

- Repo privado `simongarcia624-web/memorias-guanacas`. Agregalo con `add_repo` (owner `simongarcia624-web`, repo `memorias-guanacas`, access `push`) y clonalo liviano:
  `git clone --depth 1 https://github.com/simongarcia624-web/memorias-guanacas`
- Los medios van en la rama `medios`, carpeta `<id>/`. **Nunca la clones entera**:
  ```
  git clone --depth 1 --filter=blob:none --sparse --branch medios <url> medios
  cd medios && git sparse-checkout set <id>/voz      # o <id>/imagenes, <id>/archivo, <id>/render
  ```
  `medios/` está en `.gitignore` de main. Los procesos usan `RAIZ/medios/<id>/` (`comun.medios`).
- Resultados: `voz/<sec>_t<k>.wav`, `.palabras.json`, `<sec>.informe.json`; `imagenes/<nombre>.jpg`; `archivo/<nombre>.mp4|.jpg`, `fuentes.json`, `<clip>.escucha.json`; `animadas/<img>.mp4`; `render/plan.json`, `audio.flac`, `palabras.json`, `subtitulos.srt`, `vista_previa.mp4` (480p), `hoja_NN.jpg`; `registro_<Workflow>.log` (uno por proceso).
- El video final (`final.mp4`) y `subtitulos.srt` se publican como **Release** (prerelease, etiqueta `<id>-AAAAMMDD-HHMM`): `gh release download <tag> -R simongarcia624-web/memorias-guanacas`.

## 2. Pedidos (copiados de `pedidos/hechos/`)

Se crea `pedidos/<tipo>-<algo>.json` en `main` y se hace push. El workflow del mismo nombre corre, sube lo generado a `medios` y mueve el pedido a `pedidos/hechos/`. El nombre del archivo tiene que ser nuevo (si ya existe en `hechos/`, usá otro sufijo: `tv7080b`, `tv7080c`…).

```json
{"tipo":"voz","video":"04-television-70-80","tomas":3}
```
Opcional `"secciones":[...]`. Lee `texto_voz` (o `texto`) y `video.json → voz.nombre`. Nunca pisa una toma que ya existe: para rehacer, borrá los `.wav` en `medios` antes o pedí más tomas.

```json
{"tipo":"revisar","video":"04-television-70-80","secciones":["00_intro_b","11_tele_b","10_mundial","06_teleclase"]}
```
Para ir rápido, agregá `"tomas":[1,2,3,4,5,6]`: usa **una máquina por toma** (24 tomas en ~4 min, video 10). Cada pedido nuevo corre aparte, sin cola.

```json
{"tipo":"imagenes","video":"04-television-70-80"}
{"tipo":"imagenes","video":"04-television-70-80","rehacer":["g_familia_mundial","g_pizarra"]}
{"tipo":"imagenes","video":"04-television-70-80","nombres":["mini_tele_sola"],"extra":[{"nombre":"mini_tele_sola","tipo":"E","prompt":"Un televisor antiguo ... SIN letras, SIN logos, SIN números."}]}
```
Genera las tomas C/E/H con `prompt` (prefijo de `motor/estilo.py` + prompt). Salta las que existen salvo `rehacer`. `extra` sirve para miniaturas. Modelos: `gemini-3.1-flash-image` → `gemini-3-pro-image`, 16:9, 2K.

```json
{"tipo":"archivo","video":"04-television-70-80","fotos":[{"nombre":"p06_m82_plantel","url":"https://cdn-pro.elsalvador.com/...jpg"}],
 "clips":[{"nombre":"metrocentro87","url":"https://www.youtube.com/watch?v=4os21y50IZk","desde":"0:20","hasta":"0:40"}]}
```
Fotos: anda bien con URLs directas de diarios. Clips: usa yt-dlp y **los guarda sin audio** (`-an`); ver sección 4.

```json
{"tipo":"escuchar","video":"04-television-70-80","clips":["c2_jingle","kola84","gol_zapata"]}
```
Transcribe el audio original de clips de `archivo/` → `<clip>.escucha.json` (`palabras` con tiempos + `volumen` RMS cada 0,5 s). Sirve para elegir `desde`/`dur` de los [SUENA].

```json
{"tipo":"animar","video":"<id>","nombres":["..."],"segundos":6}
```
(Formato del código `herramientas/animar.py`; todavía no hay pedido real.) Anima con Veo las tomas con `"animar": true` (`prompt_animacion` opcional), 4 en paralelo, límite 100 min.

```json
{"tipo":"render","video":"04-television-70-80","partes":20}
```
Prueba de 1 minuto (secciones de `video.json["prueba"]`, en `medios/<id>/prueba/`, Release `<id>-prueba-<fecha>` con `prueba.mp4`):
```json
{"tipo":"render","video":"04-television-70-80","prueba":true,"partes":8}
```
Jobs: `armar` (baja **toda** la carpeta del video y arma la línea de tiempo) → `parte` ×N en paralelo → `unir` (vista previa, hojas, Release).

## 3. `video.json`

```json
{"id":"04-television-70-80","titulo":"...","voz":{"nombre":"Iapetus"},"secciones":[...]}
```
`voz` admite también `tempo` (def. 1.06), `pausa_max` (0.55), `estilo` (si falta usa `motor/voz_estilo.txt`), `modelo`, `idioma`. Las secciones van en orden de aparición (intro, #11 … #1, cierre).

**Sección**: `id`, `numero` (sin él no hay placa), `titulo`, `texto` (guion bien escrito: de acá salen los subtítulos), `texto_voz` (opcional: lo que lee la voz, con pronunciaciones, p. ej. "Esérski", "la Te Ce Ese"), `placa_img` (fondo de la placa: si existe `archivo/<placa_img>.jpg` usa la foto real, si no `imagenes/`), `tomas`, `sonidos`. Las secciones numeradas empiezan el texto con "Número once: cuando llegó la tele." y la placa dura hasta que termina ese título hablado (+0,8 s).

**Toma**:
- `frase`: palabras de la voz donde arranca (la primera toma lleva `null`).
- `tipo`: `C`/`E`/`H` generadas (`img` + `prompt`), `F` foto de archivo (`img` = `archivo/<img>.jpg`), `A` clip (`clip` = `archivo/<clip>.mp4`).
- `mov` (no-clips): `push`, `pull`, `izq`, `der`, `baja`, `sube`, `gira`, `lento` (def.); se pueden pisar `z`, `c0`, `c1`, `rot`. Zoom máx. 1.4. Tomas >10,5 s se parten en planos de detalle (`detalle: [cx,cy]`); <1,3 s se unen a la anterior.
- Clips: `desde` (segundo de inicio), `recorte` [x0,y0,x1,y1] en fracciones (saca logos/textos agregados), `cy` (0 arriba–1 abajo, altura del encuadre), `marco: true` (dentro de un marco sobre fondo oscuro), `caja` (recuadro fijo de la imagen), `rotulo` ("Canal 6, 1973"). Las barras negras grabadas se recortan solas. Si el clip es más corto que la toma, se reproduce más lento.
- `animar`, `prompt_animacion`.

Ejemplo real: `{"tipo":"A","clip":"c2_aro","recorte":[0.145,0,0.845,0.79],"cy":0.3,"desde":1.5,"frase":"nació el Canal 2"}`

**Sonido [SUENA]** (en `sonidos`):
```json
{"despues":"el sabor","tras":"y cerraba con una frase","que":"final del comercial de 1984","clip":"kola84","desde":50.4,"dur":9.4,"marco":true,"rotulo":"Comercial de Kolashanpan, 1984"}
{"al_inicio":true,"clip":"c2_jingle","desde":22.3,"dur":6.0,"recorte":[0.145,0,0.855,0.79],"cy":0.3,"rotulo":"Canal 2, años 80"}
{"despues":"esos cuatro que sigue con nosotros.","clip":"ji_cancion","desde":15.9,"dur":6.2,"video":"ji_ninos","video_desde":0.0,"rotulo":"Jardín Infantil, Canal 2"}
```
Cómo funciona (`motor/armado.py`): busca `tras` (opcional, para ubicarse), después el final de la oración que contiene `despues`; corta la voz ahí y mete un silencio de `dur + 0,7 s` (0,35 antes y después). En ese hueco suena el audio del clip desde `desde` durante `dur`, igualado al volumen de la voz × `10^(ganancia_db/20)`, con fundidos. Se ve ese clip (o `video` desde `video_desde`, para usar otra imagen con ese sonido) a pantalla completa con `rotulo/recorte/cy/marco/caja`. Las tomas que pisan el hueco se cortan; si una toma lo atraviesa, se parte y el clip vuelve a `desde`. Restos de <1 s que deja el corte se eliminan. `al_inicio` pone el sonido antes de la primera palabra. `que` es solo una nota. **El audio sale del `.mp4` de `archivo/`: el clip tiene que tener audio** (los de yt-dlp no lo tienen).

**`voz_elegida.json`**: `{"00_intro_b":{"toma":2},"11_tele_b":{"toma":1},...}`; acepta `"recorte":"<frase>"` para empezar la voz desde esa frase.

## 4. Material de archivo (método que funcionó)

- yt-dlp desde la nube está bloqueado por YouTube. **No intentes saltear el control antibots ni usar cookies del usuario.**
- Los clips se bajan **en la PC de Simon con un doble clic**. En `C:\Users\NoxiePC\Descargas\Memorias Guanacas\Sistema\descargas\` están `yt-dlp.exe` y `ffmpeg.exe` (oficiales, huella SHA-256 verificada), `bajar.ps1` y `BAJAR_CLIPS.bat` (copia de los scripts en `herramientas/descargas/` del repo).
  1. Escribí `Sistema\descargas\lista.txt` con `device_commit_files` (antes `device_stage_files` para obtener `expectedMtimeMs`). Formato, en UTF-8:
     ```
     carpeta=C:\Users\NoxiePC\Descargas\Memorias Guanacas\Archivo\<Tema>
     # nombre | enlace | desde | hasta   (m:ss; vacíos = video entero)
     c2_jingle | https://www.youtube.com/watch?v=... | 0:20 | 0:35
     ```
     Pedí tramos con 2–3 s de margen a cada lado; bajar solo tramos ahorra mucho tiempo. Sirve para YouTube, Facebook y TikTok.
  2. Pedile a Simon que haga doble clic en `BAJAR_CLIPS.bat` (actualiza yt-dlp solo; saltea los que ya existen; al final dice cuáles fallaron).
  3. Listá la carpeta con `device_list_dir` y subí los clips con `device_stage_files` (≤400 MB por archivo). Revisá cada uno (duración, audio, cuadro) antes de usarlo.
  - Probado el 13/12/2026: un tramo de 10 s de YouTube bajó bien (h264 + aac).
  - Si Simon ya bajó videos enteros a mano a `Archivo\<tema>`, también sirven: volvé a listar la carpeta antes de decir cuántos hay.
- Con ffmpeg se cortan los segmentos **con audio** a `medios/<id>/archivo/<nombre>.mp4` (`-ss <desde> -to <hasta> -c:v libx264 -crf 18 -c:a aac`), se anotan en `fuentes.json` y se suben a `medios` (ver sección 6).
- Marcas de agua no importan; si tapan algo, `ffmpeg -vf delogo=x:y:w:h` o `recorte` en la toma.
- Clips que arrancan en negro o con una placa: usar `desde`.
- Fotos de diarios: pedido `archivo` con `fotos` (funciona desde la nube).

## 5. Verificación antes de renderizar

1. **Anclas**: cada `frase`, `tras` y `despues` tiene que existir en el `.palabras.json` de la toma elegida (tolera acentos y una palabra distinta cada tres). Whisper escribe los números como dígitos ("1956", "11"): **anclas sin números**. Si `texto_voz` cambia una palabra ("Esérski", "Te Ce Ese"), no anclar en ella. Probalo armando localmente: `from motor.armado import armar` con la carpeta de medios; un ancla mala tira `ValueError: No encontré la frase de anclaje`.
2. **Voz**: en `<sec>.informe.json` elegir la toma sin palabras salteadas ni agregadas → `voz_elegida.json`.
3. **Hojas de contacto** de imágenes, fotos y clips (cuadros en el `desde` de cada toma): platos y casas correctos, sin texto inventado, sin bordes, sin negro, recortes bien puestos.
4. **Render local parcial** (la prueba de ~1 min y cualquier tramo dudoso):
   ```python
   import sys, json; sys.path.insert(0, "herramientas")
   from motor.armado import armar; from motor.render import render
   plan, audio, total, pal = armar(v, elegida, "medios/<id>")
   render(plan, "medios/<id>", "prueba.mp4", total, desde=0, hasta=60)
   ```
   Dejá el tamaño por defecto (1920×1080): rótulos y marcos están en píxeles fijos y a menor tamaño se ven distintos.
   Mezclá el audio (`motor.armado.guardar_audio`) y revisá a pantalla y con sonido: cortes tras los SUENA, placas, rótulos, bordes.
5. Recién ahí, el pedido `render` completo.

## 6. Errores que pasaron y su arreglo

- **Push a `medios` que choca** (varios procesos a la vez): `herramientas/ci/medios_subir.sh` hace commit, `fetch` + `rebase -X theirs` (o merge) y reintenta 6 veces; cada workflow escribe su propio `registro_<Workflow>.log` para no chocar en el mismo archivo. Para subir a mano, usá la misma lógica.
- **No uses `git stash` en `medios`**: borró cambios. Commit directo.
- **`escuchar` fallaba** al pasarle la ruta del WAV a Whisper (PyAV): se le pasa el array numpy ya decodificado.
- **`audio.wav` >100 MB** no entra en GitHub: `armar_video.py` lo guarda en FLAC y borra el WAV.
- **El render fallaba en `armar`** porque bajaba solo una subcarpeta: tiene que bajar **toda** la carpeta del video (necesita `archivo/` para los sonidos).
- **Cuadros negros** al continuar un clip pasado su fin: el clip se estira si es corto y, al partirse por un SUENA, vuelve a `desde`; además revisar que `desde` + duración entren en el clip.
- **Parpadeos tras un SUENA**: restos de tomas de <1 s; ya se eliminan en `armado.py`.
- **Placa corta**: ahora dura hasta el final del título hablado.
- **Subtítulos que se pisaban**: arreglado en `armar_video.py` (cada bloque termina antes del siguiente y se corta en pausas >1 s).
- **Imágenes con texto inventado** (letreros, logos en cámaras): poner "SIN letras, SIN logos, SIN números" en el prompt.
- **El prefijo EPOCA tira todo hacia casas**: los estudios de TV salían cocinas. Empezar el prompt con "ESTA FOTO NO ES DENTRO DE UNA CASA: es…".
- Cambiar `motor/estilo.py` cambia todos los videos: solo con aprobación de Simon.

## 7. Costos y límites

- Google Cloud: solo el crédito de prueba (proyecto `striped-antler-514119-v0`, autenticación por identidad federada en los workflows). Nunca pidas claves en el chat.
- GitHub Actions en repo privado: **2000 min/mes**. Un render de 10 partes son ~11 máquinas por ~20–25 min: gasta mucho. Hacé pruebas parciales locales antes y no relances el render por cambios chicos sin probarlos.
- Puente a la PC: 400 MB por archivo. El final (~2 GB) no pasa: Simon lo baja del Release.

## 8. Tiempos reales (video 04, ~20 min, 13 secciones)

| Paso | Tiempo |
|---|---|
| Voz, 13 secciones × 3 tomas | ~40 min (4 secciones: ~14 min) |
| Revisar voz (Whisper, paralelo) | ~15–17 min |
| Imágenes, ~47 | ~8 min (rehacer 1–4: 1–2 min) |
| Fotos de archivo, ~75 | ~1–2 min |
| Escuchar 21 clips | 2 a ~35 min |
| Render 20 partes (16 min de video) | ~22 min |

Para no tardar 2 horas en la prueba de 1 minuto:
1. Apenas se aprueba el guion, armá `video.json` con `texto`/`texto_voz` y **lanzá la voz primero** (es lo más lento); mientras corre, escribí las tomas.
2. **Todas las imágenes en un solo pedido** (no de a una); las correcciones, juntas en un `rehacer`.
3. Cortá los clips mientras corren voz e imágenes; `escuchar` solo para los clips de SUENA.
4. Lanzá `revisar` en cuanto termina la voz, elegí tomas y validá anclas localmente.
5. Revisá hojas de contacto y hacé la prueba de 1 minuto **con render local**, no con el workflow. El render completo, una vez.

## 9. Lecciones del video 10
- **Palabras cortadas**: pasaba porque el motor cortaba con los tiempos de Whisper. Desde el 21/12/2026 `motor/armado.py` corta solo en silencios medidos en el audio (`silencios()`). Para los [SUENA], elegir `desde`/`dur` midiendo la energía cada 50 ms y ponerlos en la pausa, no en el tiempo de Whisper.
- **Primera frase con mal acento**: la voz arranca en frío. En `texto_voz` va antes una frase de calentamiento y en `voz_elegida.json` se pone `"recorte":"<primera frase real>"`.
- **Tomas que se saltean texto**: comparar los segundos entre tomas (`informe.json`); una mucho más corta se comió un pedazo.
- La grabación con OBS puede empezar con un anuncio de YouTube: mirar los primeros segundos de cada clip.
