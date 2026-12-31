# Assets de marca (origen de los glifos X Linux y Kavrion)

- `xlinux-icon.svg`: icono oficial de X Linux, copiado de `equislinux/web/public/logos/xlinux-icon.svg` (repo X Linux). Se convirtió a contorno de glifo tomando sus 24 trazos (ancho 27, transform `translate(160.333 90) scale(0.87917)`) y expandiéndolos a polígonos con extremos cuadrados; se descartó el fondo negro y se unificaron los dos tonos (gris/blanco) en un solo relleno monocromo. Glifo resultante: `xfont-xlinux`, U+F1B05, caja 1093×1100 unidades, 24 contornos.
- `kavrion-logo.png`: logo de la organización Kavrion, idéntico bit a bit al avatar oficial de GitHub `https://avatars.githubusercontent.com/u/365889979?v=4` (460×460, escala de grises; también en `kavrion.xscriptor.io/public/kavrion-logo.png`). Se vectorizó la línea blanca (fondo negro descartado) con potrace/potracer (`turdsize=2`, `alphamax=1.0`, `opticurve=True`, `opttolerance=0.2`): 55 curvas, ~1,492 puntos; se escaló y centró en la celda. Glifo resultante: `xfont-kavrion`, U+F1B06, caja 1097×1098 unidades.

Los paths finales viven en `src/symbols.json` (no hace falta re-vectorizar para reconstruir la fuente). Para regenerar un glifo desde SVG/imagen se puede usar potrace/potracer o `rsvg-convert` y reemplazar el `path`/`viewbox` correspondiente en `src/symbols.json`, luego reconstruir con `scripts/build_fonts.sh`.

Uso: glifos de marca propios de los proyectos X Linux y Kavrion (Xscriptor); las marcas y logos pertenecen a sus respectivos proyectos.
