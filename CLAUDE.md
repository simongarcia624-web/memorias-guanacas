# Memorias Guanacas: sistema de producción de videos

Canal de YouTube de nostalgia de El Salvador (comidas, costumbres y lugares de la infancia de los 70 a los 90).
Este repo tiene TODO lo necesario para producir los videos largos (16:9) y sus Shorts. No usa nada de otros canales.

Hablale siempre en español al usuario. Sé eficiente: cada ida y vuelta le gasta el uso. Nunca entregues nada con errores visuales.

## Reglas del canal (no se negocian)
- El guion lo escribe o aprueba el usuario. No inventes ni cambies información gastronómica o cultural. Solo corregís errores evidentes de escritura y avisás.
- Antes de producir: guion visual (escenas) para aprobar, después una prueba de ~1 minuto, después el resto.
- Solo la voz: **sin música y sin efectos de sonido**.
- Voz: Gemini TTS `gemini-2.5-pro-tts`, voz **Sadaltager**, es-US, estilo cálido y nostálgico (ver `motor/voz_estilo.txt`).
- Cámara: solo movimientos rígidos (acercar, alejar, paneo, subir, bajar, girar). **Sin paralaje, sin desenfoque agregado, zoom máximo 1.4, sin temblor.** Ya está forzado en `motor/render.py`.
- Imágenes: tres tipos con prefijos fijos en `motor/estilo.py`: C (comida actual, nítida y fiel a la versión salvadoreña), E (recreación documental de los 80 en casas humildes pero dignas: nada de chozas ni adobe sin pintar) y H (hoy, salvadoreños en el extranjero).
- Intro gancho de 25 a 30 s. En listas numeradas, placa "#12 Las riguas" con el anuncio hablado "Número doce: las riguas".
- Costo: solo el crédito de prueba de Google Cloud. Nunca pidas claves en el chat.

## Estructura
- `motor/`: render (imagen), armado (línea de tiempo, voz, anuncios, audio), estilo (prompts y movimientos), fuentes.
- `herramientas/`: scripts que corren los procesos de GitHub (en construcción).
- `videos/<nn-nombre>/video.json`: guion visual de cada video (secciones, texto, tomas con frase de anclaje, imagen, tipo, movimiento y prompt).
- `videos/<nn-nombre>/voz_elegida.json`: toma de voz elegida por sección (y `recorte` si la voz agregó palabras al principio).
- Rama `medios`: voz, imágenes y trozos de render (nunca clonar entera).
- El video final se publica como Release del repo.

`videos/01-12-comidas/` es el primer video, hecho con el sistema anterior: sirve de referencia del formato y del nivel de calidad.
