# Animatic en After Effects · capítulos 1 y 2

Los dos storyboards a lápiz con voces, pasados a un proyecto de **Adobe After Effects 2026**
(`Beron_animatic.aep`) y renderizados a MP4 para verlos de corrido.

| Composición | Origen | Duración |
|---|---|---|
| `Cap1 · El hijo de la viuda` | `storyboard-flashback/index.html` (versión en flashback) | 8:00 |
| `Cap2 · Lo que se reclama (final A)` | `storyboard-cap2-lapiz/index.html` (guion v7, ronda 6) | 9:09 |
| `Final A/B/C · …` (carpeta *Cap 2 › Finales*) | el objeto `FIN` del mismo HTML | 19 / 18 / 17 s |
| `Comparar · Final X con entrada` | la entrada («Ahora le toca contestar», U49) + el final | 22,6 / 21,6 / 20,6 s |
| `Cap2 · Lo que se reclama (final B)` y `(final C)` | el capítulo hasta la U49 + ese final | 9:08 / 9:07 |

Renders (con `--finales`, también los tres `cap2_final_X_con_entrada`):

- `render/cap1_hijo_de_la_viuda.mp4`, `render/cap2_lo_que_se_reclama.mp4`: 1080p, H.264 CRF 20.
  El grano del lápiz con el Ken Burns pesa unos 50 MB por minuto, así que **no van a git**
  (`.gitignore`); se rehacen con `node animatic-ae/armar.mjs --solo-render`.
- `render/liviano/*_720p.mp4`: 720p, CRF 28, para ver de corrido y compartir. Éstos sí están en git.

## Archivos

| Archivo | Qué es |
|---|---|
| `extraer_datos.py` | Lee el `<script>` de los dos storyboards y escribe `datos/cap1.json` y `datos/cap2.json`. |
| `datos/*.json` | Por unidad: entrada y salida en segundos, cuadros con su tiempo, voces con su desplazamiento, fecha, placa, rótulo, transición y efectos. El cap. 2 trae además los finales. |
| `build_animatic.jsx` | Generador en ExtendScript: arma el proyecto entero desde los JSON. |
| `armar.mjs` | Driver: extrae los datos, maneja After Effects, guarda el `.aep`, saca hojas de contacto y renderiza. |
| `sfx/` | El golpe de tambor (final A) y la pluma (final B), que el storyboard sintetiza en el navegador. `generar_sfx.sh` los rehace con ffmpeg. |
| `revision/` | `log.txt` del armado y `contacto-cap1.jpg` / `contacto-cap2.jpg` (stills sacados del `.aep`). |

## Regenerar

Requisitos: After Effects 2026, Node 22 o más nuevo, Python 3 y ffmpeg/ffprobe. En After Effects,
**Preferencias › Scripting y expresiones › «Permitir que los scripts escriban archivos y tengan
acceso a la red»** tiene que estar tildado (si no, `armar.mjs` dice que AE «no responde»).

```bash
cd "/Users/isaac/Documents/Genaro Beron de Astrada/produccion"
node animatic-ae/armar.mjs                # datos → .aep → hojas de contacto → MP4 de los dos capítulos
node animatic-ae/armar.mjs --finales      # lo mismo y además los tres finales con su entrada
node animatic-ae/armar.mjs --solo-armar   # sólo el .aep (sin render)
node animatic-ae/armar.mjs --solo-render  # sólo el render del .aep que ya está (p. ej. después de ajustarlo a mano)
python3 animatic-ae/extraer_datos.py      # sólo los JSON (avisa si una unidad se estira por la voz o falta un archivo)
```

**Ojo: `armar.mjs` sin `--solo-render` borra y rehace `Beron_animatic.aep`.** Si lo ajustaste a mano,
guardá antes una copia con otro nombre (por ejemplo `Beron_animatic_ajustes.aep`) o renderizá con
`--solo-render`. El driver no cierra un proyecto ajeno abierto en AE: pide que lo cierres.

