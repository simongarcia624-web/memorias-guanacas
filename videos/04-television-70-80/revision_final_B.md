# Revisión final B: de 8:30 al final (puntos 6 a 1 y cierre)

Video revisado: `medios04/04-television-70-80/render/vista_previa.mp4` (480p). Miré 1 cuadro por segundo de 8:30 a 16:49
(hojas de contacto con la hora) y cuadros sueltos en los momentos dudosos. Las horas son del video (mm:ss); entre
paréntesis va el número de toma en `plan.json` → `plan[n]` y su clave.

## GRAVE (hay que arreglarlo antes de publicar)

1. **9:09–9:18, `plan[113]` g_familia_mundial (imagen generada E).** Es el Mundial 82 y el abuelo está hablando por un
   teléfono negro inalámbrico/celular pegado a la oreja. En la mesa de centro hay **tres controles remotos**, y el
   televisor es de perillas. Un señor de 60 años lo ve enseguida (en 1982 no había celular en una casa salvadoreña).
   Además se ve 9 s seguidos. **Arreglo:** volver a generar la imagen sin teléfono ni controles ("hands resting on knees,
   no phone, no remote controls on the table") o usar otra toma E de la sala con la tele.

2. **14:53.5–14:55, `plan[186]` dpt_set (clip A).** Arriba a la derecha aparece el texto **"4 de Dic."** en un recuadro
   redondeado moderno. Lo puso quien subió el video, no es de la época. **Arreglo:** cortar el clip antes de 14:53.5
   (que dure ~4 s), o recortar la esquina, o cambiar el `desde` del clip.

3. **11:34–11:38, `plan[141]` c12_promo desde 16.** El narrador dice "una de sus caras era la de **Diana Verónica
   Ramos**" y en pantalla se ven dos muchachos (uno de camisa amarilla, otro saludando en la sala de controles). Se
   nombra a una mujer y se ve a hombres. **Arreglo:** poner una foto o un clip de Diana Verónica Ramos o del noticiero
   "Al Día". Si no hay material verificado, usar una toma neutra (logo del 12 o la placa del noticiero) en vez de caras.

## MEDIO

4. **8:57–9:07, `plan[111]` p06_m82_jugada (foto F).** El narrador habla de "la Argentina de Maradona… Passarella…
   Bertoni" y se ve **un jugador de Hungría** (camiseta roja con escudo húngaro) contra uno salvadoreño. Además es una
   foto quieta de casi 10 s. **Arreglo:** foto o clip del El Salvador–Argentina (Alicante, 23-6-1982) o, si no hay,
   dividir el tramo en dos tomas y que ninguna muestre a Hungría.

5. **8:32–8:51, 9:07 y 9:24–9:29, `plan[108]` m82_3a0, `plan[109]` m82_gol, `plan[112]` m82_final, `plan[115]`
   m82_abrazo.** Marca de agua del canal que subió los clips: **"FOOTY Legend" en rojo arriba a la izquierda** y "UHD
   FOOTY Legend" chiquito abajo al centro. Se ve durante unos 25 s, justo en el gol de Zapata. (El CLAUDE.md permite
   marcas de agua, pero esta es grande, roja y de un canal de YouTube: se nota en el televisor.) **Arreglo:** recortar
   con `recorte` (por ejemplo [0.06, 0.07, 0.94, 0.93]) o tapar la franja de arriba. Si no, al menos el `rotulo`
   "España 1982" para que se vea como material de archivo y no prestado.

6. **16:28–16:30, `plan[208]` amb_cafe (clip con marco).** Clip chico con marco de un señor de sombrero tomando café,
   con **logo de canal moderno arriba a la izquierda (globo de colores y "…REGI STEREO")**. Cae cuando el narrador dice
   "un jingle o un '¡Guácata!'": no tiene relación con lo que se dice, y el logo se nota. **Arreglo:** cambiarlo por
   Chirajito (ji_* o la foto p03) justo en "¡Guácata!" o por una cortina de Teleprensa/Canal 2.

7. **10:38–10:42, `plan[128]` t86_calle.** El narrador ya pasó a "en noviembre de 1989, en medio de la ofensiva, volvió
   el toque de queda" y siguen las imágenes de rescatistas del **terremoto de 1986**. Mezcla dos hechos distintos.
   **Arreglo:** terminar t86_calle en 10:38 y adelantar `g_calle_noche` (la calle de noche) a 10:38.

8. **9:29–9:36, `plan[116]` p06_m82_caricaturas_m.** La clave dice "caricaturas", pero lo que se ve es **otra vez la
   foto del marcador "Hungría 10 – El Salvador 1"** (ya salió en 8:30), chica, con marco negro alrededor, quieta durante
   6,8 s. Además cae en la frase emotiva ("se juntó a ver a su selección"). Puede que se haya bajado el archivo equivocado.
   **Arreglo:** revisar el archivo `p06_m82_caricaturas_m` y poner las caricaturas de verdad, o una toma de la afición o
   de la familia mirando.

9. **9:53–10:26, Teleprensa repetido: `plan[121]`, `plan[123]` tp_mapa y `plan[125]` tp_mapa.** El logo azul de
   Teleprensa sale 3 veces (9:53, 10:00–10:05 y 10:17–10:21) y el mismo presentador frente al mapa sale 2 veces
   (10:06–10:10 y 10:22–10:25) en 30 s. **Arreglo:** usar `desde` distintos en la segunda vuelta de tp_mapa, o poner en
   10:17 fotos de los comunicados o de la cadena nacional.

