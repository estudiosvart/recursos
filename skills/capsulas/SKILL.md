---
name: capsulas
description: Hace series de cápsulas verticales de 10 a 35 segundos para TikTok, Reels y Shorts (una sola enseñanza por video, gancho con número, lista que se completa a la vista y cierre "Sígueme") y las deja programadas en TikTok Studio o Meta Business Suite. Úsala cuando pidan una serie de videos cortos, "25 guiones con hook virales", "cápsulas de 10 segundos" o programar videos en tandas, aunque no digan cápsula.
---

# Cápsulas de 10 a 35 segundos

Método de Estudio Svart para sacar tandas de videos cortos con IA: guiones, voz generada, video renderizado desde HTML (por ejemplo con HyperFrames) y programación en tanda. Probado en diciembre de 2026 con series de 20 a 25 videos en una semana.

Para una cuenta nueva no se reescribe el método: se llena la ficha de la cuenta y se cambian los datos.

## Formatos

| Formato | Cuándo | Guion |
| --- | --- | --- |
| **Serie lista** | Tandas grandes (25 videos en una semana) | Número + beneficio, lista de 3 que se marca 0/3 a 3/3, un ejemplo por punto y cierre. 10 a 20 s. |
| **Serie larga** | Cuando hay que explicar cada punto | Gancho, una escena por punto (qué es, para qué sirve, ejemplo), recapitulación con "Comenta 1, 2 o 3" y cierre. 25 a 35 s. |
| **Cápsula suelta** | Una idea con escenas propias (chat, tarjeta, antes y después) | Más trabajo por video. |
| **Marca con mascota** | Una marca que vende algo | 13 a 16 s en 4 tramos: gancho, dolor, la marca como solución y llamada a usarla gratis (sin precio). |

## Ficha de la cuenta

Se pregunta lo que falte antes de escribir guiones:

| Dato | Ejemplo |
| --- | --- |
| Nombre y bio que salen en el cierre | "Estudio Svart · trucos de IA cada día" |
| Frase de cierre hablada | "Sígueme para más trucos." |
| Personaje o mascota (4 poses: pensando, presentando, pulgar arriba, saludando) | Personaje 3D propio |
| Paleta y fuentes | Papel crema con trama, tinta azul oscura, un acento naranjo; Plus Jakarta Sans y DM Mono |
| Palabras clave que se pintan en el subtítulo | IA, Sígueme, trucos |
| Voz | Voz generada rápida y alegre, a 1,1 de velocidad |
| Días y horas | 5 al día: 9, 12, 15, 18 y 21 h |
| Hashtags | 3 a 5 del nicho |
| Ejemplos permitidos | Rubros inventados (pastelería, peluquería, tienda de ropa), nunca datos reales de clientes |

## Estilo

- Tarjetas con sombra de puntos, subtítulo palabra por palabra arriba y personaje abajo que cambia de pose.
- Cada video lleva cambios de color, no un solo acento: sello rojo para el problema, sello verde para la solución, una tarjeta oscura con la frase clave y un acento para los números. Un video de un solo color se ve plano.
- En cada cambio de escena, un barrido de color. Las cortinas de puntos cansan.

## Reglas del guion

- Duran lo que haga falta para que se entienda: 10 a 20 s en la serie lista, 25 a 35 s en la larga. No se alargan por alargar. Una voz a 1,1 habla unas 3,8 palabras por segundo: 35 a 70 palabras en la lista, 100 a 115 en la larga.
- El gancho siempre potente y la llamada a la acción siempre chica (en voz, una frase corta; en pantalla, una tarjeta compacta).
- Una sola idea por video. Si hay un "y además", es otro video.
- Gancho en la primera frase: número y beneficio ("3 tareas que la IA hace por tu negocio mientras tú atiendes").
- Si el gancho promete un número de cosas, la voz las enumera: "Uno, ... Dos, ... Tres, ...", y el número en pantalla salta al decirlo.
- Cierre con "Sígueme para más trucos.": sin llamado al link mientras no haya nada que vender; el link va en la biografía.
- En la serie larga, cierre con pregunta por número ("Comenta uno, dos o tres"): "si te sirvió, coméntalo" no saca comentarios.
- Los guiones se aprueban antes de gastar créditos de voz.

## Reglas de pantalla

- Zona segura de TikTok (1080 × 1920): todo entre x 90 y 920 e y 150 y 1500.
- El gancho empieza con el número ("3 frases para..."), así la portada no sale cortada.
- Portada = un cuadro con el gancho completo y centrado en el recorte 3:4 del perfil (y 240 a 1680).
- El título del gancho no puede tocar la cabeza del personaje.
- Se revisan cuadros del MP4 final, no solo el proyecto.
- **Pregunta separada de la respuesta.** El gancho y la respuesta van en dos tonos distintos, en pantalla y en la voz: otra tarjeta o fondo, otro peso de letra y la voz con tono de pregunta; después un corte claro (golpe de sonido, cambio de fondo o 0,4 s de silencio) y la respuesta en el registro de contenido. Si se ven y suenan igual, el video queda plano.

## Pasos de una tanda de 5

1. Escribir los 5 guiones en una nota y aprobarlos.
2. Crear una carpeta por video con su `guion.json`, copiando fuentes, sonidos e imágenes de una carpeta base.
3. Generar las 5 voces en paralelo.
4. Por cada voz: bajarla, pasarla a 1,1, nivelarla a -16 LUFS y transcribirla con Whisper para sacar los tiempos de cada palabra.
5. Armar el video: alinear el guion con la transcripción (así los errores de Whisper no llegan al subtítulo), meter el gancho en su propia escena y la lista o los puntos después.
6. Renderizar de a uno (en paralelo se pisan).
7. Programar (abajo).
8. Anotar en un registro qué se hizo, herramienta, créditos, tiempo y qué falló.

## Programar en TikTok Studio

1. `tiktok.com/tiktokstudio/upload` en un navegador con sesión; el MP4 se sube directo al campo de archivo.
2. Descripción: clic en el campo, seleccionar todo y escribir; hashtags con espacio al final.
3. Portada: sacar un JPG del video con `ffmpeg -ss <segundo>` y subirlo en "Editar la portada". Nunca abrir el panel de stickers: un sticker pegado no se borra.
4. Fecha y hora: revisar el valor antes de Programar.
5. Si la "Comprobación de contenido rápida" sigue en curso, TikTok ofrece "Publicar ahora": apagar ese interruptor antes de Programar.
6. Revisar en Publicaciones que todas aparezcan con su fecha y hora.

## Programar en Meta Business Suite (Instagram y Facebook)

1. Elegir el porfolio y la página, y abrir el compositor de reels.
2. Subir el video (menos de 10 MB: recomprimir con `ffmpeg -crf 24 -preset slow`).
3. Escribir el texto, elegir la miniatura, apagar los subtítulos automáticos y pasar a la pestaña Programar. Ojo: en esa pantalla el botón dice "Compartir" (publica en el acto) hasta que se elige Programar.
4. Fecha y hora por separado (horas y minutos son campos distintos). Antes de pulsar Programar, leer los valores y programar solo si calzan.
5. Las miniaturas cuadriculadas del planificador son de "procesando", no del video.

## Costos y tiempos de referencia (diciembre de 2026)

- 25 videos: unos 1.400 créditos de voz y 2 horas y media, con la subida.
- Una cápsula suelta: unos 40 créditos y 20 a 30 minutos.

## Respaldo

Al terminar una serie, los MP4 y las carpetas (sin `node_modules`) van a un almacenamiento aparte. En git quedan solo guiones y código.
