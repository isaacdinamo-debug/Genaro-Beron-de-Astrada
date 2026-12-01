# Encargo: animatic en After Effects de los capítulos 1 y 2

Escribí en español rioplatense neutro. Trabajá dentro de `/Users/isaac/Documents/Beron de Astrada - Produccion/` (es un repo git con remoto privado en GitHub). Creá todo lo nuevo en `animatic-ae/` y no modifiques los storyboards existentes. **Al terminar, hacé commit y push a `origin main`.** El mensaje del commit va en español y termina con la línea `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Objetivo
Pasar los dos storyboards a lápiz con voces a un **animatic en Adobe After Effects 2026** (instalado en `/Applications/Adobe After Effects 2026/`, con `aerender` ahí mismo; también está Media Encoder 2026). El dueño quiere el proyecto `.aep` para abrirlo y ajustarlo, y además un video renderizado para verlo de corrido.

- **Capítulo 1** («El hijo de la viuda», versión en flashback): `storyboard-flashback/index.html`, con sus `img/` y `audio/`. Los tiempos, las imágenes y los audios por unidad están en los datos del `<script>` de ese HTML.
- **Capítulo 2** («Lo que se reclama», versión 7, final A «Las lanzas en el horizonte»): `storyboard-cap2-lapiz/index.html` (que ahora es la versión 7) y `storyboard-cap2-lapiz/guion_cap2_v7.json`. Usá el final A como final principal y, si es fácil, armá los finales B y C como composiciones aparte.

Antes de empezar, mirá `/Users/isaac/Documents/EducaPlay/EducaPlay-After-Effects` (`README.md`, `AGENTS.md`, `ae/`, `motor/`, `docs/`): el dueño ya tiene ahí herramientas y convenciones para generar y renderizar en After Effects. Reutilizá lo que sirva (cómo se ejecuta ExtendScript, cómo se renderiza) y no lo modifiques.

## Qué construir
1. **Un generador en ExtendScript** (`animatic-ae/build_animatic.jsx`), más un JSON por capítulo con los datos extraídos de los HTML (unidad, entrada y salida en segundos, imágenes, audios con su desplazamiento, placas de texto y transición). Escribí también un script que extraiga esos JSON de los HTML, para que se puedan regenerar si cambian los storyboards.
2. **Un proyecto** `animatic-ae/Beron_animatic.aep` con:
   - una composición por capítulo, en 1920×1080, 24 fps, con la duración real del capítulo;
   - las imágenes de cada unidad como capas con su entrada y salida (si una unidad tiene dos cuadros, que dividan su tiempo), con un movimiento lento de cámara sutil (Ken Burns del 100 % al 106 % y un leve desplazamiento) y fundidos o cortes según la transición del guion;
   - los audios de voz en capas aparte, en su tiempo;
   - las placas (fechas, títulos, «Continuará») como capas de texto en tipografía serif sobre papel blanco y tinta negra, nunca generadas como imagen;
   - una carpeta del proyecto por capítulo (imágenes, audio, placas) y marcadores de composición con el número y el nombre de cada unidad, para poder navegar e intervenir;
   - una pista guía opcional de cuadrícula o código de tiempo, apagada por defecto.
3. **Render**: un MP4 H.264 por capítulo (`animatic-ae/render/cap1_hijo_de_la_viuda.mp4` y `cap2_lo_que_se_reclama.mp4`) con `aerender` o Media Encoder. Si el render H.264 directo no está disponible, renderizá a ProRes o .mov y convertí con `ffmpeg` si está instalado.
4. **README** en `animatic-ae/` que explique cómo regenerar el animatic y cómo intervenir el proyecto.

## Cómo ejecutar After Effects
Usá lo que haga el repo de EducaPlay. Si no hay nada, probá `osascript -e 'tell application "Adobe After Effects 2026" to DoScriptFile "<ruta>"'`. Si After Effects pide algún permiso o diálogo que no puedas resolver, frená y explicá exactamente qué tiene que hacer el dueño (por ejemplo, habilitar «Permitir que los scripts escriban archivos»).

## Archivos grandes
Los MP4 y el `.aep` pueden ser pesados. Si un archivo supera los 90 MB, no lo subas a git: agregalo a `.gitignore` y decilo en el informe, porque GitHub rechaza archivos de más de 100 MB.

## Al terminar
Abrí los MP4 con `open` e informá en 10 líneas: la duración de cada capítulo, qué hiciste con los finales B y C, cómo se ejecutó After Effects, el peso de los archivos, qué quedó en git y cualquier problema de sincronización entre audio e imagen.
