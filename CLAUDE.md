# Memorias Guanacas: sistema de producción de videos

Canal de YouTube de nostalgia de El Salvador. Público real (datos de YouTube Studio): **más de 55 años en su mayoría,
81 % mira en el televisor**, 48 % desde Estados Unidos y 40 % desde El Salvador, la mitad con subtítulos activados.
Este repo tiene todo lo necesario para producir los videos. No usa nada de otros canales.

Hablale siempre en español al usuario (Simon o su socio). Sé eficiente: cada ida y vuelta le gasta el uso.
Nunca entregues nada con errores visuales. Hablá antes de hacer algo grande; trabajá con calma, no apurado.

## 1. Precisión: lo más importante del canal
Más del 70 % del valor de un video depende de que lo que decimos sea exacto. El público lo vivió y corrige todo
(ejemplo real: un comentario corrigió dónde estaba Plaza Alegre).
- Cada dato concreto (nombre, lugar, fecha, precio, marca, programa, canción, persona) tiene que estar respaldado por una
  fuente que se pueda revisar. Se anota en `videos/<id>/investigacion.md`: dato → fuente (enlace) → nivel de confianza.
- Lo que no se pueda verificar con al menos una fuente confiable **no va en el guion**, o va dicho como recuerdo general
  ("en muchas casas…"), nunca como dato.
- Fechas y lugares exactos: si las fuentes no coinciden, se usa la versión mejor respaldada o se evita el detalle.
- Antes de pasar el guion a voz: una revisión de datos aparte, frase por frase, contra `investigacion.md`.
- Los comentarios de videos anteriores son una fuente de correcciones y de ideas: revisarlos antes de cada guion.

## 2. Reglas del canal (no se negocian)
- Solo videos largos, de **unos 20 minutos** por defecto (con contenido real, nunca relleno). **No hacemos Shorts.** Una "parte 2" solo si el video anterior anduvo muy bien y el público la pide
  (unos 10 comentarios o más con lo que faltó); "parte 2" va al final del título y el video se tiene que entender solo.
- No dependemos del competidor (El Salvador de Ayer): hay que ser mejores en precisión, narración e imagen.
- El guion se aprueba antes de producir; después, una prueba de ~1 minuto; después, el resto.
- Formato de lista numerada. Intro gancho de 25 a 30 s. Cada punto empieza con el anuncio hablado
  ("Número diez: los vientos de octubre.") mientras se ve la placa "#10".
- La narración es lo principal (60 %); las imágenes acompañan (40 %). Un punto lleva al otro.
- Las reglas sirven al video: si un formato pide otra cosa, se rompe la regla y se avisa (Simon, 29/12/2026; ej.: el tictac del contador en el video de preguntas).
- Sin música de fondo ni efectos de sonido agregados. Excepción buscada: **momentos de sonido original** de los clips
  (un jingle, la voz de un presentador, una cortina, un gol): el narrador calla y suena el clip, 3–8 s. Usarlos sin
  escatimar cuando el recuerdo también es sonoro (1 o 2 por punto), marcados en el guion con [SUENA: …].
- Voz: Gemini TTS `gemini-2.5-pro-tts`, voz **Iapetus**, acento salvadoreño muy marcado (`motor/voz_estilo.txt`),
  6 % más rápida y pausas de hasta 0,55 s. Mismo narrador y tono en todo el video.
- **Al menos 40 % de material real de archivo** (fotos y videos de la época). Se puede sacar de cualquier lado:
  YouTube, Facebook, TikTok, Instagram, blogs; no importa la marca de agua. Los clips de video se bajan en la PC de Simon
  (la nube está bloqueada por YouTube): Claude escribe `Sistema\descargas\lista.txt` (carpeta= + `nombre | enlace | desde | hasta`)
  y Simon hace doble clic en `BAJAR_CLIPS.bat` (yt-dlp + ffmpeg oficiales; guarda mp4 con audio en `Archivo\<tema>`).
  Fotos sueltas: `pedidos/archivo-*.json`.
  Los clips se muestran **a pantalla completa** siempre que se pueda (marco solo si la imagen es muy chica o tiene
  agregados que no se pueden recortar). Fuera de los momentos [SUENA], los clips van sin su audio.
- Imágenes generadas (el resto): C comida actual, E recreación documental de los 80 (casas humildes pero dignas, nada de
  chozas), H salvadoreños hoy en el extranjero. Prefijos fijos en `motor/estilo.py`. Animadas con Veo cuando suma.
- Cámara: solo movimientos rígidos. Sin paralaje, sin desenfoque agregado, zoom máximo 1.4, sin temblor (forzado en el motor).
- Costo: solo el crédito de prueba de Google Cloud. Nunca pidas claves en el chat.

## Ideas de video
Antes de proponer un tema, leé `ideas/banco.md`: lo que pide Simon, lo hecho y las que esperan. **Cuando pidan ideas, mostrá siempre primero la lista "ELEGIDAS POR SIMON"** (arriba de todo en ese archivo) y recién después otras. **Ningún video está decidido hasta que él diga que se haga:** si abre un chat sin pedir uno concreto, mostrale ideas. Busca ideas que hagan decir
"interesante idea para un video"; el proceso es abierto, sin formato ni origen obligatorio. No conviertas sus comentarios en prohibiciones.
Ninguna idea se descarta. Mostrá pocas y buenas, una recomendada. Si la skill cargada dice otra cosa sobre temas, vale esto.

