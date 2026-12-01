# Encargo: storyboard con voces de «La decisión de Genaro», capítulo 1 (HTML local)

Escribí en español rioplatense neutro. Trabajá solo dentro de `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/storyboard-cap1/`. No modifiques nada fuera de esa carpeta, sobre todo la carpeta del proyecto `/Users/isaac/Documents/Genaro Beron de Astrada`.

## Objetivo
El dueño quiere un HTML **local** (lo abre con `file://`, sin servidor ni claude.ai) para ver cómo fluye la historia del capítulo 1 como un animatic: una imagen de storyboard por unidad y una voz que guíe todo, de la narración a los diálogos. Tiene que poder intervenir sobre ese boceto.

## Material
- **Guion:** `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/codex/guion_cap1_v2_1.json` (versión 2.1, 33 unidades, 8:00). Esquema por unidad: `{t, plano, acc, voz:[["QUIÉN","texto"]], son, tr, ev:[[tipo, nota]]}`; las placas son `{title:true, t, txt, ev}`. Los tipos de `ev` son `doc` (documentado), `cit` (citado sin cotejar), `int` (interpretación), `rec` (recreación) y `fic` (ficticio).
- **Vestuario y fisonomía, escena por escena:** `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/memory/vestuario-fisonomia.md`. Hay retratos de referencia en `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/vestuario/img/` (beron1s.jpg, ferre.jpg, leiva.jpg…).
- **Documento rector:** `/Users/isaac/Documents/Genaro Beron de Astrada/Brujula_creativa_Beron_de_Astrada.md`. Épica correntina con estructura de thriller político, el Paraná como personaje, paleta de tierra, papel y río.

## Generación con Higgsfield
La CLI `higgsfield` ya tiene sesión iniciada (plan ultra, unos 3.100 créditos). Usá `--wait`. Antes de cada tanda, calculá el costo con `higgsfield generate cost ...`. **Tope total: 700 créditos.** Si vas a superarlo, frená e informá.

1. **Fichas de personaje** (primero, para la continuidad). Genaro: hombre de 33-34 años, complexión media-fuerte, pelo castaño claro con reflejos dorados, ojos gris-azulados, patillas largas hasta la mandíbula, afeitado, levita oscura gastada de civil, chaleco y corbatín, sin uniforme. Esta es la propuesta intermedia; el dueño todavía no la eligió, así que marcala como provisional en el HTML. Hacé también Ferré (50 años, entrecano, frente amplia, afeitado, levita negra), Leiva, el diputado mayor (levita de corte de los años 1820), el capitán de barco y el comerciante, con los datos del dossier de vestuario. Usá un modelo apto para fichas de personaje con referencia (por ejemplo `seedream_v5_pro`) y pasá los retratos de referencia cuando existan.
2. **Una imagen de storyboard por unidad** (las placas pueden ser solo tipografía en el HTML), en 16:9. Estilo único para todo el capítulo: fotograma cinematográfico de época, realismo sobrio, luz natural, Corrientes en 1838. Pasá como referencia la ficha del personaje que aparece en cada plano para mantener la continuidad. Reglas del guion: ningún texto legible generado (cartas, mapas ni firmas), Rosas y Echagüe solo como manos sin rostro, pocos personajes por plano, nada de multitudes y ningún anacronismo (sin kepí; la divisa punzó solo en la gente de Echagüe). Si una unidad describe dos clips, elegí el más representativo. Si te sobra presupuesto, sumá el segundo.
3. **Voces** con `seed_audio`, que admite `voice_id` / `voice_type` y `speech_rate`. Revisá `higgsfield model get seed_audio` y las voces disponibles. Asigná una voz fija a cada personaje: NARRADOR (adulto neutral y sobrio), GENARO, FERRÉ, LEIVA, DIPUTADO, CAPITÁN, COMERCIANTE y VOZ LECTORA. Todas en castellano rioplatense. Un archivo de audio por línea de diálogo o narración. Probá primero una línea de cada voz. Si `seed_audio` no da una voz hablada en castellano usable, avisá en el informe y armá el HTML con la voz de síntesis del navegador (`speechSynthesis`, en es-AR o es-ES) como respaldo, dejando un lugar para el audio.

Bajá todos los resultados a `img/` y `audio/` dentro de la carpeta. El HTML no debe depender de URLs remotas, salvo las de Google Fonts.

## El HTML (`index.html`, un único archivo con CSS y JS adentro)
- **Reproductor tipo animatic:** botón Reproducir todo. Cada unidad muestra su imagen durante lo que indica su `t` y suena su audio en orden. Si el audio dura más que la unidad, se respeta el audio. Las placas se muestran como pantalla tipográfica. Hay que poder pausar, ir a la unidad anterior o siguiente, ver el tiempo actual del capítulo y saltar a cualquier unidad desde una tira de miniaturas.
- **Vista de tablero:** una cuadrícula con todas las unidades. Cada tarjeta lleva imagen, número, código de tiempo, plano, acción, las líneas de voz (con un botón para escuchar cada una), sonido, transición y etiquetas de evidencia con colores.
- **Para intervenir:** cada unidad tiene un campo de notas, una marca «Rehacer imagen», otra «Rehacer voz» y un campo editable del texto de la línea. Todo se guarda en `localStorage` y hay un botón «Copiar mis cambios» que copia al portapapeles un resumen legible de las notas, las marcas y los textos editados, para pegarlo en el chat. Si el portapapeles falla, mostrá el texto en un área seleccionable.
- **Fichas de personaje:** una sección con la imagen de cada ficha y su descripción; la de Genaro, marcada como provisional.
- Diseño sobrio con tonos de tierra, papel y río, legible en tema claro y oscuro, y que funcione en una pantalla de computadora.

## Al terminar
Abrí el HTML con `open index.html` y verificá que carguen las imágenes y que suene el audio, aunque sea revisando las rutas y la duración de los archivos con `afinfo`. Informá en 10 líneas: qué modelos usaste, cuántas imágenes y audios generaste, los créditos gastados, qué unidades quedaron flojas y qué voces usaste para cada personaje.
