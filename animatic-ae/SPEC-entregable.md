# Encargo: paquete entregable del proyecto de After Effects (caps. 1 y 2)

El dueño pidió entregables. El primero es **el archivo de After Effects junto con todas las imágenes y los recursos necesarios para abrir ese proyecto** en cualquier computadora, sin que aparezcan archivos faltantes.

## Qué armar
En `/Users/isaac/Documents/Beron de Astrada - Produccion/entregables/` creá la carpeta `Beron_animatic_AE_caps1-2/` con:
- `Beron_animatic.aep`, **regenerado con tu propio `build_animatic.jsx`** para que todas las rutas de los recursos apunten a archivos que están dentro del paquete (rutas relativas al .aep, como hace «Recopilar archivos» de After Effects). No reutilices el .aep actual si tiene rutas absolutas hacia otras carpetas.
- `(Footage)/` organizado por capítulo: `cap1/imagenes`, `cap1/audio`, `cap2/imagenes`, `cap2/audio` y `finales_cap2/` (A, B y C). Solo los archivos que usa el proyecto, en la mejor calidad disponible (si existe el original en alta resolución, usá ese).
- `Fuentes/`: la tipografía que usan las placas, si su licencia permite incluirla. Si es Baskerville de macOS, **no la copies**: anotá en el LEEME qué fuente usar o cómo reemplazarla.
- `Render/`: los MP4 de los dos capítulos y de los tres finales con entrada.
- `LEEME.txt` en español: versión de After Effects (2026), cómo abrirlo, la lista de composiciones con su duración, qué hay en cada carpeta, la fuente tipográfica y cómo regenerarlo.
- Un `.zip` de la carpeta completa al lado, `Beron_animatic_AE_caps1-2.zip`.

## Verificación obligatoria
Después de armarlo, **copiá el paquete a una carpeta temporal fuera del repo, abrí ese .aep en After Effects por script y verificá que no haya ningún recurso faltante** (recorré `app.project.items` y revisá `footageMissing`). Informá la cantidad de recursos y cuántos faltan (tiene que ser 0). Borrá la copia temporal después.

## Git
La carpeta del paquete y el zip **no van a git**, porque pesan demasiado para GitHub: agregá `entregables/` al `.gitignore`. Sí van a git los scripts que cambies y el LEEME (podés guardar una copia en `animatic-ae/`). Hacé commit y push a `origin main`. El mensaje del commit va en español y termina con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Al terminar
Abrí la carpeta del entregable con `open` e informá en 8 líneas: el peso de la carpeta y del zip, la cantidad de recursos, el resultado de la verificación de recursos faltantes y qué pasó con la tipografía.