## 3. Cómo se produce (todo corre en GitHub, en paralelo)
Cada paso es un archivo en `pedidos/` que se sube a `main`; el proceso corre solo y al terminar lo mueve a `pedidos/hechos/`.
Los resultados quedan en la rama `medios`, carpeta `<id>/` (nunca clonar la rama entera: `git clone --depth 1
--filter=blob:none --sparse --branch medios` + `git sparse-checkout set <id>/<carpeta>`).

1. `videos/<id>/video.json`: guion visual (ver `videos/01-12-comidas/` como ejemplo del formato).
   Cada sección: `id`, `numero`, `titulo`, `texto` (lo que dice el narrador), `tomas`. Cada toma: `frase` (desde dónde
   aparece), `tipo` (C/E/H generada, F foto de archivo, A clip de archivo), `img` o `clip`, `mov`, `prompt`,
   y opcionales `animar`, `prompt_animacion`, `desde`, `rotulo` ("San Salvador, 1987"), `recorte`, `marco`.
2. `pedidos/voz-<algo>.json` → `{"tipo":"voz","video":"<id>","tomas":3}` → `medios/<id>/voz/<sec>_t<k>.wav`
3. `pedidos/revisar-<algo>.json` → Whisper por sección en paralelo → `.palabras.json` + `<sec>.informe.json`.
   Elegir por sección la toma sin palabras salteadas ni agregadas → `videos/<id>/voz_elegida.json`.
4. `pedidos/imagenes-<algo>.json` → imágenes de las tomas C/E/H (reintenta solo ante el límite por minuto de Google).
5. `pedidos/archivo-<algo>.json` → clips y fotos reales desde enlaces (`clips`: nombre, url, desde, hasta; `fotos`: nombre, url).
6. `pedidos/animar-<algo>.json` → tomas con `animar: true` animadas con Veo.
7. Revisar todo con hojas de contacto antes de renderizar (platos correctos, casas correctas, sin texto raro, sin bordes).
8. `pedidos/render-<algo>.json` → `{"tipo":"render","video":"<id>","partes":10}` → render en paralelo; deja
   `medios/<id>/render/vista_previa.mp4` + `hoja_*.jpg` para revisar, y publica el video final y `subtitulos.srt` como
   Release del repo (calidad completa, sin límite de tamaño).
   Cada parte baja solo los medios que usa (`herramientas/ci/medios_parte.sh`), no la carpeta entera.
   Videos de preguntas: `motor/quiz.py` + `sonidos` con `cadena` (ver `videos/13-cuanto-te-acordas/tomas.py`).
   **Siempre** dejar en la carpeta del video en la PC un `BAJAR_VIDEO.bat` (curl desde el Release), antes de avisar que está listo; no alcanza con el enlace.
9. Título, descripción con capítulos, etiquetas y miniaturas (`herramientas/miniatura.py`). El título empieza con "El Salvador"
   (o lo dice en las primeras palabras, para que se vea en el celular) y la miniatura lleva el texto a la izquierda, el objeto de época
   (con un cuadro real de archivo) a la derecha y la bandera en un círculo arriba a la derecha (`herramientas/bandera_sv.png`).

Carpeta en la PC de quien trabaja (Simon o su socio): la carpeta `Memorias Guanacas` que esté conectada a Claude. **La ruta cambia en cada PC**: averiguala con las herramientas del dispositivo (carpetas conectadas) y usala tal cual, también en la línea `carpeta=` de `Sistema\descargas\lista.txt`; nunca copies la ruta de otra PC. Contenido (copia ordenada del sistema + videos terminados):
`Videos\<nn> - <tema>\` (final.mp4, guion, guion_datos, textos para YouTube, subtitulos.srt, miniaturas finales),
`Investigacion\<tema>\`, `Archivo\<tema>\` (clips originales), `Canal\` (análisis), `Sistema\` (copia de este repo + `descargas\`).
**Al terminar cada video, limpiar:** queda solo lo final; versiones viejas de miniaturas, pruebas y descargas rotas se
borran (Claude no puede borrar: escribe un `.bat` que las mueve a `_para_borrar` y Simon lo ejecuta). Actualizar `Sistema\`
con la versión actual del repo. `Archivo\<tema>` se conserva mientras pueda haber una parte 2.

## La skill de videos largos
La copia de referencia de la skill `memorias-guanacas-video-largo` está en `skill/memorias-guanacas-video-largo/` (con la fecha en `skill/VERSION`).
Al empezar un video, compará la skill que tenés cargada con esa copia. Si la del repo es más nueva o distinta, avisale al usuario en una línea
("tu skill está desactualizada: subí la de `skill/` del repo") y seguí las reglas de la copia del repo. Si mejorás la skill, actualizá también esta copia.
