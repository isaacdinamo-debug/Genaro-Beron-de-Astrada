# Encargo: mapa conceptual interactivo de los involucrados y la geopolítica (HTML local, un solo archivo)

Escribí en español rioplatense neutro. Trabajá dentro de `/Users/isaac/Documents/Genaro Beron de Astrada/produccion/mapa-involucrados/` (es la misma carpeta que `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/mapa-involucrados/`). Podés leer todo el proyecto, pero no modifiques nada fuera de esa carpeta. Al terminar, commiteá y pusheá SOLO esa carpeta en el repo del proyecto (`git add produccion/mapa-involucrados && git commit && git push`). Nunca incluyas las bajas pendientes de `archivo-valdes-beron/`.

## Para qué
El dueño (Isaac) estudia la historia de Genaro Berón de Astrada (gobernador de Corrientes, muerto en Pago Largo el 31 de marzo de 1839) para una serie de 4 capítulos. Escuchó en el cuaderno de NotebookLM un debate generado sobre la geopolítica (Corrientes frente a Rosas y los federales) y quiere profundizar. Pide un **mapa conceptual interactivo**, fácil de leer y para compartir, que permita explorar a todos los involucrados en la causa de Berón y su contexto.

## Contenido
1. **Personas**: Berón, Rosas, Echagüe, Ferré, Rivera, Lavalle, Cullen, Estanislao López, Urquiza, Juan Madariaga y otros jefes de Pago Largo (Ramírez Chico, Olazábal, López Chico, Justino Silva), Falcón y Suárez, Gauna, Araujo, Garrido, Romero, etc. Para cada una: nombre, fechas si constan, **posición filosófica y política** (unitario, federal, federal doctrinario/constitucionalista, liberal…), **rol**, y **vínculos** (alianza, enemistad, a quién respondía, parentesco, correspondencia interceptada…).
2. **Conflicto internacional**: Francia (bloqueo francés del Río de la Plata desde 1838, por qué, Leblanc, el Pacto/alianza con Rivera y los emigrados, Convención Mackau de 1840 como desenlace posterior), Gran Bretaña si aparece, **Brasil a fondo** (Imperio, Guerra de los Farrapos/República Riograndense, intereses sobre el Uruguay y los ríos, por qué no le quedó otra que buscar aliados y cómo fueron esas alianzas), la Banda Oriental (Rivera contra Oribe), Paraguay, la Confederación Peruano-Boliviana si aparece en las fuentes.
3. **Temas**: aduana y libre navegación de los ríos, Ley de Aduana de 1835, constitución nacional, bloqueo, la carta interceptada, la alianza con Rivera, la conspiración contra Berón, Pago Largo.

## Fuentes (en este orden de autoridad)
- Los dos tomos: `libros/*.md` (obra narrativa, no prueba histórica: marcalo así).
- `analisis/resumenes-cuaderno/*.md` (11 resúmenes del cuaderno de Gemini con su consulta).
- Gómez 1939: `Beron de Astrada - Hernan F Gomez 1939/gomez-1939-ocr.txt` (la fuente documental más rica, con cartas).
- Palma 1939: `Pago Largo Federico Palma  /transcripcion-literal.md` y `analisis.md` (ojo: carpeta con dos espacios al final).
- Instituto Histórico 2013: `Genaro Beron de Astrada  instituto historico/transcripcion-literal.md` y `analisis.md`.
- `docs/Brujula_creativa_Beron_de_Astrada.md` y el dossier `/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/memory/dossier-beron.md` (errores de los tomos, cronología).
- **El debate de audio** del cuaderno de NotebookLM (https://notebook.google.com/notebook/4a595c2f-e484-4c44-9295-65eb1264fc53, en Studio, el resumen de audio en formato «Debate» sobre Corrientes y los federales). Intentá conseguirlo así: abrí el cuaderno en el navegador de Orca (`orca tab create`, `orca goto`, `orca snapshot --interactive`, `orca click`), y si el menú del audio permite descargarlo, bajalo y transcribilo (hay ffmpeg; si no hay whisper, podés instalar en una carpeta temporal fuera de las del proyecto con `mktemp -d`, por ejemplo `pip install openai-whisper` en un venv, y borrarla al final). Si no se puede, usá el chat del cuaderno para pedirle los argumentos del debate y la lista de actores con sus citas. Lo que salga **solo** del debate o del chat del cuaderno va marcado como «viene del debate generado por IA, sin verificar» hasta que lo respalde una fuente del proyecto.
- No uses internet para datos nuevos salvo para chequear algo dudoso; si lo hacés, marcá la fuente externa como tal.

## Etiquetas de evidencia (obligatorias en cada dato y cada vínculo)
- **doc**: documento de época citado (carta, decreto, parte) en Gómez, Palma o el Instituto.
- **hist**: afirmación de un historiador (Gómez, Palma, Instituto) sin documento a la vista.
- **tomo**: solo lo dicen los tomos (narrativa).
- **ia**: solo del debate o resúmenes generados por IA, sin respaldo.
- **dudoso**: fuentes en conflicto (explicá cuáles; por ejemplo, quién interceptó las cartas: Echagüe según el dossier, gente de López según el tomo 2).
Cada ficha muestra la cita corta y la referencia (archivo y página o capítulo).

## Forma
- **Un solo archivo** `mapa-involucrados.html`, que funcione **sin conexión** (`file://`): nada de CDN ni fuentes externas; JS y CSS en línea. Si usás una librería (por ejemplo un layout de fuerzas), embebela minificada en el archivo; si no, un layout propio en SVG o canvas.
- Grafo con nodos (personas, países/potencias, temas, hechos) y aristas tipificadas (alianza, enemistad, subordinación, correspondencia, conspiración, comercio/interés). Colores por bando: correntinos/antirrosistas, federales rosistas, extranjeros (Francia, Brasil/Farrapos, Uruguay de Rivera/Oribe), neutros. Leyenda clara.
- **Filtros** por bando, país, tema y tipo de vínculo, y por etiqueta de evidencia (por ejemplo ocultar lo «ia»). Buscador por nombre.
- **Recorridos** guiados (botones): «La red de Berón», «El bloqueo francés», «Brasil y los Farrapos», «Camino a Pago Largo» (resaltan una secuencia de nodos con un texto corto por paso).
- Clic en un nodo o vínculo: ficha lateral con nombre, posición política, rol, vínculos, fechas, fuente y etiqueta. En el celular la ficha sale abajo.
- Una sección o pestaña «Brasil a fondo» con un texto breve y ordenado (intereses, por qué necesitó aliados, alianzas), con sus fuentes.
- Una línea de tiempo chica 1835–1840 enlazada con el mapa sería un plus.
- Estética coherente con el proyecto: papel claro, tinta, acento punzó con moderación, tipografía de sistema con serif para títulos. Legible, nada que parezca beta. Sin mencionar IA en la interfaz salvo en la etiqueta de evidencia «ia» (llamala «Debate del cuaderno, sin verificar»).

## Al terminar
Abrilo con `open` y verificá en el navegador de Orca (captura) que carga sin conexión, que los filtros, recorridos y fichas funcionan, y que no hay errores en la consola. Informá en 10 líneas: cuántas personas, actores y vínculos; qué fuentes pesaron más; qué datos quedaron como dudosos o solo del debate; si pudiste usar el audio del debate o no; y el commit.