Cómo maneja After Effects (copiado de `EducaPlay-After-Effects/ae/run.mjs`): AppleScript
`DoScript "$.evalFile(…)"` (no `DoScriptFile`, que no deja escribir archivos); AE no devuelve
valores, así que el script escribe una marca y su LOG en archivos temporales. El render usa
`aerender` con las plantillas por defecto (en AE en español los nombres de plantilla no coinciden) y
ffmpeg lo pasa a H.264 + AAC (CRF 20).

Si cambian los storyboards (otra imagen, otra voz, otra duración), alcanza con volver a correr
`node animatic-ae/armar.mjs`: los tiempos salen del HTML.

## Cómo está armado (y cómo intervenirlo)

El reloj es el mismo del reproductor del storyboard: cada unidad dura lo que dice la escaleta o se
estira si la voz no entra (0,5 s antes de la primera línea, 0,35 s entre líneas, 0,7 s al final).
Si una unidad tiene dos o tres cuadros, se reparten su tiempo en partes iguales o con los pesos `w`
del storyboard. Todo está ajustado al cuadro de 24 fps.

- **Marcadores de composición:** uno por unidad, con su número, su código de tiempo de escaleta y
  el plano (`U07 · 2:10–3:05 — …`), con duración. Doble clic en el marcador para leerlo entero;
  sirven para saltar de unidad en unidad.
- **Capas de imagen** (`U07a · u07a.jpg`): Ken Burns lento del 100 al 106 % con un leve
  desplazamiento que crece con la escala, así nunca se ve el borde. Las unidades con «empuje» del
  storyboard (U27 y U50 del cap. 2, los últimos cuadros de los finales) van al 112 % sin
  desplazamiento. Para cambiar un cuadro: *Reemplazar metraje* sobre el ítem de *Imágenes*.
- **Transiciones:** entre cuadros de una misma unidad, disolvencia de 0,6 s (como el storyboard).
  Entre unidades, lo que dice la transición del guion: «Fundido» → fundido encadenado de 1 s
  («fundido largo»: 2 s); «a negro» → fundido a negro y vuelta (0,5 s si es «breve»); el resto,
  corte. Las unidades `final` funden a negro en su último 1,4 s. **Todos los negros están en una
  sola capa, `NEGRO · fundidos`**: se ajustan moviendo sus fotogramas clave.
- **Voces** (`VOZ · U02 · SILVA`): una capa de audio por línea, en su tiempo. Para mover una línea
  se corre la capa; si se estira una unidad, hay que correr a mano las capas que siguen (o cambiar
  la duración en el storyboard y regenerar).
- **Placas** (*Cap › Placas*): precomposiciones con papel blanco y capas de texto serif en tinta
  negra («Capítulo 2 / Lo que se reclama», «Meses antes», «El hijo de la viuda / Continuará»,
  «Capítulo 3 / El precio»). Se editan con doble clic en el texto. Las **fechas** («31 de marzo de
  1839 · Pago Largo», «Corrientes · hacia 1811», «1838») y el rótulo «Constitución» (U25 del cap. 2)
  son capas de texto en la composición principal, con un halo blanco para leerse sobre el lápiz.
  Tipografía: Cormorant Garamond si está instalada (la del storyboard); si no, Baskerville, y si no,
  Georgia. En esta máquina salió **Baskerville**.
- **Subtítulos** (`SUB · …`): una capa de texto por línea de voz, **apagadas**. Se prenden con el ojo.
- **Guía** (`GUÍA · cuadrícula` y `GUÍA · código de tiempo y unidad`): capas guía apagadas; al
  prenderlas muestran una cuadrícula y el código de tiempo con la unidad actual. Como son capas guía,
  nunca salen en el render.
- **Sonido:** sólo voces y los dos efectos de los finales (tambor y pluma). Los ambientes de la
  columna «Sonido» del storyboard no tienen archivo todavía.

## Finales del capítulo 2

