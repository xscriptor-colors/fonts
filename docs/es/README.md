# XFont

XFont es una familia tipográfica derivada de Hack 3.003 con el catálogo completo de Nerd Fonts 3.5.1, dos glifos de marca (X Linux y Kavrion), cinco micro-x extra y una x incrustada en cada glifo con contorno. Se entrega como 12 fuentes TTF estáticas y como subsets WOFF2 para la web. Generada y verificada el 2026-12-31.

## Datos clave

- **12 fuentes TTF**: familias `XFont`, `XFont Mono` y `XFont Propo` × estilos Regular, Bold, Italic y Bold Italic.
- **Cobertura completa**: 10,617/10,617 codepoints únicos de Nerd Fonts 3.5.1 en cada fuente; 12,447–12,529 glifos por archivo; 37,650,092 bytes en total.
- **x incrustada**: 256 unidades sobre UPM 2048 (12.5% del em, trazo 12%), en la esquina inferior derecha de la celda. Se omite en los 5 micro-x y en los glifos vacíos. Config en `src/watermark.json`; script `scripts/watermark_x.py`.
- **Glifos propios**: `xfont-xlinux` U+F1B05, `xfont-kavrion` U+F1B06 y los micro-x `xfont-x-nano` a `xfont-x-medium` (U+F1B00–U+F1B04).
- **Catálogo**: 12,420 glifos en 19 grupos; datos en `docs/glifos.csv` y `docs/glifos.json`.
- **Web y preview**: 24 WOFF2 en `web/` con `web/fonts.css`; `preview.html` reúne los 12,420 glifos con búsqueda, filtro, tamaño y copia.

## Variantes

Cada familia usa los sufijos `-Regular`, `-Bold`, `-Italic` y `-BoldItalic` en el nombre del archivo.

| Familia | Archivos | Iconos |
|---|---|---|
| `XFont` | `XFont/XFont-*.ttf` | estándar: ~1.5 celdas, avance de 1 celda |
| `XFont Mono` | `XFontMono-*.ttf` | 1 celda, monoespaciado forzado |
| `XFont Propo` | `XFontPropo-*.ttf` | proporcionales |

No es una fuente variable: cada estilo va en un archivo separado. Detalle en [fuentes.md](fuentes.md).

## Inicio rápido

Los comandos parten del directorio padre del repo; si ya estás en `fonts/`, omití `cd fonts`.

Instalar en Linux:

```sh
git clone https://github.com/xscriptor-colors/fonts && cd fonts
cp XFont/XFont*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i XFont
```

Preview local:

```sh
cd fonts
python3 -m http.server 8000
```

Abrir `http://localhost:8000/preview.html`.

Probar en kitty sin instalar (temporal):

```sh
cd fonts
mkdir -p /tmp/xfont-kitty/fonts /tmp/xfont-kitty/cache
ln -sf "$PWD"/XFont/XFont*.ttf /tmp/xfont-kitty/fonts/
cat > /tmp/xfont-kitty/fonts.conf <<'EOF'
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>
  <dir>/tmp/xfont-kitty/fonts</dir>
  <cachedir>/tmp/xfont-kitty/cache</cachedir>
</fontconfig>
EOF
FONTCONFIG_FILE=/tmp/xfont-kitty/fonts.conf kitty -o font_family="XFont Mono" -o font_size=14
```

Al cerrar, limpiar con `rm -rf /tmp/xfont-kitty`. Más detalle en [uso.md](uso.md).

## Documentación

| Documento | Contenido |
|---|---|
| [fuentes.md](fuentes.md) | Familias, estilos, composición, x incrustada, marca, micro-x, catálogo y web |
| [nombres.md](nombres.md) | Nombres de familia, estilo, PostScript y por interfaz para XFont y XFont Splited (kitty, CSS, apps, fontconfig, LaTeX) |
| [uso.md](uso.md) | Instalación local, uso web, preview, kitty temporal, licencias de uso |
| [scripts.md](scripts.md) | Scripts, reproducción, opciones clave, logs y salidas |
| [salidas.md](salidas.md) | Salidas reales e inventario de artefactos |
| [glifos.md](glifos.md) y [glifos-resumen.md](glifos-resumen.md) | Catálogo completo y resumen por grupo; datos en [../glifos.csv](../glifos.csv) y [../glifos.json](../glifos.json) |
| [licencias.md](licencias.md) | OFL 1.1, MIT, glifos de marca y Font Logos |

Versión en inglés: [../en/README.md](../en/README.md), [../en/glyphs.md](../en/glyphs.md), [../en/glyphs-summary.md](../en/glyphs-summary.md) y [../en/outputs.md](../en/outputs.md). En la raíz del repo: [README.md](../../README.md), [XFont/MANIFEST.md](../../XFont/MANIFEST.md), [CREDITS.md](../../CREDITS.md), [ROADMAP.md](../../ROADMAP.md) y el mapa de licencias en [LICENSES/README.md](../../LICENSES/README.md).

## Licencias

Las fuentes compiladas (`XFont/XFont*.ttf`, `web/*.woff2`) van bajo **SIL OFL 1.1**; scripts, documentación, preview y diseños propios (x incrustada, micro-x) bajo **MIT**. Los glifos de marca X Linux y Kavrion provienen de proyectos GPL-3.0-or-later de X y se incluyen en XFont bajo OFL 1.1 con autorización del dueño. Font Logos (`linux-*`) figura como unlicensed en upstream y se incluye por `--complete`. Titular: X <x@xscriptor.com>. Resumen en [licencias.md](licencias.md); este texto no es asesoría legal.
