#!/usr/bin/env python3
# Genera cap2-gobernador.html a partir de los datos de abajo. Uso: python3 build.py
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BASE_CSS = open(os.path.join(HERE, "_base.css.html")).read()

# Duraciones en segundos; los tiempos se calculan solos.
ACTS_AND_UNITS = [
 {"act": "I · La jura que no llega · Corrientes, 15 y 16 de enero de 1838"},
 {"d": 20, "img": "k01", "plano": "Negro. Primer plano nocturno: una mano adulta, con una cinta negra de luto atada en la manga, enciende una vela ante el mismo nicho familiar del capítulo 1. Al borde del cuadro, el perfil de Genaro a los 33 años.",
  "acc": "La llama prende. Él se queda mirando las imágenes. El gesto repite el del chico al final del capítulo 1.",
  "voz": [], "son": "La misma nota sostenida con que termina el capítulo 1. La llama, grillos, el río a lo lejos.", "tr": "Corte",
  "ev": [["cit", "El nicho con Santa Ana, San Sebastián y San Lorenzo, en la nota del tomo 1, cap. 3."], ["cit", "La madre muere antes que Atienza: tomo 1, cap. 11. El dossier la fecha en noviembre de 1837."], ["int", "El raccord con el cierre del capítulo 1 es una creación de este capítulo."]]},
 {"d": 30, "img": "k02", "plano": "Amanecer en la casa frente al río. Placa en edición: «Corrientes, 16 de enero de 1838». Sobre una silla, la única chaqueta que tiene: un uniforme gastado, con los codos lustrosos y un botón de menos. Las tres hermanas de luto la rodean.",
  "acc": "Bernarda pasa el dedo por el codo raído. Genaro, en mangas de camisa, mira el río y no se da vuelta.",
  "voz": [["BERNARDA", "Hoy es el día, Genaro."], ["MARGARITA", "Así no podés presentarte."], ["GENARO", "Es lo que tengo."], ["BERNARDA", "Eso es lo que van a ver."]],
  "son": "Campanas de la Matriz que llaman. Gallos. Ningún instrumento.", "tr": "Corte",
  "ev": [["doc", "La jura estaba fijada para el 16 de enero y se atrasó hasta el 21 porque no tenía ropa (dossier, a partir de la Legislatura de Corrientes, 2013; fuera de los tomos)."], ["rec", "Diálogo adaptado del tomo 1, cap. 12, donde las hermanas discuten con humor cómo se va a presentar."], ["int", "Que la única ropa sea el uniforme sale del tomo 1, cap. 12 («en traje o en mi uniforme de granadero»)."]]},
 {"d": 25, "img": "k03", "plano": "La Sala de Representantes. Plano general desde el fondo: los diputados esperan en los bancos, la puerta doble cerrada, una silla vacía junto a la mesa. La franja de sol se corre por el piso.",
  "acc": "Elipsis de horas en el mismo plano. Un diputado consulta el reloj de bolsillo. Nadie entra.",
  "voz": [["NARRADOR", "Dieciséis de enero de 1838. La Sala esperaba al nuevo gobernador de Corrientes para tomarle juramento. Pasó la mañana. Pasó el mediodía. No llegó."], ["NARRADOR", "No le faltaba coraje. Le faltaba ropa."]],
  "son": "Tic de un reloj, moscas, murmullo que crece y se corta en seco.", "tr": "Raccord por la manga: el codo raído del uniforme pasa a la manga de un muchacho manchada de café.",
  "ev": [["doc", "La espera y la postergación (dossier, fuera de los tomos)."], ["rec", "Los diputados, el reloj y la silla vacía están escenificados."]]},
 {"act": "II · Lo que se aprende · Corrientes y Buenos Aires, años veinte"},
 {"d": 30, "plano": "El comercio de don Juan Antonio Sañudo. Genaro, de unos quince años, sirve café a una clienta y se lo derrama encima.",
  "acc": "Ella se levanta indignada. Sañudo la calma, se acerca al muchacho y le pone la mano en el hombro.",
  "voz": [["NARRADOR", "Años antes, el hijo de la viuda había salido a buscar trabajo para ayudar en su casa. Tenía quince años y nunca había servido una mesa."], ["SAÑUDO", "Sé quién fue tu padre. Y conozco a tu madre. Si querés, el puesto es tuyo."]],
  "son": "Loza, la calle, una risa contenida. Es el único momento liviano del capítulo.", "tr": "Corte",
  "ev": [["rec", "Escena del tomo 1, cap. 4 (el café sobre doña Carmen y la respuesta de Sañudo). Ninguna fuente del dossier la confirma."]]},
 {"d": 35, "img": "k04", "plano": "El puerto de Corrientes, una mañana de otoño. Plano a dos, cerrado: la madre le toma la cara con las dos manos. Detrás, la sumaca, changadores con fardos y cueros, y las hermanas en la orilla.",
  "acc": "Él sube a bordo. Ella no saluda con la mano: se queda quieta hasta que la vela se achica.",
  "voz": [["NARRADOR", "A los diecisiete, su madre le dio lo que había ahorrado moneda por moneda: un pasaje a Buenos Aires, para que estudiara."], ["MARÍA PAULA", "Que Dios te haga bueno, mi hijo."]],
  "son": "Puerto: cuero, sogas, gritos de changadores. Entra la música por primera vez, apenas.", "tr": "Fundido",
  "ev": [["rec", "Despedida y frase de la madre, del tomo 1, cap. 5 (a los 17 años, en otoño, con lo que la madre ahorró)."], ["int", "Las dos manos en la cara repiten el gesto de la madre en el capítulo 1."]]},
 {"d": 20, "plano": "Buenos Aires, de noche. Una mesa con libros de matemática, un compás y curvas de tiro dibujadas, sin texto legible.",
  "acc": "La mano de Genaro traza una parábola. Sopla la vela.",
  "voz": [["NARRADOR", "Estudió matemática. Con la matemática se calcula adónde cae una bala de cañón."]],
  "son": "Campanas de una ciudad más grande. La pluma.", "tr": "Corte",
  "ev": [["rec", "El tomo 1, cap. 6, dice que se formó en matemática para la artillería. No precisa dónde ni con quién."]]},
 {"d": 25, "plano": "El mismo puerto, años después. La madre, más vieja, busca entre la gente. Genaro baja: ya es un hombre. Entrega libros a sus hermanas.",
  "acc": "La madre lo mira de arriba abajo antes de abrazarlo.",
  "voz": [["MARÍA PAULA", "¿Y? ¿Dios te hizo bueno?"], ["GENARO", "Eso intento, mamá."], ["NARRADOR", "Volvió con libros para sus hermanas y una idea: servir en la artillería de su provincia."]],
  "son": "El mismo ambiente de puerto que en la despedida.", "tr": "Corte",
  "ev": [["rec", "Reencuentro del tomo 1, cap. 6, que lo fecha a principios de 1826, a los 21 años."], ["doc", "El dossier ubica el regreso hacia 1823. Por eso el momento va sin placa de año (ver la decisión 5)."]]},
 {"act": "III · Al servicio · de 1826 a 1834"},
 {"d": 20, "plano": "El despacho del gobernador Pedro Ferré, con doce años menos que en el capítulo 3. Le da la mano.",
  "acc": "Ferré firma el nombramiento y se lo entrega sin ceremonia.",
  "voz": [["FERRÉ", "Alférez de artillería, a las órdenes del capitán Atienza. Doce pesos por mes."], ["GENARO", "No lo voy a defraudar, señor gobernador."]],
  "son": "Pluma, papel, la calle.", "tr": "Corte",
  "ev": [["doc", "Alférez en 1826 con 12 pesos mensuales (dossier). Coincide con el tomo 1, cap. 7."], ["rec", "El diálogo es del tomo 1, cap. 7, abreviado."]]},
 {"d": 25, "img": "k05", "plano": "Campo abierto del sur de Corrientes. Genaro, de alférez, junto a un cañón de campaña, con el brazo en alto. Humo. A lo lejos, una línea de jinetes que se desarma hacia el monte.",
  "acc": "Baja el brazo. Disparo. Después, ayuda a cargar a un herido.",
  "voz": [["CAPITÁN", "¡Alférez, el flanco izquierdo es suyo!"], ["GENARO", "¡Fuego!"], ["NARRADOR", "Tenía veintitrés años. Fue su primer combate, y la primera vez que mandó a otros hombres bajo fuego."]],
  "son": "Cañonazo sordo, zumbido en los oídos, cascos que se alejan.", "tr": "Corte",
  "ev": [["doc", "Combate en 1827 (dossier)."], ["cit", "Tomo 1, cap. 8: contra fuerzas de Félix Aguirre y José Gabriel Casco, con dispersión hacia los montes de Mocoretá. Las cifras de bajas del tomo no están cotejadas y no se usan."], ["rec", "Sin sangre ni impactos en cuadro."]]},
 {"d": 35, "img": "k06", "plano": "Un cuartel de techo bajo, de noche, en 1828. Sobre la mesa del pagador, pilas chicas de monedas y un libro abierto sin texto legible.",
  "acc": "Genaro empuja un tercio de sus monedas de vuelta hacia el pagador. Atienza lo imita. Después, uno por uno, los demás. Nadie sonríe.",
  "voz": [["NARRADOR", "Corrientes pagaba la defensa de sus fronteras con lo que no tenía."], ["GENARO", "Propongo ceder un tercio de nuestros sueldos. Yo primero."], ["ATIENZA", "Anótame, Genaro."], ["OFICIAL", "Y a mí."], ["OTRO OFICIAL", "A mí también."]],
  "son": "Monedas sobre la madera, una tras otra, que marcan el ritmo. La música crece con ellas.", "tr": "Corte",
  "ev": [["cit", "Tomo 1, cap. 9: la cesión voluntaria de un tercio de los sueldos y la nota de Atienza al gobernador del 17 de marzo de 1828. Hay que cotejar el documento."], ["rec", "La escena, sin el discurso largo del tomo: se cuenta con las monedas."]]},
 {"d": 20, "plano": "Elipsis por el uniforme: la misma chaqueta colgada de un clavo cambia de insignias entre cortes de estación. Por la ventana, la frontera, la lluvia, el sol.",
  "acc": "La chaqueta se va gastando. La casa de fondo es siempre la misma.",
  "voz": [["NARRADOR", "Teniente. Capitán. Sargento mayor de Granaderos. Teniente coronel. Los grados subían. La paga seguía siendo poca. Y la casa, la de siempre."]],
  "son": "Clarín lejano, cascos, lluvia, chicharras.", "tr": "Corte",
  "ev": [["doc", "Teniente en 1828, capitán en 1829, sargento mayor de Granaderos en 1831 y teniente coronel el 17/11/1833 (dossier). Los tomos solo nombran el ascenso a teniente y el «uniforme de granadero»."], ["int", "Que siguiera pobre se infiere de la jura postergada por falta de ropa."]]},
 {"d": 25, "plano": "Noche del 12 de agosto de 1834. Un estudio con pocas velas, seis o siete hombres alrededor de una mesa, copas. Llega Pedro Ferré.",
  "acc": "Discuten el nombre. Genaro habla poco y en voz baja. Levantan las copas. Ningún símbolo masónico a la vista.",
  "voz": [["NARRADOR", "En 1834, con Ferré y otros amigos, fundó una logia. Discutían cómo llamarla."], ["GENARO", "Lo que más nos falta es unidad. Propongo que se llame Constante Unión."], ["TODOS", "Por la Constante Unión."]],
  "son": "Pescado a la parrilla en el patio, copas, grillos.", "tr": "Corte a las campanas que doblan",
  "ev": [["rec", "Escena del tomo 1, cap. 10, muy abreviada."], ["int", "Fecha de la tradición masónica; los documentos originales se perdieron (dossier)."], ["int", "La carta patente del Gran Oriente del Uruguay que cita el tomo es posterior (esa obediencia es de 1854 a 1856): no se menciona."]]},
 {"act": "IV · Lo que se pierde · noviembre y diciembre de 1837"},
 {"d": 25, "img": "k07", "plano": "El cementerio de La Cruz, cielo plomizo. Un entierro chico: Genaro y sus hermanas junto a una tumba recién cubierta. Una vecina descalza deja flores silvestres. Detrás, vecinos pobres con el sombrero en la mano.",
  "acc": "Genaro se ata una cinta negra en la manga: la misma de la primera imagen del capítulo.",
  "voz": [["VECINA", "Su madre ayudó a mis hijos a ir a la escuela, señor Genaro."], ["NARRADOR", "En noviembre de 1837 murió María Paula Camelo, la viuda que había peleado por cada cosa de esa casa."]],
  "son": "Viento, un pájaro, la pala.", "tr": "Corte",
  "ev": [["cit", "El entierro en La Cruz y la vecina, en el tomo 1, cap. 11."], ["doc", "La madre muere en noviembre de 1837 (dossier)."]]},
 {"d": 20, "plano": "Las campanas vuelven a doblar. Un mensajero en la puerta de la casa. Después, la Sala: los diputados ya no miran la puerta; lo miran a él.",
  "acc": "Genaro tarda en contestar. Asiente.",
  "voz": [["NARRADOR", "Menos de un mes después murió el gobernador Rafael Atienza. La Sala buscó a alguien de confianza y lo eligió a él."], ["DIPUTADO", "Corrientes lo necesita, coronel."], ["GENARO", "Lo haré. Por ella y por Corrientes."]],
  "son": "Campanas, pasos, el murmullo de la Sala que se apaga.", "tr": "Corte de vuelta a 1838",
  "ev": [["doc", "Atienza muere el 2/12/1837; Genaro es gobernador provisorio en diciembre de 1837 (dossier; la jura provisoria sería el 14/12)."], ["cit", "«Menos de un mes después», en el tomo 1, cap. 11."], ["rec", "Diálogo adaptado del tomo 1, cap. 11 (el «consejero» pasa a ser un diputado sin nombre)."]]},
 {"act": "V · Juro · 21 de enero de 1838"},
 {"d": 15, "plano": "Vuelta a la casa frente al río. Golpean la puerta: don Carlos, el sastre, con una levita oscura doblada sobre el brazo.",
  "acc": "Genaro se la prueba: le queda un poco grande de hombros. Bernarda le cose el botón que falta.",
  "voz": [["DON CARLOS", "Me enteré de su apuro. Pruébesela."], ["BERNARDA", "Ahora sí."]],
  "son": "La aguja, el río.", "tr": "Corte",
  "ev": [["rec", "Don Carlos y el traje regalado son del tomo 1, cap. 12."], ["doc", "Qué ropa usó realmente para jurar no se sabe (dossier y vestuario)."], ["int", "Esa levita es la misma que lleva, ya gastada, en el capítulo 3."]]},
 {"d": 15, "img": "k08", "plano": "Placa en edición: «21 de enero de 1838». La Sala llena. Genaro, con la levita prestada y la cinta negra, levanta la mano derecha ante el presidente del Congreso. Por las ventanas abiertas mira la gente de la plaza.",
  "acc": "No hay discurso. Jura y se va.",
  "voz": [["NARRADOR", "Veintiuno de enero de 1838. Cinco días tarde."], ["BEDOYA", "¿Juráis proteger la libertad, la independencia y la seguridad de la provincia?"], ["GENARO", "Sí, juro."]],
  "son": "Silencio de sala llena. Una tos. Afuera, un caballo.", "tr": "Corte",
  "ev": [["cit", "Tomo 1, cap. 13: jura ante Ángel Mariano Bedoya, sin discurso. El tomo la fecha el 21/1/1837: el año es un error."], ["doc", "Jura el 21/1/1838, a los 33 años (dossier)."], ["rec", "La fórmula del juramento está escrita para la escena a partir del resumen del tomo."]]},
 {"d": 10, "plano": "El despacho de gobierno, de noche. Cuelga la levita en el respaldo de la silla, con cuidado. Sobre la mesa, el arca de la tesorería, abierta y casi vacía.",
  "acc": "Se sienta. Mira el arca. No dice nada.",
  "voz": [], "son": "Silencio. El río.", "tr": "Corte al amanecer",
  "ev": [["int", "Prepara la escasez del capítulo 3. El arca casi vacía es una imagen, no un dato de enero de 1838."]]},
 {"d": 20, "img": "k09", "plano": "Amanecer sobre la barranca. En la puerta de una imprenta, un hombre entrega una hoja doblada a un chasque, que la guarda en la alforja. Más allá, otros tres chasques galopan en direcciones distintas, hacia toda la provincia.",
  "acc": "Los jinetes se pierden en el horizonte. Placa en edición: «Continuará · 3 · Lo que se reclama».",
  "voz": [["GENARO", "Acepté porque no podía rechazar ningún sacrificio. Seamos una única familia, unida por lazos de amistad y fraternidad."], ["NARRADOR", "El hijo de la viuda gobernaba una provincia tan pobre como él."]],
  "son": "La música por delante, por primera vez a pleno. Galope que se aleja.", "tr": "Fin. El capítulo 3 abre con otro chasque al galope.",
  "ev": [["cit", "Frases de la proclama, en el tomo 1, cap. 13. Falta cotejarlas con el texto original."], ["int", "El chasque que lleva la proclama rima con el que lleva la carta interceptada al comienzo del capítulo 3."]]},
]

