# Encargo: PDF del storyboard y el guion actualizados (capítulos 1 y 2)

Escribí en español rioplatense neutro. Trabajá en el repo del proyecto `/Users/isaac/Documents/Genaro Beron de Astrada/` (rama `main`), dentro de `produccion/storyboard-pdf/`. No cambies los storyboards, el animatic ni los datos: solo léelos. **No incluyas ninguna mención a IA** en el PDF (decisión del dueño).

## Qué quiere el dueño
Un PDF nuevo con **el storyboard y las últimas actualizaciones del guion y de las imágenes**, que reemplace al anterior. **Hay que borrar el PDF anterior y dejar solo esta versión.**

## Fuente de verdad (lo más reciente)
- **Datos del animatic**: `produccion/animatic-ae/datos/cap1.json` y `cap2.json`. Tienen las unidades, los tiempos, los cuadros y todas las voces, incluidas las 57 líneas nuevas de la ronda de voces v2. **En este momento otro agente está recortando los dos capítulos** (de 8:00 a unos 6:15 y de 9:09 a unos 7:20) y va a actualizar esos JSON y hacer un commit con un mensaje que habla de recortar. Antes de empezar, mirá `git log` y los JSON:
  - si el recorte ya está, usá esos tiempos;
  - si todavía no, armá todo igual con los datos actuales, dejá el generador listo para volver a correrlo y avisalo en el informe. Cuando el recorte termine te voy a pedir que lo regeneres.
- **Storyboards** (imágenes y textos de cada unidad: plano, acción, sonido, transición y evidencia): `produccion/storyboard-flashback/index.html` (cap. 1, «El hijo de la viuda») y `produccion/storyboard-cap2-lapiz/index.html` (cap. 2, «Lo que se reclama», v7, final A), con su `guion_cap2_v7.json` y los finales B y C en `finales_alternativos`. Las imágenes están en sus carpetas `img/`, y los originales de mejor calidad en `img/originales/` cuando existen.
- **Fichas de personaje**: las de cada storyboard (`img/ficha_*.jpg`).

## Qué tiene que tener el PDF
- **Formato apaisado A4**, pensado para leer un storyboard: cuadros grandes.
- **Portada**: «El héroe olvidado» (la marca), la serie «La decisión de Genaro», capítulos 1 y 2, la fecha de la versión y la duración de cada capítulo.
- **Página de lectura**: cómo leer el storyboard y las etiquetas de evidencia (documentado, citado sin cotejar, interpretación, recreación, ficticio), y la estructura de cada capítulo en bloques (prólogo e infancia; apertura, «Meses antes», regreso y desenlace).
- **Elenco**: las fichas de personaje con una línea cada una.
- **Storyboard por capítulo**: cada unidad con su número, código de tiempo, el o los cuadros a lápiz en tamaño grande (dos o tres unidades por página como máximo), plano, acción, **todas las voces con quién habla** (las nuevas incluidas), sonido, transición y las etiquetas de evidencia. Separadores de bloque o acto.
- **Anexo**: los finales B y C del cap. 2, con sus cuadros.
- **Imágenes**: buena calidad para imprimir, pero el PDF tiene que poder mandarse. Apuntá a menos de 60 MB (por ejemplo, JPG de unos 1400 px de ancho con calidad 80).
- Numeración de páginas y encabezado discreto.
- Usá el mismo lenguaje visual que el resto del proyecto: papel blanco, grafito, serif de época en los títulos y sans legible en el texto.

## Cómo
- Escribí un generador reutilizable (`produccion/storyboard-pdf/generar.py` o `.mjs`) que lea los datos, arme un HTML y lo imprima a PDF con Chrome sin interfaz (`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome --headless=new --print-to-pdf`). Así se puede volver a generar cuando cambien los datos.
- Salida: `produccion/storyboard-pdf/Storyboard_La_decision_de_Genaro_caps1-2.pdf`. Copiá una a `produccion/entregables/`.
- **Borrá el PDF anterior** solo después de verificar que el nuevo está bien. Son `produccion/guion/Guion_La_decision_de_Genaro_caps1-2.pdf`, su fuente `produccion/guion/guion_caps1-2_fuente.html` y la copia en `produccion/entregables/`. Si la carpeta `produccion/guion/` queda vacía, borrala. Actualizá los enlaces del `README.md` de la raíz y de `produccion/README.md` para que apunten al PDF nuevo.
- Revisá el PDF: mirá algunas páginas renderizadas con `pdftoppm` (portada, una página de cada capítulo y el anexo) y confirmá que no haya texto cortado, imágenes faltantes ni «TODO».
- Commit y push a `origin main`. El mensaje del commit va en español y termina con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Al terminar
Abrí el PDF con `open` e informá en 8 líneas: la cantidad de páginas, el peso, si usaste los tiempos recortados o los anteriores, qué borraste y cualquier unidad con datos incompletos.
