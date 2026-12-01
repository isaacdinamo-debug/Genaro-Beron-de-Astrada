# Encargo: auditar y reescribir el guion de «La decisión de Genaro», capítulo 1

Escribí todo en español rioplatense neutro. Trabajá solo dentro de `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/codex/`. No modifiques ningún otro archivo, sobre todo `artifacts/guionado-beron.html` y la carpeta del proyecto.

## Contexto
Hay una serie audiovisual en preparación sobre Genaro Berón de Astrada, gobernador de Corrientes, que murió en Pago Largo el 31/3/1839. La serie «General», para adolescentes mayores y adultos sin conocimientos previos, tiene 3 capítulos de 5 a 10 minutos. Decisiones ya tomadas: narrador más diálogos breves, todas las imágenes como **video generado con IA** (clips de 4 a 8 segundos) y unos 8 minutos para el capítulo 1.

## Leé primero
1. El borrador 1 del capítulo 1, «Lo que se reclama». Son 17 unidades en el array `U` dentro del `<script>`, y las decisiones pendientes con sus opciones recomendadas están en el array `D`: `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/guionado-beron.html`
2. Los hechos con su respaldo: `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/memory/dossier-beron.md`
3. La Biblia de las series: `/Users/isaac/Documents/Genaro Beron de Astrada/analisis/BIBLIA_TRES_SERIES_AUDIOVISUALES.html`, y los focos: `.../analisis/FOCOS_Y_ARQUITECTURAS_DE_ADAPTACION.html`
4. Los tomos, solo como novela y como cantera de escenas: `/Users/isaac/Documents/Genaro Beron de Astrada/Tomo 2 - Cuando elegir cuesta la vida.md` (capítulos 1 a 4) y `Tomo 1 - El heroe olvidado.md` (capítulos 12 a 16).
5. Si ya existe, `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/memory/vestuario-fisonomia.md`, con vestuario y fisonomías que otro agente está investigando. Si no existe, seguí sin él.

## Parte 1: auditoría (`AUDITORIA_CAP1.md`)
Revisá el borrador 1 con ojo de guionista y de historiador:
- **Historia:** cada afirmación del narrador o de los personajes contrastada con el dossier. Marcá errores, anacronismos (objetos, palabras, ropa, tecnología) y lo que se presenta como hecho cuando es invención.
- **Dramaturgia:** si hay protagonista con deseo y obstáculo, si sube la tensión, si el cierre engancha, y dónde se explica en lugar de mostrar.
- **Imagen:** qué unidades dependen demasiado del narrador, cuáles no se pueden filmar con IA o pierden continuidad (multitudes, manos que escriben texto legible, rostros conocidos), y qué motivos visuales faltan.
- Cerrá con una lista priorizada de cambios.

## Parte 2: reescritura (`GUION_CAP1_v2.md` y `guion_cap1_v2.json`)
Reescribí el capítulo con mucha más creatividad y emoción. Tiene que contar la historia **con imágenes** y ceñirse a los hechos documentados.
- Mostrá en lugar de explicar. El narrador interviene poco, en frases cortas, y nunca dice lo que ya se ve.
- Usá motivos visuales que vuelvan y cambien de sentido: el río quieto, la levita gastada, el lacre, el cuero, el agua, la cinta celeste… Elegí los tuyos.
- Genaro necesita un arco emocional claro en 8 minutos. Puede haber silencios, contrastes de luz y sonido, montaje paralelo y elipsis.
- Los hechos históricos no se alteran: fechas, quién hizo qué, la intercepción por Echagüe, que Cullen huye pero sigue vivo y que al principio Genaro contemporiza con Rosas. Lo inventado (personajes compuestos, gestos, diálogos) está permitido, pero va rotulado.
- Aplicá las opciones recomendadas del array `D`: cierre con la respuesta de la Legislatura del 1/12/1838; Rosas y Echagüe solo como manos, papeles y voz leída; Ferré más un diputado ficticio en la escena central; capitán y comerciante como personajes compuestos sin nombre; narrador adulto neutral. Si alguna te parece una mala decisión dramática, proponé una alternativa aparte, sin aplicarla.
- El guion tiene que poder producirse con video de IA: planos de 4 a 8 segundos, pocos personajes por plano, nada de texto legible generado, y Rosas sin rostro.
- **Formato del JSON:** un array de unidades con estas claves: `{t:"0:00–0:20", plano, acc, voz:[["QUIÉN","texto"]], son, tr, ev:[["doc|cit|int|rec|fic","nota de fuente"]]}`. Las placas de título se escriben `{title:true, t, txt, ev}`. Es el mismo esquema que el array `U` del borrador 1, así se puede cargar directo en la landing. `doc` = documentado, `cit` = citado sin cotejar, `int` = interpretación, `rec` = recreación, `fic` = personaje ficticio.
- En el `.md`, agregá al principio la idea del capítulo en tres líneas, el arco de Genaro y los motivos visuales. Al final, una tabla de qué cambió respecto del borrador 1 y por qué.

## Al terminar
Informá en 10 líneas: los 3 problemas principales del borrador 1, la idea central de la versión 2, la duración total y las rutas de los tres archivos.