EV_ORDER = ["doc", "cit", "int", "rec", "fic"]

STRUCTURES = [
 {"id": "jura", "rec": True, "t": "La jura que no llega", "s": "Abrir el 16 de enero de 1838, con la jura postergada por falta de ropa, y volver atrás pasando de un objeto a otro hasta llegar al 21.",
  "pro": ["Desde el primer minuto hay una pregunta que tira de todo el capítulo: ¿por qué no se presenta?", "El dato más sorprendente del ascenso está documentado: no tenía con qué vestirse.", "La pobreza funciona como suspenso, no como queja. Es el motivo de la levita que pide la Brújula.", "Abre con la vela ante el nicho, que es el cierre del capítulo 1, y termina con chasques al galope, que es el comienzo del capítulo 3."],
  "con": ["Es el tercer capítulo seguido con un salto en el tiempo. Lo atenúa que aquí el presente es breve y el pasado avanza en orden.", "Necesita placas de fecha claras para no perder al público escolar.", "Diez años en siete minutos obligan a elegir: quedan afuera Rivera y la frontera con el Paraguay."]},
 {"id": "lineal", "t": "Lineal: del café a la jura", "s": "Contarlo en orden, desde el comercio de Sañudo hasta la proclama, con placas de año.",
  "pro": ["Es la más clara para un público escolar.", "Sigue directo después del chico del capítulo 1, sin ningún salto."],
  "con": ["Corre el riesgo de parecer un resumen biográfico: un logro detrás de otro.", "Arranca en un comercio, sin tensión, y la anécdota del traje llega recién al final, cuando ya no sorprende.", "Pide más narrador para explicar cada salto."]},
 {"id": "objetos", "t": "Elipsis por objetos, casi sin voz", "s": "Lineal, pero cada salto se cuenta con un objeto que pasa de mano en mano: la vela, la taza, los libros, el cañón, las monedas, la copa, la cinta negra y la levita.",
  "pro": ["Es la más cinematográfica y se adapta bien a cuadros fijos.", "La música manda y el narrador casi desaparece."],
  "con": ["No llega al 40 o 50 % de voz que se pidió para la serie.", "Los ascensos, las fechas y quién es quién quedan confusos.", "Tiene poca tensión: no hay ninguna pregunta que resolver."]},
]

