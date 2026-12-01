"""
Ronda de voces v2: las líneas nuevas de los capítulos 1 y 2.

Cada línea: (unidad, segundo de entrada dentro de la unidad, quién, texto, evidencia).
La evidencia usa las mismas etiquetas que los storyboards: doc, cit, int, rec, fic.
Fuente: solo los dos tomos («T1» = tomo 1, «T2» = tomo 2).

Las existentes no se tocan. Las nuevas llevan `at` (segundo de entrada en la unidad) para que no se
amontonen al principio de cada unidad; el reproductor del storyboard y extraer_datos.py lo respetan.
"""

VOCES = {
    # voz: (voice_id, speech_rate)
    'NARRADOR': ('3c7d32be-0182-5c5e-aa6a-663409bfbb26', -5),            # Emmett
    'GENARO': ('ef70cc83-3015-4bad-9359-0ea968c43ec0', -10),             # Caspian
    'GENARO NIÑO': ('73a45c18-0c56-4642-a61e-f6b303f8ded1', 0),          # Leo
    'JUAN VICENTE': ('1ad38ba4-9cc4-4f2f-9fde-b0fefdf67ae5', 0),         # Gideon
    'JUAN VICENTE (en cama)': ('1ad38ba4-9cc4-4f2f-9fde-b0fefdf67ae5', -10),
    'MARÍA PAULA': ('75e72cd5-011b-4130-a474-e8b1ab341f04', -5),         # Marisol
    'ACREEDOR': ('ca12fd00-218c-5198-b10c-7d36e768c12c', 0),             # Bob (nuevo en el cap. 1)
    'FUNCIONARIO': ('d9d5c263-f84e-4752-97b5-3750fcc6fd2f', 0),          # Alistair (nuevo en el cap. 1)
    'VECINO': ('30fc8796-ceb6-4a66-b3a7-4a145ef7f346', -5),              # Arthur (nuevo en el cap. 1)
    'LEIVA': ('e5666b9c-99a2-4fac-8b4e-abee078b186d', 0),                # Vlad
    'TESORERO': ('30fc8796-ceb6-4a66-b3a7-4a145ef7f346', 0),             # Arthur (nuevo en el cap. 2)
}

