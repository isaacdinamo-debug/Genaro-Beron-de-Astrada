# Encargo: rescatar la música del dueño y renderizar los capítulos con voces v2 y música

## Situación
La música del dueño solo existe mezclada con las voces viejas, en sus dos exportaciones: `animatic-ae/WhatsApp Video 2026-12-01 at 13.03.00.mp4` (cap. 1, 8:00) y `WhatsApp Video 2026-12-01 at 13.04.23.mp4` (cap. 2, 9:09). Las duraciones son iguales a las de nuestras composiciones, así que la música ya está sincronizada con el montaje. El dueño quiere avanzar con eso.

## Qué hacer
1. **Separá la música de las voces** de cada exportación con un separador de fuentes de buena calidad, como Demucs (`htdemucs` o `htdemucs_ft`, en modo dos pistas: voces y el resto). Si no está instalado, instalalo en un entorno virtual dentro de `animatic-ae/.venv-musica/` (agregalo a `.gitignore`). Si Demucs no se puede usar, probá otro separador libre y explicá cuál usaste.
   - Extraé el audio original sin recomprimir más de lo necesario (WAV de 48 kHz).
   - Guardá las pistas de música resultantes en `animatic-ae/musica/cap1_musica.wav` y `cap2_musica.wav`.
   - **Verificá que la separación funcionó**: escuchá o analizá unos tramos donde antes había voces viejas (por ejemplo, la línea de Silva en el cap. 1, cerca del 0:15, y la escena de la soledad en el cap. 2). Si quedan restos audibles de las voces viejas, informalo con los tiempos.
2. **Ponela en la pista «MÚSICA (del dueño)»** de cada composición, alineada desde el cuadro 0, y aplicá **ducking**: bajá la música unos 8 a 10 dB mientras suena cualquier voz, con rampas de unos 0,3 s. Si en algún tramo la música original tenía una intención clara (un golpe o una entrada), no la tapes con el ducking más de lo necesario. Hacelo desde el generador (`build_animatic.jsx` / `armar.mjs`) para que sea regenerable.
3. **Renderizá los dos capítulos completos** con voces v2 y música (1080p, más versiones livianas de 720p para compartir) y los tres finales del cap. 2 con su entrada. Mantené el nivel general alrededor de −16 LUFS integrados (adecuado para web y YouTube) y verificalo con ffmpeg `loudnorm`/`ebur128`.
4. **Actualizá el paquete entregable** `produccion/entregables/Beron_animatic_AE_caps1-2/` (con la música en `(Footage)/musica/`, el .aep regenerado con rutas relativas y los renders nuevos), volvé a verificar que no falte ningún recurso y regenerá el zip.
5. Las pistas de música separadas **son material del dueño**: van al entregable, pero **no** a git si pesan más de 50 MB (en ese caso, a `.gitignore`). Hacé commit y push a `origin main` de los scripts y cambios livianos. El mensaje del commit va en español y termina con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Al terminar
Abrí los dos MP4 nuevos con `open` e informá en 8 líneas: qué separador usaste, cómo quedó la separación (restos de voces viejas, con tiempos si los hay), el ducking aplicado, el loudness final, el peso de los archivos y el estado del paquete entregable.
