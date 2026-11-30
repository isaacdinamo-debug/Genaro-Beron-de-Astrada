# Ronda 6 del capítulo 2 (guion v7): la desigualdad y un final que deje con ganas del capítulo 3

El dueño dijo que lo más importante de esta etapa es: (1) **mostrar la desigualdad**, el contraste de la escasez y lo forzado que estaba Genaro para tomar la decisión; (2) **cerrar el capítulo con algo visualmente impactante** que dé ganas de ver el siguiente. Partí de `guion_cap2_v6.json` y del `index.html` actual. Guardalo como `index-v5.html` y escribí `guion_cap2_v7.json`.

## 1. La desigualdad: montaje de contrastes entre Corrientes y Buenos Aires
Corte directo, sin narrador, con el sonido como puente. Mostrá el sistema, no un banquete: nada que caricaturice a Rosas, como pide la Brújula.
- **La moneda:** la última moneda cae en la caja vacía de Corrientes → corte a la aduana de Buenos Aires: manos anónimas apilan monedas sobre una mesa llena. El mismo sonido metálico, pero multiplicado.
- **Los cueros:** los cueros correntinos apilados que no salen → corte a cueros que se descargan en el puerto de Buenos Aires, mientras una mano anónima de empleado de la aduana los cuenta. Es la misma mercadería, que vale allá y no acá. (Tomo 2, cap. 2: había que descargar en Buenos Aires y pagar los impuestos ahí. Rotulalo `cit` y el montaje `rec`.)
- **La luz:** Genaro apaga una de sus dos velas → corte a Palermo, donde arde un candelabro de muchas velas. Corregí de paso el punto flojo de v6_palma: en el escritorio de Rosas tiene que haber muchas velas, no una sola. También corregí v6_salon_a, donde la carta se lee como un libro abierto.
Distribuí estos tres contrastes a lo largo de «Meses antes» y el regreso, para que la desigualdad vaya creciendo.

## 2. Lo forzado de la decisión
En la escena de la soledad **no cambies ningún diálogo**. Solo sumá insertos de la fila de gente en la puerta, intercalados con las líneas:
- cuando Ferré dice «Podemos esperar otra respuesta», corte a la fila: el soldado sin paga, la viuda, el peón, que miran hacia la puerta cerrada;
- cuando Genaro dice «Si callamos para protegernos, esto queda igual», sobre la línea se ve la fila, que ahora llega hasta la esquina.
Así la decisión se ve empujada por la gente y no tomada en el vacío.

## 3. El final: tres alternativas para que el dueño elija mirándolas
Después de «Ahora le toca contestar», armá **tres finales alternativos** (de 15 a 20 segundos cada uno) y presentalos en el HTML como pestañas o como una sección «Elegí el final», cada uno con su propio mini animatic. El animatic principal usa el final A.
- **A · Las lanzas en el horizonte (recomendado).** El nudo se libera y la barcaza se mueve hacia el río. La cámara sigue el agua hasta la otra orilla. En la bruma aparece, inmóvil y en silencio, una línea de lanzas con banderolas que ocupa todo el horizonte. Rima con el «anillo de hierro» de lanzas del prólogo del capítulo 1. Corte a negro, un solo golpe de tambor y «3 · El precio». Rotulalo `int`: es una anticipación simbólica de la guerra, no un hecho de diciembre de 1838.
- **B · La respuesta que llega.** En Palermo, una mano sin rostro recibe el pliego de Corrientes, no lo abre, lo deja sobre una pila y toma la pluma. Corte a negro con el sonido de la pluma.
- **C · La cinta.** En primer plano, Genaro saca una cinta clara (la del «Ejército Libertador» del tomo 2) y la anuda despacio. No se ve el texto. Corte a negro.
Las tres son recreación y van rotuladas. Ninguna lleva narrador.

## Reglas
- Duración máxima con el final A: 9:15. Si te pasás, recortá planos de transición, nunca la escena de la soledad.
- El mismo estilo a lápiz, el mismo modelo y las mismas fichas. Rosas, si aparece, siempre sin rostro. Nada de texto legible. No toques la bandera con sol ni el color: el dueño todavía no decidió.
- Reutilizá todo lo posible. Tope: 120 créditos.
- Arriba del HTML, un recuadro con los cambios de esta ronda.
- Al terminar, abrí el HTML con open e informá en 8 líneas: duración, cuadros nuevos, créditos, cuadros flojos y qué final te parece más fuerte después de verlos.

Contexto: carpeta /Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/storyboard-cap2-lapiz/ (index.html, img/, audio/, voces.json y SPEC*.md de rondas anteriores, con el estilo a lápiz y el modelo GPT Image 2 en Higgsfield; la CLI higgsfield tiene la sesión iniciada; usá --wait y calculá el costo antes de cada tanda). Fichas en storyboard-flashback/img y en esta carpeta. Español rioplatense neutro. No modifiques nada fuera de esta carpeta.
