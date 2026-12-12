# Revisión final de montaje, sonido y ritmo: 04-television-70-80

Revisé la vista previa 480p (`vista_previa.mp4`, 1009,0 s = 16:49), `audio.flac`, `plan.json` (213 tomas), `palabras.json` (2504 palabras) y `subtitulos.srt` (401 subtítulos).
Herramientas: ffmpeg (ebur128, cuadros sueltos) y numpy (RMS cada 0,25 s, 0,05 s y 0,01 s sobre el audio pasado a mono de 16 kHz).
Los tiempos van en m:ss.

---

## 1. Material real (A+F) frente a generado (E/H/C)

**Total: 760,7 s reales contra 248,4 s generados, o sea 75,4 % de material real.** Cumple con holgura el mínimo de 40 %.
Por tipo: A 614,9 s · F 145,7 s · E 219,4 s · H 19,9 s · C 9,0 s. El plan no tiene huecos ni encimados.

| Punto | Duración | Real s | Gen. s | % real | % real sin placa | Tomas |
|---|---|---|---|---|---|---|
| Intro | 33,4 | 29,1 | 4,3 | 87 % | 87 % | A9 F1 G1 |
| #11 Cuando llegó la tele | 110,9 | 51,7 | 59,2 | 47 % | 48 % | A8 F0 G12 |
| **#10 La teleclase** | 84,1 | 20,4 | 63,7 | **24 %** | **21 %** | A0 F5 G11 |
| #9 Miss Universo | 74,5 | 65,4 | 9,1 | 88 % | 87 % | A13 F4 G1 |
| #8 Kolashanpan | 109,0 | 84,0 | 24,9 | 77 % | 76 % | A12 F2 G4 |
| #7 Comerciales | 79,9 | 79,9 | 0,0 | 100 % | 100 % | A17 F1 G0 |
| #6 Mundial 82 | 84,0 | 71,0 | 12,9 | 85 % | 84 % | A6 F7 G3 |
| #5 Teleprensa | 95,2 | 61,3 | 34,0 | 64 % | 66 % | A10 F1 G7 |
| #4 Canal 12 | 86,1 | 86,1 | 0,0 | 100 % | 100 % | A15 F5 G0 |
| #3 Mañanas de los niños | 78,6 | 69,1 | 9,5 | 88 % | 87 % | A13 F3 G2 |
| #2 Domingo para Todos | 59,5 | 56,5 | 3,0 | 95 % | 100 % | A13 F0 G1 |
| #1 Fin de Semana | 74,8 | 62,4 | 12,4 | 83 % | 83 % | A9 F4 G2 |
| Cierre | 39,1 | 23,7 | 15,3 | 61 % | 61 % | A6 F0 G5 |

- **#10 La teleclase** es el único punto por debajo del 40 %: 24 %, sin ningún clip de video, solo 5 fotos (3 de ellas son las mismas dos fotos USAID repetidas).
- **#11** queda justo en el 47 %.
- Dato menor: las placas de #11, #3 y #2 figuran como tipo `C` (comida actual) en el plan. En realidad son E (`g_estudio56`, `g_domingo_ninos`) o una foto. No cambia el porcentaje, pero la etiqueta está mal.

## 2. Duración de las tomas

**Todas (213):** media 4,74 s, mediana 4,51 s, mínima 0,11 s, máxima 13,18 s.

| Tipo | Cantidad | Media | Mínima | Máxima |
|---|---|---|---|---|
| A | 131 | 4,69 | 0,11 | 13,18 |
| F | 33 | 4,42 | 1,75 | 9,80 |
| E | 42 | 5,22 | 1,59 | 10,23 |
| H | 4 | 4,99 | 2,00 | 8,59 |
| C | 3 | 3,00 | 3,00 | 3,00 |

**Imágenes quietas de más de 8 s (toma sola):**

| Inicio | s | Tipo | Imagen | Movimiento | Punto |
|---|---|---|---|---|---|
| 0:46.72 | 8,6 | E | g_estudio56 | izq | #11 |
| 2:36.40 | 10,2 | E | g_telemaestro | zoom | #10 |
| 3:05.86 | 8,1 | F | p11_estudio_cintas_usaid | der | #10 |
| 3:39.93 | 8,5 | E | g_cuaderno | pull | #10 |
| 4:48.57 | 9,1 | E | g_sala_mu75 | zoom | #9 |
| 6:14.14 | 8,6 | H | g_h_senor | zoom | #8 |
| 8:57.14 | 9,8 | F | p06_m82_jugada | zoom | #6 |
| 9:09.48 | 9,1 | E | g_familia_mundial | izq | #6 |
| 15:48.83 | 8,3 | E | g_sabado | izq | #1 |

