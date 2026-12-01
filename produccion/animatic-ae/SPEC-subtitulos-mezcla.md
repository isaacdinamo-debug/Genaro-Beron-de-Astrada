# Cambio de criterio antes del render final: subtítulos grandes y música por delante

El dueño pidió, para el animatic de los dos capítulos:

1. **Subtítulos** de todas las voces (narrador, diálogos y voz lectora), **grandes y bien legibles**.
   - Quemados en el video y, además, como archivos `.srt` aparte (`render/cap1_hijo_de_la_viuda.srt` y `cap2_lo_que_se_reclama.srt`, más los de los tres finales), con el texto exacto de cada línea de voz y sus tiempos reales (la entrada de la capa más la duración audible, sin el silencio inicial de cada MP3).
   - Tamaño grande: cerca del 5 % del alto del cuadro en 1080p (unos 52 a 56 px de cuerpo). Sans legible (Helvetica Neue o Avenir de macOS), blanco con contorno o sombra oscura suave, o una franja semitransparente detrás. Que se lean bien sobre el lápiz blanco. Máximo dos líneas de unos 42 caracteres; si una línea de voz es larga, partila en dos subtítulos sucesivos. Centrados abajo, dentro del área segura.
   - Quién habla: en los diálogos, el nombre del personaje no va; usá un guion de diálogo al inicio cuando cambia el hablante en el mismo subtítulo. La voz lectora (cartas) va en cursiva.
   - Que los subtítulos sean capas de texto editables en el .aep, generadas desde los datos por el generador (`build_animatic.jsx` / `armar.mjs`), en una carpeta y un grupo de capas «SUBTÍTULOS» que se puedan apagar.
2. **Más protagonismo para la música:** las voces tienen que quedar **un poco por debajo de la música**. En lugar del ducking fuerte que te pedí antes (8 a 10 dB), usá uno leve, de 2 a 3 dB como máximo, o ninguno, y bajá el nivel de las voces para que la música se perciba por delante, sin que las voces se pierdan del todo (para eso están los subtítulos). Como guía: música a nivel completo y voces unos 3 a 4 dB por debajo del pico de la música en los tramos con voz. Ajustalo de oído o con medición y explicá los valores finales. Mantené el loudness integrado general en torno a −16 LUFS.
3. Aplicalo en el render final que ya estás preparando (voces v2 con la música separada): los dos capítulos en 1080p y 720p, los tres finales y el paquete entregable con el .aep regenerado. Verificá que no falte ningún recurso.
4. Commit y push de scripts, `.srt` y cambios livianos al repo del proyecto. Mensaje del commit en español, terminado en `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

Al terminar, abrí los dos MP4 con `open` e informá en 8 líneas: el estilo y tamaño de los subtítulos, los niveles finales de voz y música, el loudness, los restos de voces viejas si los hay y el estado del entregable.
