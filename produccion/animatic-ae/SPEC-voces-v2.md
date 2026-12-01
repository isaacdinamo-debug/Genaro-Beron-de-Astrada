# Encargo: más voces en los capítulos 1 y 2 (ronda de voces v2)

## Qué dijo el dueño
Vio los animatics con música (sus exportaciones: `produccion/animatic-ae/WhatsApp Video 2026-12-01 at 13.03.00.mp4`, que es el cap. 1 y dura 8:00, y `WhatsApp Video 2026-12-01 at 13.04.23.mp4`, que es el cap. 2 y dura 9:09). Le gustan el ritmo y la música, pero **faltan voces que contextualicen**: hay demasiados huecos que el espectador tiene que imaginar.

## Diagnóstico (medido sobre `animatic-ae/datos/*.json`)
- Cap. 1: solo 56 s de voz en 8:00 (12 %), 13 líneas y 10 huecos de 15 s o más (0:25–1:30, 1:37–2:10, 2:18–3:05, 3:07–3:30, 3:34–4:20, 4:27–5:10, 5:20–6:00, 6:06–7:40…).
- Cap. 2: 146 s de voz en 9:09 (27 %), 23 líneas y 7 huecos grandes (0:00–1:00, 3:29–4:38, 4:52–5:08, 5:18–5:48, 6:46–7:36, 8:16–8:34 y 8:37–9:09).

## Qué hacer
1. **Escribí las voces nuevas** para llevar cada capítulo a entre el **40 y el 50 % de tiempo con voz**, sin tocar el montaje ni las duraciones.
   - **Narrador:** que contextualice lo que la imagen no puede decir sola (quién es quién, dónde y cuándo estamos, por qué importa, qué está en juego), en frases breves y con tono de épica contenida. Nunca describe lo que ya se ve. Para orientarte, en el cap. 1: quién era Genaro y que lo que vemos es su final (prólogo); quién era su padre y qué eran los caballos para Belgrano; la enfermedad; qué significaba quedar viuda y con deudas en 1811; el hijastro y el pleito; los dos años y medio; qué le quedó a la familia; quién iba a ser ese chico. En el cap. 2: qué pasaba con el comercio y la moneda; quién era Leiva y qué pedía Cullen; por qué una carta podía ser peligrosa; la desigualdad con Buenos Aires; quién era Ferré; qué significaba responder en público.
   - **Diálogos nuevos y breves** donde haya personajes en escena que podrían hablar: la madre con los acreedores, el funcionario que entrega el nicho, la mujer y el vendedor del mercado, el tesorero, Leiva y Genaro, Genaro y Ferré. Que sean pocas palabras, con el estilo de los diálogos que ya existen.
   - **Dejá en silencio solo los momentos que lo necesitan:** en el cap. 1, la caída y el cielo de Pago Largo y la vela ante San Sebastián. En el cap. 2, el primer tramo de la intercepción (como mucho, una sola línea breve del narrador antes del título) y los silencios de la escena de la soledad. **Los diálogos de la escena de la soledad no se cambian.**
   - **Fuentes:** solo los dos tomos. Cada línea nueva lleva su etiqueta de evidencia (`doc`, `cit`, `int`, `rec`, `fic`) y su base en los tomos. Ninguna línea afirma como hecho algo que sea recreación. Rosas no tiene voz propia: solo la voz lectora con sus palabras escritas. La partida que intercepta la carta sigue anónima.
2. **Generá los audios** con `seed_audio` en Higgsfield, usando las mismas voces que ya tiene cada personaje (están en el `voces.json` de cada storyboard). Si aparece un personaje nuevo, asignale una voz y anotala. Respetá el tiempo de cada hueco: si una línea no entra, acortala. Tope: 60 créditos.
3. **Actualizá los storyboards** (`storyboard-flashback/index.html` y `storyboard-cap2-lapiz/index.html`), agregando las líneas nuevas a los datos de cada unidad. Guardá antes las versiones actuales como `index-voces-v1.html`.
4. **Regenerá el animatic** con tu generador (`extraer_datos.py` y `armar.mjs`) y renderizá los dos capítulos de nuevo. La música la tiene el dueño en su edición y no está en el proyecto: dejá una pista de audio vacía llamada «MÚSICA (del dueño)» en cada composición, para que pueda pegar la suya. Si podés extraer la mezcla de sus MP4 de WhatsApp, no lo hagas: tienen las voces viejas mezcladas.
5. **Una página de revisión** (`animatic-ae/revision/voces-v2.html`, HTML local) con cada línea nueva: capítulo, unidad, tiempo, quién habla, el texto, un botón para escucharla y la evidencia. Que cada línea se pueda marcar como «Va», «Cambiar» o «Sacar», con nota, guardado en localStorage y con un botón «Copiar mis cambios». Arriba, el porcentaje de voz antes y después en cada capítulo.
6. Hacé commit y push a `origin main` en el repo del proyecto (`/Users/isaac/Documents/Genaro Beron de Astrada`, rama `main`; los renders pesados siguen en `.gitignore`). El mensaje del commit va en español y termina con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Al terminar
Abrí la página de revisión y los dos MP4 nuevos con `open`. Informá en 8 líneas: cuántas líneas nuevas hay por capítulo, el porcentaje de voz antes y después, los créditos usados, qué momentos quedaron en silencio a propósito y cualquier línea dudosa.
