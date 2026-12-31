# Nombres de la fuente según la interfaz

Cómo llamar a XFont y a XFont Splited desde terminales, CSS, apps de escritorio, fontconfig y documentos. El nombre de carpeta `XFont-Splited` **no** es un nombre de familia: usá los nombres con espacio de las tablas.

## Familias

| Uso | Familia normal | Familia Splited (x solo en iconos) | Archivos |
|---|---|---|---|
| Terminal / monoespaciado | `XFont Mono` | `XFont Mono Splited` | `XFontMono-*.ttf` / `XFontMonoSplited-*.ttf` |
| Ancho estándar Nerd Font | `XFont` | `XFont Splited` | `XFont/XFont-*.ttf` / `XFontSplited-*.ttf` |
| Proporcional / GUI | `XFont Propo` | `XFont Propo Splited` | `XFontPropo-*.ttf` / `XFontPropoSplited-*.ttf` |

Las fuentes normales están en `XFont/`; las Splited, en `XFont-Splited/`.

## Estilos y nombres PostScript

Cada familia (normal y Splited) trae cuatro estilos:

| Estilo | Peso | Estilo CSS | Sufijo de archivo / PostScript | Ejemplo normal | Ejemplo Splited |
|---|---:|---|---|---|---|
| Regular | 400 | normal | `Regular` | `XFont-Regular` | `XFontSplited-Regular` |
| Bold | 700 | normal | `Bold` | `XFont-Bold` | `XFontSplited-Bold` |
| Italic | 400 | italic | `Italic` | `XFont-Italic` | `XFontSplited-Italic` |
| Bold Italic | 700 | italic | `BoldItalic` | `XFont-BoldItalic` | `XFontSplited-BoldItalic` |

Para `XFont Mono`, `XFont Propo`, `XFont Mono Splited` y `XFont Propo Splited`, mantené el prefijo de familia y agregá el mismo sufijo: `XFontMono-Bold`, `XFontPropo-Italic`, `XFontMonoSplited-BoldItalic`, `XFontPropoSplited-Regular`.

## Terminal / kitty

En `kitty.conf`:

```conf
font_family      XFont Mono
# o:
font_family      XFont Mono Splited
```

Prueba rápida: `kitty -o font_family="XFont Mono" -o font_size=14` o `kitty -o font_family="XFont Mono Splited" -o font_size=14`. Kitty elige Bold e Italic automáticamente de la misma familia.

Si una app pide el nombre PostScript en vez de la familia, usá nombres como `XFontMono-Regular`, `XFontMonoSplited-BoldItalic` o `XFontPropo-Italic`.

## CSS / web

```css
.xfont-mono {
  font-family: "XFont Mono", monospace;
  font-weight: 400;
  font-style: normal;
}

.xfont-mono-bold-italic {
  font-family: "XFont Mono", monospace;
  font-weight: 700;
  font-style: italic; /* XFontMono-BoldItalic */
}

.xfont-splited {
  font-family: "XFont Mono Splited", monospace;
  font-weight: 400;
  font-style: normal;
}
```

- Familias normales: `"XFont"`, `"XFont Mono"`, `"XFont Propo"`.
- Familias Splited: `"XFont Splited"`, `"XFont Mono Splited"`, `"XFont Propo Splited"`.
- `web/fonts.css` y `web/*.woff2` cubren solo las familias **normales** de XFont. Para usar Splited en web, generá subsets WOFF2 con `scripts/subset_font.py` y declaralos con `@font-face` usando los nombres de familia ` ... Splited`.

## Apps de escritorio, editores y diseño

Elegí la familia en el menú de fuentes y el estilo en el menú de estilos:

- Normales: `XFont`, `XFont Mono`, `XFont Propo`.
- Splited: `XFont Splited`, `XFont Mono Splited`, `XFont Propo Splited`.

Usá `Mono` para terminales, IDE y editores de código; `Propo` para documentos, oficina, diseño e interfaces; `XFont` a secas para el ancho estándar Nerd Font.

## fontconfig (Linux)

```sh
fc-list | grep -i XFont
fc-match "XFont Mono"
fc-match "XFont Mono Splited:bold:italic"
```

## LaTeX (fontspec / XeLaTeX o LuaLaTeX)

```tex
\setmonofont{XFont Mono}
% Splited:
\setmonofont{XFont Mono Splited}
```

## Resumen de nombres exactos

| Tipo | Normal | Splited |
|---|---|---|
| Familia (mono) | `XFont Mono` | `XFont Mono Splited` |
| Familia (estándar) | `XFont` | `XFont Splited` |
| Familia (proporcional) | `XFont Propo` | `XFont Propo Splited` |
| Archivos | `XFont/XFont*.ttf` | `XFontSplited-*.ttf`, `XFontMonoSplited-*.ttf`, `XFontPropoSplited-*.ttf` en `XFont-Splited/` |
| Ejemplos PostScript | `XFontMono-Regular`, `XFontMono-BoldItalic` | `XFontMonoSplited-Regular`, `XFontMonoSplited-BoldItalic` |