CAP1 = [
    (1, 4.5, 'NARRADOR', 'Juan Genaro Berón de Astrada, gobernador de Corrientes.',
     [['cit', 'T2, cap. 7: en Pago Largo es «el Gobernador» que manda el centro del ejército correntino.']]),
    (1, 9.6, 'NARRADOR', 'Había salido a pelear contra el poder de Rosas.',
     [['cit', 'T2, prólogo y cap. 4: la guerra de Corrientes contra Rosas; T2, cap. 7: «el rojo de la tiranía».']]),
    (2, 11.6, 'NARRADOR', 'Fue su última orden.',
     [['cit', 'T2, cap. 7: «¡Es la última orden que te doy!», dice a Silva.']]),
    (2, 14.6, 'NARRADOR', 'Su ejército ya se había deshecho alrededor de él.',
     [['cit', 'T2, cap. 7: «El ejército se desmoronó»; quedan los granaderos como «una última isla celeste».']]),
    (5, 3.0, 'NARRADOR', 'Muchos años antes, esos mismos ojos eran los de un chico de siete años.',
     [['cit', 'T1, cap. 3: Genaro tiene 7 años cuando muere su padre.'], ['rec', 'El raccord de mirada es invención de montaje.']]),
    (6, 9.6, 'NARRADOR', 'Su padre, Juan Vicente, era un hombre de campo.',
     [['cit', 'T1, cap. 1: «un hombre de campo dedicado y padre amoroso», en su chacra, entre sus caballos.']]),
    (6, 15.4, 'NARRADOR', 'Sus mejores caballos iban para el ejército del general Belgrano.',
     [['cit', 'T1, caps. 1 y 2: «Papá va a dar nuestros mejores caballos al ejército del General Belgrano».'],
      ['rec', 'La donación está solo en el tomo 1, que mezcla datos y diálogos ficticios; el storyboard ya la marca como recreación (decisión 4).']]),
    (6, 21.2, 'JUAN VICENTE', 'Ellos pelean por todos nosotros.',
     [['rec', 'Abrevia a T1, cap. 1: «El General Belgrano está luchando por nosotros, por la libertad de todos los hombres».']]),
    (6, 25.6, 'GENARO NIÑO', 'Entonces que sean los más rápidos.',
     [['rec', 'Abrevia a T1, cap. 1: «¡Quiero que nuestros caballos sean los más rápidos y fuertes para el General Belgrano!».']]),
    (6, 30.0, 'NARRADOR', 'Eran los años de la Revolución de Mayo.',
     [['cit', 'T1, introducción: Genaro vive de chico la Revolución de Mayo de 1810.']]),
    (7, 9.5, 'NARRADOR', 'La enfermedad lo tomó por sorpresa.',
     [['cit', 'T1, cap. 3: «la enfermedad que había tomado por sorpresa a Juan Vicente lo confinaba a su lecho».']]),
    (7, 14.5, 'JUAN VICENTE (en cama)', 'La libertad es más que una palabra, Genaro.',
     [['rec', 'Abrevia a T1, cap. 3: «La libertad, la igualdad... son más que palabras, son principios por los que vale la pena luchar».']]),
    (7, 20.5, 'GENARO NIÑO', 'Te lo prometo.',
     [['rec', 'Abrevia a T1, cap. 3: «Papá, te prometo... te prometo que seré un hombre de bien».']]),
    (7, 27.0, 'NARRADOR', 'Genaro tenía siete años. En la casa quedaban su madre y sus hermanas.',
     [['cit', 'T1, cap. 3: 7 años; «Seré fuerte por mamá y mis hermanitas».']]),
    (8, 4.6, 'NARRADOR', 'En aquella Corrientes, una viuda con deudas podía perderlo todo.',
     [['int', 'Lectura del capítulo a partir de T1, cap. 3 («Las deudas que tenía han puesto en peligro todo lo que poseíamos»). No es un dato jurídico.']]),
    (8, 12.0, 'NARRADOR', 'María Paula Camelo quedó sola frente a los reclamos.',
     [['cit', 'T1, cap. 2 (su nombre) y cap. 3 (el juicio de reclamo de deudas).']]),
    (9, 5.6, 'NARRADOR', 'El reclamo más duro vino de su propio hijastro.',
     [['cit', 'T1, cap. 3, nota: «al reclamo se sumó su hijastro».'], ['int', '«El más duro» es lectura del capítulo.']]),
    (9, 10.6, 'NARRADOR', 'Ella le pidió un arreglo. Él no quiso oírla y le hizo juicio.',
     [['cit', 'T1, cap. 3, nota: «rechazó un pedido de conciliación y arreglo, no le quiso oír y le entabló demanda».']]),
    (9, 19.5, 'ACREEDOR', 'Son órdenes, señora. La deuda es la deuda.',
     [['fic', 'Acreedor compuesto: uno de los hombres que se llevan los muebles.'], ['rec', 'Diálogo inventado.']]),
    (9, 25.3, 'MARÍA PAULA', 'Llévense la mesa. La casa no.',
     [['rec', 'Inspirada en T1, cap. 3: «estoy luchando para mantener nuestra casa y asegurarnos un techo».']]),
    (9, 30.5, 'GENARO NIÑO', '¿Qué más se van a llevar?',
     [['rec', 'Diálogo inventado.']]),
    (9, 35.0, 'MARÍA PAULA', 'Nada que no podamos perder, hijo.',
     [['rec', 'Diálogo inventado.']]),
    (10, 9.0, 'NARRADOR', 'Le escribió al alcalde para defender lo poco que quedaba.',
     [['cit', 'T1, cap. 3, nota: «su mamá escribió al alcalde de la ciudad, en un juicio de reclamo de deudas».']]),
    (10, 15.5, 'NARRADOR', 'Era su palabra contra la de los acreedores, en un juicio que recién empezaba.',
     [['int', 'Lectura del capítulo; el tomo da el juicio, no su desarrollo.']]),
    (10, 25.0, 'NARRADOR', 'Para una mujer sola, cada papel era una batalla.',
     [['int', 'Lectura del capítulo.']]),
    (11, 11.5, 'MARÍA PAULA', 'Tu padre estaría orgulloso de vos.',
     [['rec', 'Abrevia a T1, cap. 3: «Tu padre estaría tan orgulloso».']]),
    (11, 16.6, 'GENARO NIÑO', 'Cuando crezca, no nos va a faltar nada.',
     [['rec', 'Abrevia a T1, cap. 3: «Cuando crezca, lucharé para que nunca nos falte nada. Te lo prometo».']]),
    (11, 20.5, 'MARÍA PAULA', 'Prometeme que vas a estudiar.',
     [['rec', 'Abrevia a T1, cap. 3: «Prométeme que tomarás en serio tus estudios».']]),
    (11, 26.0, 'NARRADOR', 'Años después, esa promesa lo llevaría a estudiar a Buenos Aires.',
     [['cit', 'T1, cap. 5: a los diecisiete años parte hacia Buenos Aires.']]),
    (12, 8.0, 'FUNCIONARIO', 'Esto es lo que le corresponde, señora, saldadas las deudas.',
     [['cit', 'T1, cap. 3, nota: «le fueron entregados después de saldar las deudas».'], ['fic', 'Funcionario compuesto.'], ['rec', 'Diálogo inventado.']]),
    (12, 13.5, 'MARÍA PAULA', 'Son los santos de la casa.',
     [['rec', 'Diálogo inventado.']]),
    (12, 18.0, 'NARRADOR', 'Un nicho con tres imágenes: Santa Ana, San Sebastián y San Lorenzo. Algo de ropa. Unos pocos muebles.',
     [['cit', 'T1, cap. 3, nota: «un nicho con tres imágenes (Santa Ana, San Sebastián y San Lorenzo), ropas y algunos muebles».']]),
    (12, 28.5, 'VECINO', 'Dios la acompañe, señora.',
     [['fic', 'Vecino compuesto (el que se quita el sombrero).'], ['rec', 'Diálogo inventado.']]),
    (12, 32.5, 'NARRADOR', 'Genaro tenía casi diez años. No iba a olvidar lo que había visto.',
     [['cit', 'T1, cap. 3: el pleito dura dos años y medio desde que él tiene 7.'], ['int', 'Que no lo olvidara es lectura del capítulo.']]),
    (14, 5.5, 'NARRADOR', 'Años después, ese chico iba a gobernar Corrientes.',
     [['cit', 'T1, cap. 13 (jura como gobernador) y T2.']]),
    (14, 11.3, 'NARRADOR', 'Y a morir en Pago Largo por lo que su padre le había enseñado.',
     [['cit', 'T2, cap. 7: muere en Pago Largo.'], ['int', 'El lazo con lo que le enseñó su padre es la lectura del tomo 1, cap. 1, y del capítulo.']]),
]