10. **14:19–14:28 y 14:44–14:49, `plan[180]` dpt_cobrador, `plan[181]` dpt_puertas, `plan[185]` dpt_tribuna.** Abajo se
    ve un rótulo cortado "ESCAPANDO DE…", arriba a la derecha una **marca roja cortada** (resto de un logo) y a la
    izquierda **una franja negra vertical** (borde del video original). **Arreglo:** `recorte` en esos tres clips (por
    ejemplo [0.04, 0.04, 0.96, 0.9]).

11. **10:44–10:59, `plan[130]`–`plan[132]` g_candela.** La misma imagen generada (familia con vela) dura **15 s
    seguidos** en tres tomas con zoom distinto. Se hace larga. Además, abajo a la izquierda hay un niño cortado por el
    borde (se ve media cara). **Arreglo:** dejar una sola toma de ~6 s y completar con otra imagen (calle oscura, radio
    encendida, recorte de periódico del OTI 89 si se encuentra).

12. **14:55–15:04, `plan[187]` + `plan[188]` p01_fin_de_semana_logo_crop.** El logo de "Fin de Semana" queda quieto y
    chico, con un marco blanco sobre fondo negro, durante 8,6 s (la placa #1 y después la misma imagen). **Arreglo:**
    acortar `plan[188]` y pasar antes a fds_set (Willie en el set), que es mucho mejor.

## MENOR

13. **9:48.2–9:48.5, entre `plan[119]` tp_violeta y `plan[120]` tp_logo_azul:** cuadro negro de 0,27 s (lo detectó
    blackdetect). Se ve como un parpadeo. Recortar el arranque negro de tp_logo_azul con `desde`.
14. **12:00.8 (`plan[146]`, 0,28 s), 13:16.4 (`plan[164]`, 0,18 s), 14:12.0 (`plan[177]`, 0,11 s):** después de los
    [SUENA] quedan micro-tomas de menos de 0,3 s. Al cruzarse con el fundido se ven como un parpadeo. Conviene que el
    motor las absorba (que la toma anterior o la siguiente se estire) cuando duran menos de 0,5 s.
15. **12:47–12:51 (`plan[158]`) y 13:02–13:04 (`plan[161]`):** fotos de Jardín Infantil con la marca de agua
    **"elsalvador.com"** cruzada en el centro. Se lee en el televisor. Si se puede, buscar otra copia o recortarla.
16. **Repetición de los niños de Jardín Infantil:** `ji_ninos` (los mismos primeros planos de niños aplaudiendo) sale
    en 12:43–12:47, en 13:09–13:16 y otra vez en 16:30–16:32. Cambiar el `desde` en una de las dos primeras.
17. **11:43–11:49 (`plan[143]` p04_tio_memo_show) y 12:01–12:07 (`plan[147]` p04_tio_memo_bubu_chanchita):** son dos
    fotos casi iguales (Tío Memo, Tía Bubu payasita y la chanchita) con 12 s entre una y otra. No es un error, pero en la
    primera el narrador todavía no nombró a la Tía Bubu: se podría poner un clip del show en 11:43.
18. **g_domingo_ninos tres veces en 27 s:** 13:31 (`plan[167]`), 13:48–13:55 (`plan[172]`) y de fondo de la placa #2
    (`plan[173]`). Además se llama "domingo" y está sobre "entre semana también había mañanas de cipotes". Cambiar una.
19. **9:51–9:52, `plan[121]` tp_cortina_azul:** 1,5 s de imagen gris borrosa con una silueta que corre junto a un
    vehículo. No se entiende y parece de conflicto, justo cuando se dice "daba más bodas y cumpleaños que noticias".
    Saltarla con `desde`.
20. **10:27–10:28, `plan[126]` t86_escombros:** persona acostada en un refugio improvisado entre escombros. No es
    sangriento y va con el terremoto, pero conviene arrancar el clip en la parte sin la persona acostada.
21. **13:47–13:48, `plan[171]` car_candy:** 1,4 s de franjas rojas y blancas. No se reconoce Candy. Usar un tramo con
    la cara del personaje o alargarlo a 2,5 s.
22. **13:23, `plan[166]` ji_muelle:** arranca con un cuadro de imagen corrida (falla de la cinta). Correr el `desde` ~0,5 s.
23. **15:13–15:20, `plan[191]` p01_willie_postal_1971:** el narrador dice "todavía en blanco y negro" y la postal es a
    color. Es una foto, no la transmisión, pero alguien lo puede comentar. Se podría pasar la frase a la foto anterior o
    mostrarla en B/N.
24. **16:09–16:15, `plan[202]` c6_1989:** el logo del Canal 6 queda quieto 5,6 s en "así llegamos al final…". Acortar.

## Lo que está bien (comprobado)
- Las placas #5, #4, #3, #2 y #1 caen justo con el anuncio hablado y no tienen errores de texto.
- Coinciden con lo que se dice: Teleprensa (9:39), el logo y la promo del 12 (11:14), la placa "11:00 AM El show del Tío
  Memo" (11:38), Todo Queda en Familia y Aniceto (12:07–12:37), Édgar Vivar (14:28), "Yuri ¡Bienvenida!" (15:35) y
  Willie en el set (15:04).
- El calendario de g_candela dice 1989, igual que la historia. Las imágenes H del cierre (pareja con tele de pantalla
  plana, señor con foto) son de "salvadoreños hoy" y están bien. En las imágenes generadas revisadas no hay manos
  deformes ni letras inventadas.
- Fuera de los puntos 13 y 14, no hay cuadros negros ni en blanco.
