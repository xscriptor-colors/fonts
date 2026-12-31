# Familia y glifos — XFont

XFont es una familia estática derivada de Hack 3.003. Cada TTF lleva el catálogo completo de Nerd Fonts 3.5.1, la base Hack de su estilo, dos glifos de marca y cinco micro-x extra; los glifos con contorno llevan la x incrustada.

## Variantes y estilos

Cada familia cubre los estilos Regular, Bold, Italic y Bold Italic, con los sufijos `-Regular`, `-Bold`, `-Italic` y `-BoldItalic` en el nombre del archivo.

| Familia | Archivos | Iconos | Notas |
|---|---|---|---|
| `XFont` | `XFont/XFont-*.ttf` | ~1.5 celdas, avance de 1 celda | estándar |
| `XFont Mono` | `XFontMono-*.ttf` | 1 celda | monoespaciado forzado |
| `XFont Propo` | `XFontPropo-*.ttf` | proporcionales | iconos de ancho variable |

La matriz completa son 3 variantes × 4 estilos = 12 TTF, con 12,447–12,529 glifos por archivo y 37,650,092 bytes en total. Bytes y SHA-256 por fuente en [../../XFont/MANIFEST.md](../../XFont/MANIFEST.md) y [../../XFont/manifest.json](../../XFont/manifest.json). No es una fuente variable: cada estilo es un archivo.

## Composición de glifos

Cada fuente parte de Hack 3.003 en su estilo y suma:

- 10,617 codepoints únicos de Nerd Fonts 3.5.1 (10,995 nombres con alias), con cobertura verificada 10,617/10,617 en las 12 fuentes.
- 2 glifos de marca: `xfont-xlinux` y `xfont-kavrion`.
- 5 micro-x extra: `xfont-x-nano` a `xfont-x-medium`.
- La x incrustada en cada glifo con contorno.

El catálogo completo reúne 12,420 glifos en 19 grupos, medidos sobre `XFont-Regular.ttf`: 10,617 de Nerd Fonts, 2 de marca, 5 micro-x y 1,796 de la base no-PUA. Quedan fuera 2 controles sin representación (U+0000 y U+000D).

## x incrustada

Una x geométrica de 256 unidades sobre UPM 2048 (12.5% del em, trazo 12%) ocupa la esquina inferior derecha de la celda, con bbox `[969, -471, 1225, -215]`. Se añade como dos contornos extra a cada glifo con contorno; se omite en los 21 glifos vacíos y en los 5 micro-x, y sí está en los 2 glifos de marca. A tamaño normal es sutil.

Verificación glifo por glifo: 12,421/12,421 en XFont-Regular, 12,503/12,503 en Bold, 12,453/12,453 en Italic y 12,456/12,456 en Bold Italic, con los mismos recuentos en Mono y Propo. Config en `src/watermark.json`; aplicación con [../../scripts/watermark_x.py](../../scripts/watermark_x.py).

## Glifos de marca

| Glifo | Codepoint | Origen | Tamaño |
|---|---|---|---:|
| `xfont-xlinux` | U+F1B05 | X estilizada del icono oficial de X Linux | 1100 u |
| `xfont-kavrion` | U+F1B06 | Logo de la org Kavrion, avatar oficial vectorizado con potrace | 1100 u |

Ambos están centrados en la celda y llevan la x incrustada. Origen y assets en [../../src/brand/README.md](../../src/brand/README.md); paths finales en `src/symbols.json`.

## Micro-x extra

| Glifo | Codepoint | Tamaño | % del em |
|---|---|---:|---:|
| `xfont-x-nano` | U+F1B00 | 32 u | 1.56% |
| `xfont-x-micro` | U+F1B01 | 52 u | 2.54% |
| `xfont-x-tiny` | U+F1B02 | 84 u | 4.10% |
| `xfont-x-small` | U+F1B03 | 128 u | 6.25% |
| `xfont-x-medium` | U+F1B04 | 208 u | 10.16% |

Son x geométricas centradas en la celda (avance 1233, UPM 2048). `font-patcher --custom` reescala los glifos custom; [../../scripts/apply_micro_x.py](../../scripts/apply_micro_x.py) fija su tamaño exacto tras el parcheo.

## Catálogo y web

Catálogo legible en [glifos.md](glifos.md) y conteos por grupo en [glifos-resumen.md](glifos-resumen.md); datos machine-readable en [../glifos.csv](../glifos.csv) y [../glifos.json](../glifos.json). Versión inglesa: [../en/glyphs.md](../en/glyphs.md) y [../en/glyphs-summary.md](../en/glyphs-summary.md).

La web usa 24 WOFF2 en `web/` y `web/fonts.css`, con 24 caras `@font-face`: subsets base no-PUA (~107–115 KB) y de iconos (~1.01–1.12 MB). [preview.html](../../preview.html) muestra las variantes y una galería de los 12,420 glifos con búsqueda, filtro, tamaño y copia; los datos están en [preview-glyphs.js](../../preview-glyphs.js).

## Variante Splited

[XFont-Splited/README.md](../../XFont-Splited/README.md): 12 fuentes con la x incrustada solo en glifos de icono (Nerd Fonts + brand), sin x en el texto base de Hack.
