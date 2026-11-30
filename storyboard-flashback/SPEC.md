# Encargo: storyboard con voces de la versión en flashback, capítulo 1 «El hijo de la viuda» (HTML local)

Escribí en español rioplatense neutro. Trabajá solo dentro de `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/storyboard-flashback/`. No modifiques nada fuera de esa carpeta: ni la carpeta del proyecto `/Users/isaac/Documents/Genaro Beron de Astrada` ni el storyboard anterior.

## Objetivo
El mismo tipo de entregable que `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/storyboard-cap1/index.html`, pero para la nueva versión del capítulo 1: animatic con imágenes fijas y voces, tablero, fichas de personaje y notas para intervenir, en un HTML **local** (`file://`). Partí de ese `index.html` y adaptalo: reutilizá su reproductor, su tablero, las notas en `localStorage` y el botón «Copiar mis cambios». Mirá también su `voces.json` para reutilizar las voces que ya existen (narrador y Genaro adulto).

## Guion
La escaleta está en el array `U` del `<script>` de `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/flashback/flashback-cap1.html`. Son 14 momentos en 8:00, en dos actos: «Prólogo · Pago Largo, 31 de marzo de 1839» e «Infancia · Corrientes, hacia 1811». Los objetos con `act` son separadores de acto; los demás tienen `{t, plano, acc, voz, son, tr, ev}`. El dueño todavía no respondió las decisiones de esa página, así que aplicá las opciones marcadas como recomendadas (el array `D`): puente por la mirada al cielo, muerte fuera de campo, prólogo de 1:15, escena corta de los caballos marcada como recreación, cierre con la vela ante San Sebastián, 7 años, el hijastro en el umbral sin nombre y narrador neutral con pocas líneas. Mostrá en el HTML que esas decisiones son provisionales.

## Estética (es lo principal que el dueño quiere evaluar)
**Dibujo a lápiz negro sobre papel blanco, en blanco y negro.** Grafito, trazo de boceto de storyboard de cine, con sombreado a lápiz y textura de papel. Sin color, sin tonos sepia y sin acabado fotográfico. Todos los cuadros tienen que tener el mismo estilo. Formato 16:9. Hacé primero 2 o 3 pruebas de estilo y elegí la que mejor se vea como lápiz real antes de generar el resto.

## Generación con Higgsfield
La CLI `higgsfield` ya tiene la sesión iniciada. Usá `--wait`. Calculá el costo antes de cada tanda con `higgsfield generate cost ...`. **Tope total: 500 créditos.** Si lo vas a superar, frená e informá.

1. **Fichas de personaje a lápiz**, para mantener la continuidad: Genaro adulto (34 años, pelo castaño claro, ojos claros, patillas largas, afeitado, ropa de campaña polvorienta; ficha provisional, porque el dueño todavía no eligió el aspecto), el alférez Justino Silva (joven), Genaro niño de 7 años y de 9 a 10 años (mismos ojos claros que el adulto), Juan Vicente (el padre), María Paula Camelo (la madre: ojos claros, de luto después de la muerte), las hermanas pequeñas (Bernarda, Margarita y Bárbara), el hijastro (joven y de levita), un funcionario y un vecino. Usá como guía de época `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/memory/vestuario-fisonomia.md`: ropa del Río de la Plata de 1811, ya que en esa época había moda de cintura alta para las mujeres. Usá un modelo apto para fichas con referencia, como `seedream_v5_pro`.
2. **Una o dos imágenes por momento**, pasando como referencia la ficha de cada personaje que aparece. Reglas: nada de texto legible (ni la carta de la madre, ni placas, ni papeles); las placas de fecha las hace el HTML con tipografía. En Pago Largo, las lanzas con banderolas entran desde los bordes y no se ve ningún impacto ni sangre. Pocos personajes por plano y nada anacrónico. El nicho lleva tres imágenes de santos y San Sebastián se ve atravesado por flechas. Los raccords de mirada (los ojos del adulto y los del niño) van como planos de ojos que se parezcan.
3. **Voces** con `seed_audio` en castellano: reutilizá las del narrador y Genaro adulto del storyboard anterior (`voces.json`), y sumá SILVA, GENARO NIÑO (voz de niño), JUAN VICENTE (adulto, débil en la escena de la cama) y MARÍA PAULA (y también su VOZ cuando lee la carta). Primero probá una línea de cada voz. Hacé un audio por línea. Si alguna voz no sirve, decilo en el informe.

Bajá todo a `img/` y `audio/`. Comprimí las imágenes para el HTML (por ejemplo JPG de unos 1600 px de ancho) y guardá los originales aparte, así la carpeta no pesa cientos de MB innecesariamente.

## Al terminar
Abrí el HTML con `open index.html` y verificá que carguen las imágenes y que suene el audio. Informá en 10 líneas: el estilo de lápiz elegido y por qué, cuántas imágenes y audios hiciste, los créditos gastados, qué voces usaste y qué cuadros quedaron flojos.