La composición principal usa el **final A** («Las lanzas en el horizonte», recomendado), que en el
storyboard ya son las unidades 50 y 51. Los finales **B** («La respuesta que llega») y **C** («La
cinta») están en *Cap 2 › Finales*, cada uno en tres formas: el final solo, el final con su entrada
para comparar, y el capítulo completo con ese final. Para cambiar de final en el render:

```bash
"/Applications/Adobe After Effects 2026/aerender" -project animatic-ae/Beron_animatic.aep \
  -comp "Cap2 · Lo que se reclama (final B)" -output /tmp/cap2_finalB.mov
```

## Archivos grandes

El `.aep` sólo referencia las imágenes y audios de los storyboards (no los copia) y pesa unos 5 MB:
va a git. Los MP4 de 1080p superan los 90 MB y están en `.gitignore` (GitHub rechaza archivos de más
de 100 MB); las versiones `render/liviano/` quedan por debajo y sí se suben. También se ignora la
carpeta «Beron_animatic.aep registros» que deja aerender.

## Paquete entregable (para abrir el proyecto en otra computadora)

```bash
node animatic-ae/empaquetar.mjs              # recursos + .aep + verificación + render + .zip
node animatic-ae/empaquetar.mjs --sin-render # igual, copiando los MP4 de animatic-ae/render
```

Arma `entregables/Beron_animatic_AE_caps1-2/` y su `.zip` (fuera de git, por el peso): un
`Beron_animatic.aep` regenerado con `build_animatic.jsx` que sólo apunta a archivos del paquete
(`(Footage)/cap1|cap2/imagenes|audio` y `(Footage)/finales_cap2/A|B|C`, con las imágenes en su
original de alta resolución), los MP4 en `Render/`, los scripts y datos en `Scripts/` y un `LEEME.txt`
(copia en `animatic-ae/LEEME_entregable.txt`). Antes de comprimir, copia el paquete a una carpeta
temporal, esconde el original y abre la copia en After Effects: si un recurso falta o apunta fuera
de la copia, no sigue. Las fuentes (Baskerville y Helvetica Neue de macOS) no se incluyen por licencia.

## Voces v2 (1/12/2026)

Ronda de voces que lleva cada capítulo de 12 % y 27 % de tiempo con voz a 47 % (cap. 1: +36 líneas;
cap. 2: +21), sin tocar el montaje ni las duraciones. Todo está en `voces-v2/`:

| Archivo | Qué hace |
|---|---|
| `voces-v2/lineas.py` | Las líneas nuevas: unidad, segundo de entrada (`at`), quién, texto y evidencia en los tomos. |
| `voces-v2/generar.py` | Las genera con `seed_audio` en Higgsfield (0,5 créditos por línea) con la voz de cada personaje. `--plan` muestra qué haría; `--rehacer <id>` rehace una. |
| `voces-v2/recortar.py` | Recorta el silencio final que deja seed_audio (el original queda en `audio/raw/*_original.mp3`). |
| `voces-v2/encajar.py` | Mide los MP3, comprueba que ninguna unidad se estire y, con `--escribir`, agrega las líneas a los dos `index.html` (las versiones anteriores quedaron como `index-voces-v1.html`). |
| `voces-v2/pagina.py` | Arma `revision/voces-v2.html`: cada línea con su audio, su evidencia y los botones Va / Cambiar / Sacar. |

Para cambiar una línea: editala en `lineas.py`, `generar.py --rehacer <id>`, `recortar.py`,
`encajar.py --escribir`, `pagina.py` y `node animatic-ae/armar.mjs`.

Las líneas nuevas llevan `at`: no entran antes de ese segundo de la unidad (el reproductor del
storyboard y `extraer_datos.py` lo respetan). Cada composición tiene además una capa de audio
**«MÚSICA (del dueño)»**: un segundo de silencio en bucle que dura todo el capítulo, para reemplazarlo
con la música (Alt/Opción + arrastrar el archivo sobre la capa) o pegarla en una capa nueva.