D = [
 {"id": "estructura", "q": "¿Qué estructura usamos para el capítulo 2?", "o": [
  ["jura", "La jura que no llega: abre el 16/1/1838 y vuelve atrás", "La escaleta de esta página está escrita así.", True],
  ["lineal", "Lineal, del café a la jura", "Más clara, menos tensión."],
  ["objetos", "Elipsis por objetos, casi sin voz", "Más poética; no cumple el porcentaje de voz."]]},
 {"id": "traje", "q": "¿Quién le da la ropa para jurar?", "o": [
  ["carlos", "Don Carlos, el sastre del tomo 1, marcado como recreación", "Es la comunidad la que viste a su gobernador. Encaja con la Brújula.", True],
  ["hermanas", "Las hermanas le arreglan un saco viejo del padre", "Más íntimo, pero es invención y contradice al tomo."],
  ["nadie", "No se explica: aparece vestido el día 21", "Es lo más fiel a lo documentado, pero pierde la escena."]]},
 {"id": "ropa16", "q": "¿Qué tiene puesto, o qué ropa se ve, el 16 de enero?", "o": [
  ["uniforme", "Su uniforme gastado, con los codos lustrosos", "Sale del tomo 1 («mi uniforme de granadero») y hace visible el problema.", True],
  ["levita", "Una levita raída de civil", "Más fácil de leer como pobreza, pero se confunde con la levita del día 21."],
  ["nada", "No se ve la ropa: solo las caras de las hermanas", "Más sugerente, pero el espectador no entiende el problema."]]},
 {"id": "logia", "q": "¿Incluimos la fundación de la logia (12/8/1834)?", "o": [
  ["breve", "Sí, 25 segundos, sin símbolos: el nombre «Constante Unión» y el brindis", "Siembra la idea de unión y Constitución que paga en los capítulos 3 y 4.", True],
  ["no", "No: solo una mención del narrador", "Gana tiempo y evita un hecho que es tradición, no documento."],
  ["larga", "Sí, como en el tomo, con el discurso de Genaro", "Fiel al tomo, pero es exposición pura y rompe el ritmo."]]},
 {"id": "regreso", "q": "¿Cómo fechamos el regreso de Buenos Aires?", "o": [
  ["sinfecha", "Sin placa de año: «años después»", "Evita elegir entre el tomo (1826) y el dossier (1823).", True],
  ["1826", "1826, como el tomo 1", "Coincide con el libro, pero probablemente es un error."],
  ["1823", "1823, como el dossier", "Más probable, pero contradice al tomo."]]},
 {"id": "rivera", "q": "¿Qué hacemos con la frontera del Paraguay (1832-1833) y la campaña con Rivera (1836)?", "o": [
  ["fuera", "Quedan afuera", "No están en los tomos y la regla vigente es usar solo los tomos.", True],
  ["mencion", "Una línea del narrador en la elipsis de los ascensos", "Completa la carrera sin escena nueva; hay que autorizar la fuente."],
  ["escena", "Una escena breve de Rivera en 1836", "Prepara la alianza del capítulo 4, pero suma tiempo y una fuente externa."]]},
 {"id": "atienza", "q": "¿Cómo trabajamos a Atienza?", "o": [
  ["sinficha", "Con rostro en la escena de las monedas, sin ficha por ahora", "Aparece una sola vez; si vuelve, se hace la ficha.", True],
  ["ficha", "Hacer ya su ficha a lápiz", "Más continuidad, 2 créditos más."],
  ["espaldas", "Solo de espaldas o fuera de foco", "Evita inventarle una cara, pero le quita peso a su muerte."]]},
 {"id": "cierre", "q": "¿Cómo termina el capítulo 2?", "o": [
  ["chasques", "Los chasques salen con la proclama hacia toda la provincia", "Es la provincia que lo escucha, y empalma con el chasque que abre el capítulo 3.", True],
  ["arca", "Él solo, de noche, frente al arca casi vacía", "Más íntimo y más amargo; adelanta el tema del capítulo 3."],
  ["plaza", "La plaza después de la jura, la gente que se dispersa", "Fiel al tomo 1, cap. 13, pero es un final menos fuerte."]]},
 {"id": "voz", "q": "¿Cuánta voz lleva?", "o": [
  ["40", "Alrededor del 40 %, como está la escaleta", "Dentro de lo pedido para la serie, con la música por delante.", True],
  ["25", "Menos voz, alrededor del 25 %", "Más música e imagen; las fechas se apoyan en placas."],
  ["50", "Más narrador, alrededor del 50 %", "Más didáctico; riesgo de explicar en lugar de mostrar."]]},
 {"id": "cafe", "q": "¿Dejamos la escena del café derramado?", "o": [
  ["si", "Sí: es el único momento liviano y presenta a la comunidad", "Treinta segundos de respiro antes del puerto.", True],
  ["no", "No: arrancar el pasado directamente en el puerto", "Gana tiempo para el combate o las monedas."],
  ["mencion", "Solo una imagen, sin diálogo", "Conserva el respiro en diez segundos."]]},
]