**Misma imagen en tomas seguidas, que en pantalla se ven como una sola quieta:**

| Inicio | Imagen | Total | Tomas |
|---|---|---|---|
| **10:43.98** | **g_candela** | **15,5 s** | 3 (zoom, zoom, push) en #5 |
| 3:13.92 | g_telemaestro | 11,7 s | 2 (izq, izq) en #10 |
| 5:39.49 | g_estudio_grab | 10,9 s | 2 (zoom, zoom) en #8 |
| 13:48.57 | g_domingo_ninos | 10,1 s | 2, sigue en la placa de #2 |
| 1:06.15 | g_torre | 9,9 s | 2 en #11 |
| 14:55.18 | p01_fin_de_semana_logo_crop | 8,7 s | 2: placa + toma, en #1 |

**Clips de más de 12 s:** c6_1974b 12,3 s (1:49.57) y m82_gol 13,2 s (8:38.13). Los dos están bien, porque son video que se mueve.

**Tomas de menos de 1,5 s (parpadeos):**

| Inicio | s | Toma | Comentario |
|---|---|---|---|
| 0:00.00 | 1,20 | tcs_anim | apertura, aceptable |
| 0:32.31 | 1,11 | mu_piramide | resto después del jingle de la intro (desde 0,0) |
| 4:48.29 | **0,28** | mu_cor_finalistas | resto después del momento de sonido |
| 5:05.96 | 0,94 | amb_corte | |
| 5:22.01 | 1,30 | amb_tortillas | |
| 6:38.13 | **0,11** | kola_kiko | resto después del momento de sonido |
| 7:58.07 | **0,28** | royal | resto después del momento de sonido |
| 12:00.76 | **0,28** | tiomemo_ninos | resto después del momento de sonido |
| 13:16.43 | **0,18** | ji_iglesia | resto después del momento de sonido |
| 13:47.17 | 1,40 | car_candy | |
| 14:12.03 | **0,11** | dpt_3mayo | resto después del momento de sonido |

**Error del motor que se repite.** Cuando se inserta un momento de sonido en medio de una toma, el resto de esa toma (0,11–0,28 s) queda después del clip y arranca desde 0,0. Con fundidos de 0,3 s, eso produce un **triple fundido turbio**.

Lo comprobé con cuadros:
- 4:48.30: Miss Universo encimada sobre la sala.
- 7:58.20: tres imágenes encimadas.
- 12:00.74: se leen los créditos "PRODUCCIÓN: VERÓNICA ROJAS / COORDINACIÓN…" del Tío Memo.
- 6:38.10: Kiko pasa de enmarcado chico a pantalla completa.

El mismo efecto aparece en 11:26.45: `c12_promo` vuelve a arrancar desde 0,0 durante 2,35 s y repite imagen que ya se vio en 11:15.76.
La solución es descartar en el motor (o pegar a la toma siguiente) cualquier resto de menos de 1 s.

**Imágenes generadas repetidas:**

