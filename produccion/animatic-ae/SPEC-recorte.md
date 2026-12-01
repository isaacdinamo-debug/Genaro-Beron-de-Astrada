# Encargo: recortar los dos capítulos para que fluyan, y subir un poco las voces

## Pedido del dueño
Los dos capítulos se sienten muy extensos y hay partes que se alargan mucho. Quiere que sean más fluidos: **recortar entre 1:30 y 2:00 de cada uno**. El cap. 1 tiene que pasar de 8:00 a entre 6:00 y 6:30, y el cap. 2, de 9:09 a entre 7:00 y 7:40 con el final A. Después, **volver a renderizar** y **subir un poquito las voces** (la música sigue por delante, pero las voces se tienen que entender mejor).

## Cómo recortar
1. **Primero un mapa de recorte**, en `animatic-ae/revision/recorte.html` (HTML local): por cada unidad, su duración actual, la nueva, qué se recorta y por qué (planos que se sostienen sin información nueva, silencios largos sin función, insertos repetidos, transiciones lentas). Cerrá ese documento antes de tocar el montaje y seguilo.
2. **Criterios:**
   - Acortá antes de eliminar: la mayoría de las unidades pueden perder entre un 20 y un 40 % sin perder sentido.
   - Ninguna línea de voz queda cortada ni pisada. Si una línea sobra porque la imagen ya dice lo mismo, se puede sacar, pero anotalo en el mapa.
   - Respetá los momentos clave, que pueden acortarse un poco pero no desaparecer. Cap. 1: Silva y la caída, el cielo y el raccord de los ojos, la muerte del padre, la carta de la madre, el nicho y la vela ante San Sebastián. Cap. 2: la intercepción de apertura con su corte antes del lacre, «Meses antes», la caja y el mercado, Leiva y el pedido de la carta, el regreso a la intercepción con el montaje paralelo, la escena de la soledad (con sus diálogos intactos), la respuesta del 1/12/1838 y el final A.
   - En el cap. 2, de los tres hilos de escasez repetidos (cueros, monedas y fila), quedate con la progresión más clara y sacá las repeticiones que no suman.
   - La música es la del dueño, separada, y está sincronizada con el montaje original. **Al recortar, la música no puede saltar ni cortarse de golpe.** Hacé los cortes de música en lugares musicalmente razonables (finales de frase o cambios de sección, que podés detectar con un análisis de energía o de tiempos) y con fundidos cruzados de entre 0,5 y 1,5 s. Si la música no admite un corte en un lugar, mové el corte de imagen o compensá en otra unidad. Explicá en el mapa cómo resolviste la música.
3. **Las voces:** subilas entre 2 y 3 dB respecto del render anterior (en el cap. 2, donde quedaron más bajas, hasta 4 dB si hace falta para que se entiendan), sin que pasen por encima de la música. El loudness integrado final sigue en torno a −16 LUFS.
4. **Aplicá el recorte en los datos** (`datos/cap1.json`, `cap2.json`), para que el generador siga siendo la fuente de verdad. Si tenés que tocar los storyboards HTML, guardá antes la versión actual. Regenerá el .aep, los subtítulos (quemados y .srt) y los renders de los dos capítulos en 1080p y 720p, y de los tres finales. Guardá los renders anteriores en `render/anterior/`, para poder comparar.
5. Actualizá el paquete entregable y verificá que no falte ningún recurso. Commit y push al repo del proyecto. El mensaje del commit va en español y termina con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Al terminar
Abrí los dos MP4 nuevos y el mapa de recorte con `open` e informá en 8 líneas: las duraciones nuevas, qué se recortó en cada capítulo, cómo quedó la música en los cortes, cuántos dB se subieron las voces y si alguna voz se sacó.