DIFFS = [
 ["Año de nacimiento", "Tomo 1, introducción: 1801. Las edades que da el mismo tomo apuntan a 1804.", "19/9/1804 (varias fuentes); 1801 en otras.", "No se dice el año. Las edades del capítulo siguen 1804."],
 ["Partida a Buenos Aires", "Tomo 1, cap. 5: a los 17 años, en otoño, con lo que ahorró la madre.", "Sin fecha.", "A los 17, sin año."],
 ["Regreso", "Tomo 1, cap. 6: principios de 1826, a los 21.", "Hacia 1823 (Legislatura 2013).", "«Años después», sin placa (decisión 5)."],
 ["Alférez", "Tomo 1, cap. 7: lo nombra Ferré, 12 pesos por mes, bajo Atienza y Virasoro.", "Alférez en 1826 con 12 pesos.", "Coinciden."],
 ["Primer combate", "Tomo 1, cap. 8: a los 23, contra Aguirre y Casco; cifras de bajas.", "Combate en 1827.", "Se usa sin las cifras, que no están cotejadas."],
 ["Los sueldos", "Tomo 1, cap. 9: 17/3/1828, «teniente de 24 años».", "Teniente en 1828; con 1804 tendría 23.", "Sin decir la edad."],
 ["Ascensos", "Los tomos no nombran capitán, sargento mayor ni teniente coronel; solo el «uniforme de granadero».", "Capitán 1829, sargento mayor de Granaderos 1831, teniente coronel 17/11/1833.", "Una línea del narrador en la elipsis del uniforme. Es dato externo a los tomos."],
 ["Frontera con el Paraguay", "No aparece.", "1832-1833.", "Afuera (decisión 6)."],
 ["Logia Constante Unión", "Tomo 1, cap. 10: 12/8/1834, «próximo a cumplir 31», carta patente del Gran Oriente del Uruguay.", "Fecha de tradición, sin documentos; esa obediencia uruguaya es de 1854-1856; con 1804 cumplía 30.", "Escena breve sin la carta patente (decisión 4)."],
 ["Rivera, 1836", "No aparece.", "Pelea con Rivera contra Oribe; derrota de Carpintería.", "Afuera (decisión 6)."],
 ["Muerte de la madre", "Tomo 1, cap. 11: sin fecha, entierro en La Cruz.", "Noviembre de 1837.", "Coinciden."],
 ["Muerte de Atienza", "Tomo 1, cap. 11: «menos de un mes después».", "2/12/1837.", "Coinciden."],
 ["Cómo lo eligen", "Tomo 1, cap. 11: un «consejero» le pide que acepte.", "Gobernador provisorio en diciembre de 1837 (2, 12 o 14/12 según la fuente); el Congreso lo ratifica el 15/1/1838.", "Un diputado sin nombre; sin fecha exacta en pantalla."],
 ["El traje", "Tomo 1, cap. 12: don Carlos, sastre, le regala un traje; jura «dos días después».", "Debía jurar el 16/1/1838 y juró el 21 porque no tenía ropa. Qué se puso, no se sabe.", "Se usan las dos fechas documentadas y don Carlos como recreación (decisión 2)."],
 ["La jura", "Tomo 1, cap. 13: 21/1/1837, a los 32, ante Ángel Mariano Bedoya, sin discurso.", "21/1/1838, a los 33.", "21/1/1838. El año del tomo es un error."],
 ["La proclama", "Tomo 1, cap. 13: cita varios pasajes.", "Sin cotejar con el original.", "Dos frases, marcadas como cita sin cotejar."],
 ["Pelo y ojos", "Tomo 1, cap. 6: rubio, ojos azules, «esbelto y atlético» a los 21.", "Ojos claros probables; rubio sin confirmar; el retrato lo muestra castaño.", "Fichas con pelo castaño claro y ojos muy claros, como las anteriores."],
 ["Tomo 2", "Solo recuerda que fue «el hijo de la viuda», estudiante y dependiente, y que asumió «el gobierno de una provincia pobre pero digna».", "—", "No agrega hechos del ascenso. Confirma el apodo y el tono."],
]