| Imagen | Veces | Total | Dónde |
|---|---|---|---|
| g_telemaestro | 4 | 25,9 s | 2:36, 2:48, 3:13, 3:19 (todas en #10) |
| g_aula69 | 4 | 19,6 s | 2:29, 2:46, 3:00, 3:25 (todas en #10) |
| g_noticia | 3 | 16,9 s | 9:35, 10:11, 10:59 (#5) |
| g_estudio_grab | 3 | 16,4 s | 5:39, 5:44, 5:59 (#8) |
| g_candela | 3 | 15,5 s | 10:43–10:59 seguidas (#5) |
| g_estudio56 | 3 | 14,7 s | 0:33, 0:36, 0:46 (#11) |
| g_domingo_ninos | 3 | 12,5 s | 13:31, 13:48, 13:55 (#3 → #2) |
| g_sala_vacia | 3 | 10,9 s | 0:55, 1:37, 16:15 |
| g_sala56, g_tv_bn, g_torre, g_cuaderno, g_familia_mundial, g_sabado, g_h_senor, g_h_pareja, g_antena | 2 cada una | | |

En **#10**, ocho de las once tomas generadas son solo dos imágenes (`g_telemaestro`, `g_aula69`), y además vuelven dos fotos reales (`p11_aula_teleclase_usaid_m` 3 veces, `p11_estudio_cintas_usaid` 3 veces). Es el punto más pobre en imagen.

**Error visual: bandas negras en Kiko.** La toma 78 (`kola_kiko`, 6:22.72–6:32.38, 9,7 s, con marco) muestra **bandas negras dentro del marco**, a la derecha y abajo: el borde negro del original no está recortado (lo vi en los cuadros de 6:24.5 y 6:28.0).
Después, en el momento de sonido (6:32.38, desde 6,8), el mismo clip aparece con otro tamaño. Encima, 6,8–9,65 s del original probablemente se ven dos veces.
Hay que ponerle `recorte` y usar un único tramo del clip.

## 3. Momentos de sonido

Para cada uno medí: la sonoridad momentánea (M, en LUFS) de la voz en los 12 s anteriores y posteriores (solo mientras habla) frente a la mediana del clip; los silencios digitales; y el RMS cada 10 ms en los bordes.

| # | Clip | Tiempo | Dur. | Voz antes/después (LUFS) | Clip (máx.) | Clip − voz | Silencio voz→clip / clip→voz | Imagen |
|---|---|---|---|---|---|---|---|---|
| 1 | c2_jingle (intro) | 0:25.86–0:32.31 | 6,45 | −15,8 / −13,6 | −15,2 (−13,5) | −0,5 LU | 0,27 / **2,09 s + placa** | Promo de Canal 2 con gente, sin logo en pantalla. Corresponde |
| 2 | mu_coronacion | 4:43.64–4:48.29 | 4,65 | −13,9 / −12,8 | −13,7 (−9,8) | −0,3 | **ninguno** / 0,53 | Finalistas, Finlandia. Corresponde |
| 3 | kola84 | 5:29.64–5:39.49 | 9,85 | −14,9 / −14,1 | −12,6 (−11,0) | +1,9 | 0,27 / 0,89 | Embotelladora y logo Kolashanpan. Corresponde (con marco, chico) |
| 4 | kola_kiko | 6:32.38–6:38.13 | 5,75 | −13,9 / −13,3 | −12,1 (−9,6) | +1,5 | 0,27 / 0,36 | Kiko con la botella. Corresponde (marco muy chico, aprox. 1/3 del ancho) |
| 5 | gallito | 7:50.42–7:58.07 | 7,65 | −14,4 / −13,8 | −13,8 (−11,4) | +0,3 | 0,27 / 0,53 | Logo Gallito, chocolate, chicos. Corresponde |
| 6 | **c12_logo** | 11:22.20–11:26.45 | 4,25 | −16,2 / −16,1 | **−10,8 (−9,7)** | **+5,3 LU** | **3,0 s de silencio total** / 0,41 | Logo Canal 12, "SIGA CON NOSOTROS". Corresponde |
| 7 | tiomemo_intro | 11:53.31–12:00.76 | 7,45 | −16,3 / −15,4 | −16,1 (−11,9) | −0,2 | **ninguno** / 0,53 (+1,0 s de cero digital) | Cortina del Show del Tío Memo. Corresponde |
| 8 | ji_ninos (audio ji_cancion) | 13:09.78–13:16.43 | 6,65 | −15,6 / −15,1 | −14,5 (−12,3) | +0,9 | 0,27 / 0,43 | Niños aplaudiendo en Jardín Infantil. Corresponde |
| 9 | c2_jingle (DpT) | 14:04.58–14:12.03 | 7,45 | −13,6 / −13,6 | −12,5 (−9,8) | +1,1 | 0,27 / 0,36 | Logo "Domingo" de Canal 2. Corresponde |

Detalle:
- **#6 c12_logo, el problema más serio.** Entre 11:22.20 y 11:24.95 el audio es **cero digital durante 2,75 s**. Contando la pausa de la voz, son 3,0 s sin sonido. Después el clip suena solo 1,25 s, y fuerte: −8/−9 dBFS RMS, unos +5 LU por encima de la voz, que en #4 viene más baja (−16 LUFS).
  En el televisor esto suena a "se cortó el sonido" y después a un golpe. El guion pedía `desde 2.4, dur 3.8`; seguramente el audio bajado tiene silencio al principio. Hay que mover el `desde` hasta donde arranca el jingle y bajar el clip unos 4 dB.
- **#2 mu_coronacion.** El audio del clip ya está en −9/−10 dBFS RMS a los 30 ms *antes* del corte de imagen, pegado a "Finlandia", sin pausa ni fundido de entrada: entra seco, probablemente a mitad de frase de Bob Barker. Además termina en 4:47.57, **0,7 s antes que la imagen** (cero digital de 4:47.64 a 4:48.39).
- **#7 tiomemo_intro.** El mismo caso: entra sin pausa en cuanto termina "salvadoreños" (−15 dBFS en el borde) y termina con 1,0 s de cero digital antes de que vuelva la voz.
- **#1 jingle de la intro.** Termina en 0:32.09. Después vienen 1,5 s de silencio digital y la placa #11, y la voz recién arranca en 0:34.40: **2,3 s sin nada** justo al pasar de la intro al primer punto, que es el momento de mayor abandono.
- **#3, #4, #5, #8, #9 están bien.** Tienen pausa de 0,27 s, fundido de entrada de unos 0,25 s, nivel entre −0,5 y +1,9 LU respecto de la voz, y salida con 0,35–0,9 s de silencio. #3 (+1,9) y #4 (+1,5) están algo más fuertes, pero dentro de lo tolerable.
- Patrón general: el clip se corta a cero digital entre 0,2 y 0,7 s antes del final de la imagen. No es grave, pero se nota la diferencia con el fondo que siempre tiene la voz.

**Subtítulos.** El subtítulo 131 ("Lo que pocos sabían en ese entonces es que") va de **5:29.37 a 5:42.93 (13,6 s)**: se ve durante todo el comercial de Kolashanpan, 10 s antes de que el narrador lo diga.
La causa es que la palabra "Lo" figura en `palabras.json` de 329,37 a 330,28, metida dentro del clip. No se escucha (el RMS ahí es el del clip), es un error de alineación.
Además, 235 de los 400 pares de subtítulos consecutivos se pisan 0,15 s, y algunos reproductores muestran dos líneas a la vez. Hay que cortar cada subtítulo donde empieza el siguiente.
Los momentos de sonido no tienen subtítulo. Para la mitad del público que los usa, convendría uno descriptivo, por ejemplo "[Jingle de Canal 2]".

## 4. Silencios y arranque después de las placas

Fuera de los momentos de sonido no hay ningún silencio de más de 1,2 s dentro de un punto. Las pausas entre palabras dentro de un punto llegan como máximo a 0,55 s (p95 = 0,40 s). Los únicos huecos de más de 1,2 s son los cambios de punto:

| Cambio | Silencio voz→voz | Silencio medido (<−45 dBFS) |
|---|---|---|
| intro → #11 | 8,81 s (incluye el jingle); 2,3 s después del jingle | 1,55 s desde 0:32.45 |
| #11 → #10 | 1,35 | 1,25 |
| #10 → #9 | 1,36 | 1,35 |
| #9 → #8 | 1,23 | 1,35 |
| #8 → #7 | 1,31 | 1,45 |
| #7 → #6 | 1,43 | 1,35 |
| #6 → #5 | 1,57 | 1,70 |
| #5 → #4 | 1,30 | 1,35 |
| #4 → #3 | 1,36 | 1,45 |
| #3 → #2 | 1,43 | 1,40 |
| #2 → #1 | 1,33 | 1,30 |
| #1 → cierre | (1,12) | 1,25 desde 16:09.00 |

En cada cambio hay unos 0,7 s de cero digital absoluto (el resto es la cola de la voz). Es una pausa de respiro razonable para la placa.
Aparte de esos, el único silencio largo es el de 11:21.75 (3,35 s, el c12_logo).

**Arranque de la voz con la placa.** "Número…" arranca 0,30 s después de que aparece la placa en todos los puntos, salvo en **#11 (0,98 s)**.
Pero **la placa dura 3,0 s y el título hablado termina después** en 9 de los 11 puntos:

| Punto | Fin del título hablado (s desde la placa) |
|---|---|
| #11 | 3,17 |
| #10 | 2,62 |
| #9 | 3,49 |
| #8 | 3,64 |
| #7 | 4,30 |
| #6 | 4,30 |
| #5 | **5,09** |
| #4 | 3,34 |
| #3 | 3,05 |
| #2 | 2,45 |
| #1 | 4,04 |

Lo comprobé en #5: en 9:38.6 la placa ya se está yendo y el narrador sigue diciendo "…en tiempos difíciles".
Para un público de 55+ frente al televisor, la placa tendría que durar hasta el final del título hablado más 1 s (mínimo 4 s).

## 5. Sonoridad

| | Integrada | LRA | Pico de muestra | True peak |
|---|---|---|---|---|
| audio.flac (final) | **−14,0 LUFS** ✔ | 4,1 LU | −1,6 dBFS | −1,4 dBTP |
| vista_previa.mp4 (AAC aprox. 64 kb/s) | −14,0 LUFS | 4,1 LU | | **+2,2 dBTP** |

El FLAC cumple. Al pasar a AAC de baja tasa, la vista previa sube a +2,2 dBTP (recorta).
Conviene revisar el true peak del MP4 final del Release. Si queda por encima de −1 dBTP, hay que limitar a −2 dBTP antes de codificar, porque YouTube vuelve a codificar.

## 6. Ritmo por punto

Las palabras por minuto de habla descuentan los momentos de sonido.

| Punto | Duración s | Palabras | Sonido s | ppm de habla | ppm sobre el total |
|---|---|---|---|---|---|
| Intro | 33,4 | 74 | 6,4 | 174 | 133 |
| #11 | 110,9 | 282 | 0 | 155 | 153 |
| #10 | 84,1 | 209 | 0 | 151 | 149 |
| #9 | 74,5 | 174 | 4,6 | 152 | 140 |
| #8 | **109,0** | 250 | 15,6 | 163 | 138 |
| #7 | 79,9 | 193 | 7,6 | 164 | 145 |
| #6 | 84,0 | 246 | 0 | **179** | **176** |
| #5 | 95,2 | 254 | 0 | 162 | 160 |
| #4 | 86,1 | 198 | 11,7 | 163 | 138 |
| #3 | 78,6 | 185 | 6,6 | 157 | 141 |
| #2 | **59,5** | 135 | 7,5 | 160 | 136 |
| #1 | 74,8 | 190 | 0 | 155 | 152 |
| Cierre | 39,1 | 114 | 0 | **180** | 175 |
| **Total** | 1009 | 2504 | 60,0 | | 149 |

Lectura:
- **Apurados:** #6 Mundial (179 ppm, sin ningún momento de sonido, muchas fechas y nombres seguidos) y el cierre (180 ppm) van unos 20 ppm por encima del resto, que está entre 151 y 164.
  A #6 le vendría bien un momento de sonido: el gol o el relato de m82_gol, que ya está en pantalla 13,2 s sin audio. Eso le da respiro.
- **Largos:** #11 (110,9 s, 47 % real, 12 imágenes generadas) y #8 (109,0 s) son los más largos. En #8 el largo está justificado por dos momentos de sonido (15,6 s). En #11 el largo se nota porque visualmente es pobre: estudio, torre y sala generados, y repetidos.
- **#10** no es largo en segundos (84 s), pero es el que más se va a sentir pesado: 24 % real, dos imágenes generadas que se repiten 4 veces cada una y cuatro quietas de 8–12 s.
- **#2** es el más corto (59,5 s). Está bien, porque tiene un momento de sonido y 95 % real.

---

## Qué conviene arreglar, en orden

1. **c12_logo (11:22):** quitar los 2,75 s de silencio digital (corregir el `desde` del audio) y bajar el clip unos 4–5 dB.
2. **Restos de 0,11–0,28 s después de 7 momentos de sonido** (4:48, 6:38, 7:58, 12:00, 13:16, 14:12, más 0:32 y 11:26, que repiten imagen): arreglarlo en el motor, descartando restos de menos de 1 s y sin reiniciar el clip en 0,0.
3. **Kiko 6:22–6:32:** recortar las bandas negras y no repetir el tramo 6,8–9,6 s.
4. **Placas:** que duren hasta el final del título hablado + 1 s (mínimo 4 s). Hoy desaparecen antes en 9 de 11.
5. **Subtítulo 131** (13,6 s encima del comercial de Kolashanpan) y los 235 subtítulos que se pisan 0,15 s.
6. **mu_coronacion y tiomemo_intro:** dejarles 0,25 s de pausa y fundido de entrada. Que el sonido no termine 0,7–1 s antes que la imagen.
7. **Intro → #11:** acortar los 2,3 s muertos después del jingle y hacer que la voz arranque 0,3 s después de la placa, como en el resto.
8. **#10 La teleclase:** subir el material real (hoy 24 %, el único punto por debajo de 40 %) y cortar las repeticiones de g_telemaestro/g_aula69. Partir **g_candela** (15,5 s seguidos en 10:44).
9. **#6:** sumar un momento de sonido (el gol) para bajar los 179 ppm.
10. **MP4 final:** confirmar que el true peak quede por debajo de −1 dBTP (la vista previa AAC da +2,2).