CAP2 = [
    (2, 1.5, 'NARRADOR', 'Esa alforja llevaba una carta para el gobernador de Santa Fe.',
     [['cit', 'T2, cap. 1: Leiva escribe a Cullen; cap. 3: la carta es interceptada.'], ['rec', 'Alforja y chasque son escenificación.']]),
    (9, 3.0, 'NARRADOR', 'El hijo de la viuda era ahora el gobernador de Corrientes.',
     [['cit', 'T1, cap. 13: jura como gobernador.'], ['rec', '«El hijo de la viuda» es el apodo inventado del capítulo 1.']]),
    (10, 10.3, 'TESORERO', 'Es todo lo que hay, gobernador. Y los sueldos vencen.',
     [['fic', 'Tesorero compuesto.'], ['rec', 'Diálogo inventado; los tomos no dan cifras de la Tesorería.']]),
    (13, 0.5, 'NARRADOR', 'Todo pagaba en la aduana de Buenos Aires.',
     [['cit', 'T2, cap. 2: Ferré, «todo, absolutamente todo, tiene que entrar y salir por la aduana de Buenos Aires. Él cobra los impuestos».']]),
    (14, 7.2, 'NARRADOR', 'Diputado de Santa Fe, había cruzado ríos desbordados para hacer una sola pregunta.',
     [['cit', 'T2, cap. 1: «Manuel Leiva, diputado santafesino»; «había cruzado ríos desbordados»; Cullen le pide que pregunte «cuál es ese remedio».']]),
    (16, 7.2, 'GENARO', 'Hay un remedio. Pero a Buenos Aires no le va a gustar.',
     [['rec', 'Paráfrasis de T2, cap. 1: «El remedio, mi amigo, no es un secreto, aunque para Rosas sea una herejía».']]),
    (17, 7.2, 'NARRADOR', 'Para Rosas, hablar de constitución era una herejía.',
     [['cit', 'T2, cap. 1: la Constitución, «para Rosas sea una herejía».']]),
    (18, 10.7, 'LEIVA', 'Se lo escribo a Cullen esta misma noche.',
     [['rec', 'Basado en T2, cap. 1: «Esa noche... Manuel Leiva se sentó a escribir».']]),
    (21, 0.5, 'NARRADOR', 'Leiva escribió que el remedio existía: organizar el país.',
     [['cit', 'T2, cap. 1: «Confirmó que el "remedio" existía y era posible»; cap. 3: «organización nacional».']]),
    (22, 0.5, 'NARRADOR', 'En otras manos, esa carta era una prueba.',
     [['int', 'Por qué la carta era peligrosa: lectura a partir de T2, caps. 3 y 4.']]),
    (24, 1.0, 'NARRADOR', 'Nunca llegó a Santa Fe. Viajó hacia Buenos Aires.',
     [['cit', 'T2, cap. 3: la carta fue interceptada y llegó a Rosas.'], ['rec', 'El recorrido por el río es escenificación.']]),
    (27, 4.0, 'NARRADOR', 'Para Rosas, Cullen había escuchado demasiado.',
     [['cit', 'T2, cap. 3: «Cullen... ha prestado oído a estas locuras. Por lo tanto, Cullen debe caer primero».']]),
    (29, 1.0, 'NARRADOR', 'Desde ese día, Genaro supo que lo leían.',
     [['int', 'Lectura del capítulo: la nota oficial repite palabras de la carta privada.']]),
    (30, 0.5, 'NARRADOR', 'Entre dos ríos, Corrientes se quedaba sin caminos.',
     [['doc', 'Corrientes está entre el Paraná y el Uruguay.'], ['int', 'El aislamiento es lectura de T2, caps. 2 y 4.']]),
    (32, 1.0, 'NARRADOR', 'Sin Cullen, Corrientes quedaba sola.',
     [['cit', 'T2, cap. 4: Ferré, Rosas «separa a la oveja, la aísla... Eso hizo con Cullen».'], ['int', 'La soledad de Corrientes es lectura del capítulo.']]),
    (36, 8.8, 'NARRADOR', 'Pedro Ferré ya había gobernado Corrientes. Conocía ese precio.',
     [['cit', 'T1, cap. 7: «el Gobernador Ferré» recibe al joven Berón de Astrada.'], ['int', '«Conocía ese precio» es lectura del capítulo.'],
      ['rec', 'Se suma al final de la escena; no cambia los diálogos de la escena de la soledad.']]),
    (43, 0.8, 'NARRADOR', 'Responder en público era firmar con el nombre de toda la provincia.',
     [['int', 'Qué significaba responder desde la Legislatura: lectura de T2, cap. 4.']]),
    (44, 1.0, 'NARRADOR', 'En Corrientes se debatía en voz alta lo que en otras provincias se callaba.',
     [['cit', 'T2, cap. 4: García de Cossio, «En el resto del país, reina el silencio. Aquí, se debate. Allá, se obedece. Aquí, se legisla».']]),
    (47, 10.0, 'NARRADOR', 'Ya no había vuelta atrás.',
     [['int', 'Lectura del capítulo.']]),
    (48, 0.8, 'NARRADOR', 'La respuesta de Corrientes salió hacia Buenos Aires.',
     [['int', 'El destino lo da el encargo; el medio de envío no está en los tomos y la imagen no lo afirma.']]),
    (49, 5.5, 'NARRADOR', 'Lo que Rosas contestara iba a decidir la suerte de Corrientes.',
     [['int', 'Lectura del capítulo; anticipa T2, caps. 4 a 7.']]),
]
