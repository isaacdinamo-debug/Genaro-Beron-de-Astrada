# Encargo: renumerar «Lo que se reclama» como capítulo 3

La serie pasa a tener cuatro capítulos (decisión del dueño, 4/12/2026): 1 «El hijo de la viuda», 2 nuevo (cómo Genaro llega a gobernador, en desarrollo), 3 «Lo que se reclama» (el ex capítulo 2) y 4, el final (en maqueta). Repo del proyecto: /Users/isaac/Documents/Genaro Beron de Astrada (rama main). Repo del sitio: /Users/isaac/Documents/Genaro Beron de Astrada/sitio (git propio, publica en GitHub Pages con cada push). Español rioplatense neutro y ninguna mención a IA.

Hacé que todo lo de «Lo que se reclama» diga capítulo 3, sin cambiar su contenido:
1. **Storyboard** (produccion/storyboard-cap2-lapiz/index.html y su guion JSON): título y placas «2 · Lo que se reclama» → «3 · Lo que se reclama». La placa final «Continuará · 3 · El precio» pasa a «Continuará · 4» (el título del capítulo 4 todavía no está decidido: dejá solo el número, o «Continuará» y el número). En el capítulo 1, si su placa final anuncia el capítulo siguiente, que anuncie el 2 sin título. No renombres carpetas ni archivos, para no romper rutas; anotá en los README que la carpeta storyboard-cap2-lapiz es el capítulo 3.
2. **Animatic** (produccion/animatic-ae/): los datos, el nombre de la composición y las placas. Regenerá el .aep y volvé a renderizar el capítulo (1080p, 720p y los tres finales) con el nombre nuevo, cap3_lo_que_se_reclama*.mp4 y .srt. Después de verificar los nuevos, borrá los renders con el nombre viejo (regla del dueño: queda solo la última versión). Actualizá el paquete entregable y verificá que no falte ningún recurso. Si el capítulo 1 tiene una placa con el anuncio del siguiente, renderizalo también.
3. **PDF del storyboard** (produccion/storyboard-pdf/generar.py): portada «capítulos 1 y 3» o la que corresponda con la numeración nueva, y el capítulo de «Lo que se reclama» como capítulo 3. Regeneralo y reemplazá el anterior (en entregables también).
4. **Sitio**: en content/serie.json y en las páginas, la serie tiene 4 capítulos. Mostrá el 1 y el 3 con sus videos (el video del 3 es el mismo, renombrado a cap3-..., y borrá el viejo), y el 2 y el 4 como «Próximamente» con una línea de qué tratan («Cómo el hijo de la viuda llega a gobernar Corrientes» y «El final»), sin imagen nueva o con un cuadro a lápiz existente. Revisá textos, Open Graph y el Inicio. Hacé commit y push del sitio, esperá con gh run watch y verificá el sitio publicado.
5. **README** de la raíz y de produccion/: la nueva estructura de cuatro capítulos.
6. Hacé commit y push del repo del proyecto. El mensaje del commit va en español y termina con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No incluyas los borrados pendientes de archivo-valdes-beron/.

**No toques** produccion/cap2-gobernador/ ni produccion/cap4-maqueta/: otros agentes están trabajando ahí.

Informá en 8 líneas: qué renombraste, los renders nuevos, el PDF, el sitio publicado y qué borraste.