FICHAS = [
 ["img/ficha_genaro_joven.jpg", "Genaro a los 21 (nueva)", "Del puerto al primer combate. Hecha a partir de la ficha adulta del capítulo 1."],
 ["img/ficha_hermanas_1838.jpg", "Bernarda, Bárbara y Margarita en 1838 (nueva)", "De luto, con talle natural de fines de los años treinta, no el talle imperio de 1811."],
 ["../storyboard-cap2-lapiz/img/f_genaro.jpg", "Genaro a los 33, de civil (capítulo 3)", "Se reutiliza para 1837 y 1838."],
 ["../storyboard-flashback/img/ficha_madre.jpg", "María Paula (capítulo 1)", "Se reutiliza envejecida en el puerto."],
 ["../storyboard-cap2-lapiz/img/f_ferre.jpg", "Pedro Ferré (capítulo 3)", "En 1826 tiene 38: hay que rejuvenecerlo doce años."],
]

KEYS = {"k01": "La vela ante el nicho, 1838", "k02": "La única chaqueta", "k03": "La Sala espera", "k04": "«Que Dios te haga bueno»", "k05": "El primer combate", "k06": "Un tercio de los sueldos", "k07": "El entierro de la madre", "k08": "Juro", "k09": "La proclama sale a la provincia"}

def mmss(s):
    return f"{s//60}:{s%60:02d}"

t = 0; n = 0; voice_words = 0
units = []
for u in ACTS_AND_UNITS:
    if "act" in u:
        units.append(u); continue
    n += 1
    u = dict(u); u["n"] = n; u["t"] = f"{mmss(t)}–{mmss(t+u['d'])}"; t += u["d"]
    for _, line in u["voz"]:
        voice_words += len(re.findall(r"\w+", line))
    units.append(u)
TOTAL = t
VOICE_S = round(voice_words / 2.4)  # ritmo de narración pausada
VOICE_PCT = round(100 * VOICE_S / TOTAL)

data = {"U": units, "S": STRUCTURES, "D": D, "DIFFS": DIFFS, "FICHAS": FICHAS, "KEYS": KEYS}

html = open(os.path.join(HERE, "page.tpl.html")).read()
html = (html.replace("/*BASECSS*/", BASE_CSS)
            .replace("__DATA__", json.dumps(data, ensure_ascii=False))
            .replace("__TOTAL__", mmss(TOTAL)).replace("__NUNITS__", str(n))
            .replace("__VOICE__", f"{VOICE_PCT} %").replace("__VOICES__", mmss(VOICE_S))
            .replace("__NDEC__", str(len(D))))
open(os.path.join(HERE, "cap2-gobernador.html"), "w").write(html)
print("OK", n, "momentos", mmss(TOTAL), "voz", voice_words, "palabras ≈", mmss(VOICE_S), f"({VOICE_PCT} %)")
