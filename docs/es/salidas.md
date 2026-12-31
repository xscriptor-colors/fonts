# Salidas de los scripts — XFont

Generado: 2026-12-31T16:07:16Z

Rutas relativas a la raíz del repositorio (`fonts/`); esta carpeta es `fonts/docs/es/`. Los logs históricos y actuales están en `build/logs/`.

## Resumen de artefactos

- Fuentes TTF finales: **12** (`XFont-*`, `XFontMono-*`, `XFontPropo-*`)
- Catálogo de glifos: **12,420** glifos en `docs/es/glifos.md`, `docs/es/glifos-resumen.md`, `docs/glifos.csv`, `docs/glifos.json` y las versiones en inglés `docs/en/glyphs.md`, `docs/en/glyphs-summary.md`
- x incrustada: 256 unidades (12.500% del em), trazo 12%, bbox `[969, -471, 1225, -215]`
- Subsets web: 24 WOFF2 (`web/*.woff2`) + `web/fonts.css`
- Datos de galería: `preview-glyphs.js`; página: `preview.html`
- Símbolos custom: `src/symbols.json` -> `src/xglyphs.ttf` (7 glifos + .notdef)

### Fuentes (de `XFont/manifest.json`)

| Archivo | Familia | Estilo | Bytes | Glifos | cmap | NF 3.5.1 | Brand | Micro-x | x incrustada | SHA-256 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `XFont-Regular.ttf` | XFont | Regular | 3,119,172 | 12,447 | 12,422 | 10,617/10,617 | 2/2 | 5/5 | 12,421/12,421 | `84a12d496571fa82…` |
| `XFont-Bold.ttf` | XFont | Bold | 3,129,684 | 12,529 | 12,498 | 10,617/10,617 | 2/2 | 5/5 | 12,503/12,503 | `06b15d2c3c890fbe…` |
| `XFont-Italic.ttf` | XFont | Italic | 3,127,632 | 12,479 | 12,448 | 10,617/10,617 | 2/2 | 5/5 | 12,453/12,453 | `34aa5ef31f3f19ab…` |
| `XFont-BoldItalic.ttf` | XFont | Bold Italic | 3,134,228 | 12,482 | 12,450 | 10,617/10,617 | 2/2 | 5/5 | 12,456/12,456 | `a18b6fd423148999…` |
| `XFontMono-Regular.ttf` | XFont Mono | Regular | 3,124,064 | 12,447 | 12,422 | 10,617/10,617 | 2/2 | 5/5 | 12,421/12,421 | `f68c7eb711afd0a1…` |
| `XFontMono-Bold.ttf` | XFont Mono | Bold | 3,134,580 | 12,529 | 12,498 | 10,617/10,617 | 2/2 | 5/5 | 12,503/12,503 | `dee798c5284cbb5c…` |
| `XFontMono-Italic.ttf` | XFont Mono | Italic | 3,132,528 | 12,479 | 12,448 | 10,617/10,617 | 2/2 | 5/5 | 12,453/12,453 | `9260e005a78130aa…` |
| `XFontMono-BoldItalic.ttf` | XFont Mono | Bold Italic | 3,139,128 | 12,482 | 12,450 | 10,617/10,617 | 2/2 | 5/5 | 12,456/12,456 | `70a9b65b96c605dd…` |
| `XFontPropo-Regular.ttf` | XFont Propo | Regular | 3,143,684 | 12,447 | 12,422 | 10,617/10,617 | 2/2 | 5/5 | 12,421/12,421 | `4ba68f37d7646ffd…` |
| `XFontPropo-Bold.ttf` | XFont Propo | Bold | 3,154,364 | 12,529 | 12,498 | 10,617/10,617 | 2/2 | 5/5 | 12,503/12,503 | `ebc9e27f1bec4a24…` |
| `XFontPropo-Italic.ttf` | XFont Propo | Italic | 3,152,212 | 12,479 | 12,448 | 10,617/10,617 | 2/2 | 5/5 | 12,453/12,453 | `e208dee8b4c4ffa0…` |
| `XFontPropo-BoldItalic.ttf` | XFont Propo | Bold Italic | 3,158,816 | 12,482 | 12,450 | 10,617/10,617 | 2/2 | 5/5 | 12,456/12,456 | `b1c1b6d5af4477f4…` |

Total: 12 fuentes, 37,650,092 bytes. SHA-256 completos en `XFont/manifest.json`.

### Subsets web (`web_subsets.sh`)

| Fuente | Base WOFF2 | Iconos WOFF2 |
|---|---:|---:|
| `XFont-Bold` | 108,700 B | 1,007,680 B |
| `XFont-BoldItalic` | 114,376 B | 1,008,372 B |
| `XFont-Italic` | 112,132 B | 1,007,592 B |
| `XFont-Regular` | 106,916 B | 1,007,384 B |
| `XFontMono-Bold` | 108,764 B | 1,122,156 B |
| `XFontMono-BoldItalic` | 114,616 B | 1,122,560 B |
| `XFontMono-Italic` | 112,196 B | 1,121,600 B |
| `XFontMono-Regular` | 106,944 B | 1,121,780 B |
| `XFontPropo-Bold` | 108,904 B | 1,012,704 B |
| `XFontPropo-BoldItalic` | 114,812 B | 1,012,288 B |
| `XFontPropo-Italic` | 112,404 B | 1,012,648 B |
| `XFontPropo-Regular` | 107,152 B | 1,012,896 B |
| **Total** | **1,327,916 B** | **12,569,660 B** |

Total web: 13,897,576 bytes. `web/fonts.css`: 5,134 bytes, 24 caras `@font-face`.

### Archivos generados / documentación

| Archivo | Bytes |
|---|---:|
| `README.md` | 4,419 |
| `ROADMAP.md` | 12,247 |
| `CREDITS.md` | 7,067 |
| `XFont/README.md` | 2,035 |
| `XFont/MANIFEST.md` | 2,878 |
| `XFont/manifest.json` | 67,384 |
| `LICENSE` | 4,657 |
| `OFL.txt` | 4,657 |
| `LICENSE-MIT` | 1,076 |
| `.gitignore` | 348 |
| `LICENSES/README.md` | 3,782 |
| `LICENSES/XLinux-Kavrion-GPL.md` | 2,327 |
| `LICENSES/GPL-3.0-or-later.txt` | 35,149 |
| `src/xglyphs.ttf` | 6,128 |
| `src/symbols.json` | 30,066 |
| `src/watermark.json` | 309 |
| `preview.html` | 20,787 |
| `preview-glyphs.js` | 807,003 |
| `web/fonts.css` | 5,134 |
| `docs/README.md` | 1,800 |
| `docs/en/README.md` | 2,035 |
| `docs/en/fonts.md` | 3,834 |
| `docs/en/names.md` | 3,842 |
| `docs/en/usage.md` | 3,000 |
| `docs/en/scripts.md` | 6,916 |
| `docs/en/licensing.md` | 2,214 |
| `docs/en/glyphs.md` | 707,752 |
| `docs/en/glyphs-summary.md` | 2,851 |
| `docs/en/outputs.md` | 15,994 |
| `docs/es/README.md` | 4,538 |
| `docs/es/fuentes.md` | 4,140 |
| `docs/es/nombres.md` | 3,944 |
| `docs/es/uso.md` | 3,205 |
| `docs/es/scripts.md` | 6,377 |
| `docs/es/licencias.md` | 2,726 |
| `docs/es/glifos.md` | 707,874 |
| `docs/es/glifos-resumen.md` | 2,956 |
| `docs/es/salidas.md` | 16,126 |
| `docs/glifos.csv` | 866,388 |
| `docs/glifos.json` | 2,358,571 |
| `XFont-Splited/README.md` | 2,954 |
| `XFont-Splited/MANIFEST.md` | 3,080 |
| `XFont-Splited/manifest.json` | 67,862 |
| `scripts/build_splited.sh` | 3,952 |
| `src/watermark-splited.json` | 273 |

## Verificación (`verify_family.py --write-manifest`)

```
[OK] XFont-Regular.ttf: 3,119,172 bytes | 12,447 glifos | cmap 12,422 | NF 10,617/10,617 | base 1,548/1,548 | micro-x 5/5 | brand 2/2 | x en glifos 12,421/12,421
[OK] XFont-Bold.ttf: 3,129,684 bytes | 12,529 glifos | cmap 12,498 | NF 10,617/10,617 | base 1,624/1,624 | micro-x 5/5 | brand 2/2 | x en glifos 12,503/12,503
[OK] XFont-Italic.ttf: 3,127,632 bytes | 12,479 glifos | cmap 12,448 | NF 10,617/10,617 | base 1,568/1,568 | micro-x 5/5 | brand 2/2 | x en glifos 12,453/12,453
[OK] XFont-BoldItalic.ttf: 3,134,228 bytes | 12,482 glifos | cmap 12,450 | NF 10,617/10,617 | base 1,570/1,570 | micro-x 5/5 | brand 2/2 | x en glifos 12,456/12,456
[OK] XFontMono-Regular.ttf: 3,124,064 bytes | 12,447 glifos | cmap 12,422 | NF 10,617/10,617 | base 1,548/1,548 | micro-x 5/5 | brand 2/2 | x en glifos 12,421/12,421
[OK] XFontMono-Bold.ttf: 3,134,580 bytes | 12,529 glifos | cmap 12,498 | NF 10,617/10,617 | base 1,624/1,624 | micro-x 5/5 | brand 2/2 | x en glifos 12,503/12,503
[OK] XFontMono-Italic.ttf: 3,132,528 bytes | 12,479 glifos | cmap 12,448 | NF 10,617/10,617 | base 1,568/1,568 | micro-x 5/5 | brand 2/2 | x en glifos 12,453/12,453
[OK] XFontMono-BoldItalic.ttf: 3,139,128 bytes | 12,482 glifos | cmap 12,450 | NF 10,617/10,617 | base 1,570/1,570 | micro-x 5/5 | brand 2/2 | x en glifos 12,456/12,456
[OK] XFontPropo-Regular.ttf: 3,143,684 bytes | 12,447 glifos | cmap 12,422 | NF 10,617/10,617 | base 1,548/1,548 | micro-x 5/5 | brand 2/2 | x en glifos 12,421/12,421
[OK] XFontPropo-Bold.ttf: 3,154,364 bytes | 12,529 glifos | cmap 12,498 | NF 10,617/10,617 | base 1,624/1,624 | micro-x 5/5 | brand 2/2 | x en glifos 12,503/12,503
[OK] XFontPropo-Italic.ttf: 3,152,212 bytes | 12,479 glifos | cmap 12,448 | NF 10,617/10,617 | base 1,568/1,568 | micro-x 5/5 | brand 2/2 | x en glifos 12,453/12,453
[OK] XFontPropo-BoldItalic.ttf: 3,158,816 bytes | 12,482 glifos | cmap 12,450 | NF 10,617/10,617 | base 1,570/1,570 | micro-x 5/5 | brand 2/2 | x en glifos 12,456/12,456
OK: 12/12 fuentes verificadas, 37,650,092 bytes totales
```

## Salidas de los scripts (extractos reales)

### fetch_resources.sh

```text
Recursos listos:
  tools/Hack-v3.003/ttf
  tools/FontPatcher-v3.5.1
  tools/FontForge-2025-10-09-Linux-x86_64.AppImage
  refs/NerdFonts-glyphnames-3.5.1.json
```

### make_symbol_font.py (generación de src/xglyphs.ttf)

```text
Fuente de símbolos: src/xglyphs.ttf | familia: XFont Symbols Regular | UPM: 2048 | advance: 1233
  xfont-x-nano: U+F1B00 | bbox (601, 1008)-(633, 1040)
  xfont-x-micro: U+F1B01 | bbox (591, 998)-(643, 1050)
  xfont-x-tiny: U+F1B02 | bbox (575, 982)-(659, 1066)
  xfont-x-small: U+F1B03 | bbox (553, 960)-(681, 1088)
  xfont-x-medium: U+F1B04 | bbox (513, 920)-(721, 1128)
  xfont-xlinux: U+F1B05 | bbox (70, 474)-(1163, 1574)
  xfont-kavrion: U+F1B06 | bbox (68, 475)-(1165, 1573)
Glifos: 8 (incluye .notdef)
```

### build_fonts.sh (última corrida)

Log: `build/logs/build_all_watermark256.log`

```text
Recursos listos:
  tools/Hack-v3.003/ttf
  tools/FontPatcher-v3.5.1
  tools/FontForge-2025-10-09-Linux-x86_64.AppImage
  refs/NerdFonts-glyphnames-3.5.1.json
[build] XFont-Regular.ttf
[build] XFont-Italic.ttf
[build] XFont-Bold.ttf
[build] XFont-BoldItalic.ttf
[build] XFontMono-Regular.ttf
[build] XFontMono-Bold.ttf
[ok] XFont-Bold.ttf
[ok] XFont-Italic.ttf
[ok] XFont-BoldItalic.ttf
[ok] XFont-Regular.ttf
[ok] XFontMono-Regular.ttf
[ok] XFontMono-Bold.ttf
[build] XFontMono-Italic.ttf
[build] XFontPropo-Regular.ttf
[build] XFontPropo-Bold.ttf
[build] XFontMono-BoldItalic.ttf
[build] XFontPropo-Italic.ttf
[build] XFontPropo-BoldItalic.ttf
[ok] XFontPropo-Regular.ttf
[ok] XFontPropo-BoldItalic.ttf
[ok] XFontPropo-Italic.ttf
[ok] XFontPropo-Bold.ttf
[ok] XFontMono-BoldItalic.ttf
[ok] XFontMono-Italic.ttf
Build completo: 12 fuentes en font
```

### rename_font.py + apply_micro_x.py + watermark_x.py (cola de XFont-Regular.log)

```text
The glyph named square is mapped to U+F2F0.
  But its name indicates it should be mapped to U+25A1.
The glyph named sun is mapped to U+F2F5.
  But its name indicates it should be mapped to U+263C.
Done with Patch Sets, generating font...
   XFont
   \===> 'build/raw/XFont-Regular/XFont-Regular.ttf'
Salida: XFont-Regular.ttf
Familia: XFont
Estilo: Regular
UniqueID: 3.003;XFont-Regular
Full name: XFont Regular
PostScript: XFont-Regular
Typo familia: XFont
Typo estilo: Regular
Glifos custom corregidos en XFont-Regular.ttf: 7
  xfont-x-nano U+F1B00: bbox (601, 1008)-(633, 1040) | 32x32 | avance 1233
  xfont-x-micro U+F1B01: bbox (591, 998)-(643, 1050) | 52x52 | avance 1233
  xfont-x-tiny U+F1B02: bbox (575, 982)-(659, 1066) | 84x84 | avance 1233
  xfont-x-small U+F1B03: bbox (553, 960)-(681, 1088) | 128x128 | avance 1233
  xfont-x-medium U+F1B04: bbox (513, 920)-(721, 1128) | 208x208 | avance 1233
  xfont-xlinux U+F1B05: bbox (70, 474)-(1163, 1574) | 1093x1100 | avance 1233
  xfont-kavrion U+F1B06: bbox (68, 475)-(1165, 1573) | 1097x1098 | avance 1233
Watermark x en XFont-Regular.ttf: 12,421 glifos | omitidos vacíos: 21 | omitidos micro-x: 5 | x de 256u (stroke 12%) bbox [969, -471, 1225, -215] | +24,842 contornos
```

### web_subsets.sh (última corrida)

Log: `build/logs/web_all_watermark256.log`

```text
[web] XFont-Italic
[web] XFont-Bold
[web] XFont-BoldItalic
[web] XFont-Regular
[web] XFontMono-Regular
[web] XFontMono-Bold
[web] XFontPropo-BoldItalic
[web] XFontMono-BoldItalic
[web] XFontPropo-Regular
[web] XFontPropo-Italic
[web] XFontPropo-Bold
[web] XFontMono-Italic
Subsets web generados en web
```

### build_preview.py

```text
Generado preview-glyphs.js: 12,420 glifos en 19 grupos | 807,003 bytes
  xfont-brand: 2 — XFont brand (X Linux / Kavrion)
  xfont: 5 — XFont micro-x extra (propios)
  md: 6,896 — Material Design Icons
  fa: 1,476 — Font Awesome
  dev: 601 — Devicons
  cod: 540 — Codicons
  oct: 310 — Octicons
  weather: 228 — Weather Icons
  fae: 170 — Font Awesome Extension
  seti: 149 — Seti-UI + original
  linux: 134 — Font Logos
  custom: 44 — Seti / Custom
  ple: 33 — Powerline Extra
  pl: 7 — Powerline Symbols
  extra: 12 — Progress Indicators
  pom: 11 — Pomicons
  iec: 5 — IEC Power Symbols
  indent: 1 — Indent Guides
  base: 1,796 — Base Hack (texto y símbolos no-PUA)
Codepoints mapeados en XFont-Regular.ttf: 12,422 | excluidos por control: 2
```

### inspect_font.py XFont-Regular.ttf (extracto)

```text
Archivo: XFont-Regular.ttf
Tamaño: 3,119,172 bytes (2.97 MiB) | flavor: sfnt (TTF/OTF)
Tablas: GDEF, GPOS, GSUB, OS/2, PfEd, cmap, cvt , fpgm, gasp, glyf, head, hhea, hmtx, loca, maxp, name, post, prep
Familia: XFont | Estilo: Regular
Full name: XFont Regular | PostScript: XFont-Regular
Typographic: XFont / Regular
Versión: Version 3.003;[3114f1256]-release; ttfautohint (v1.7) -l 6 -r 50 -G 200 -x 10 -H 181 -D latn -f latn -m "Hack-Regular-TA.txt" -w G -W -t -X "";Nerd Fonts 3.5.1
Copyright: Copyright (c) 2018 Source Foundry Authors / Copyright (c) 2003 by Bitstream, Inc. All Rights Reserved.
Licencia (nameID 13): The work in the Hack project is Copyright 2018 Source Foundry Authors and licensed under the MIT License

The work in the DejaVu project was committed to the public domain.

Bitstr
License URL: https://github.com/source-foundry/Hack/blob/master/LICENSE.md
UPM: 2048 | hhea asc/desc/gap: 1901/-483/0 | peso OS/2: 400
Glifos: 12,447 | numGlyphs: 12447 | cmap: 12,422
PUA: 10,617 | no-PUA: 1,805 | rango: U+0000..U+F1B06
Anchos más comunes: [(1233, 12446), (0, 1)]
Features GSUB: aalt, frac, locl, ordn, sinf, subs, sups
Features GPOS: (ninguna)
Referencia Nerd Fonts 3.5.1 (refs/NerdFonts-glyphnames-3.5.1.json): 10,995 nombres, 10,617 codepoints únicos
Cobertura: 10,617/10,617 (100.00%) | faltan: 0
Codepoints del font ajenos a la referencia (texto base, etc.): 1,805
```

### build_docs.py (esta generación)

```text
Catálogo: 12,420 glifos en 19 grupos -> docs/es/glifos.md, docs/es/glifos-resumen.md, docs/en/glyphs.md, docs/en/glyphs-summary.md, docs/glifos.csv, docs/glifos.json
Salidas -> docs/es/salidas.md y docs/en/outputs.md
Excluidos por control: 2 (U+0000, U+000D)
```

## Inventario de logs (`build/logs/`)

Total de logs: 51.

| Log | Bytes |
|---|---:|
| `build/logs/XFont-Bold-web.log` | 470 |
| `build/logs/XFont-Bold.log` | 11,851 |
| `build/logs/XFont-BoldItalic-web.log` | 470 |
| `build/logs/XFont-BoldItalic.log` | 11,921 |
| `build/logs/XFont-Italic-web.log` | 470 |
| `build/logs/XFont-Italic.log` | 11,873 |
| `build/logs/XFont-Regular-web.log` | 470 |
| `build/logs/XFont-Regular.log` | 11,876 |
| `build/logs/XFontMono-Bold-web.log` | 470 |
| `build/logs/XFontMono-Bold.log` | 11,899 |
| `build/logs/XFontMono-BoldItalic-web.log` | 470 |
| `build/logs/XFontMono-BoldItalic.log` | 11,969 |
| `build/logs/XFontMono-Italic-web.log` | 470 |
| `build/logs/XFontMono-Italic.log` | 11,921 |
| `build/logs/XFontMono-Regular-web.log` | 470 |
| `build/logs/XFontMono-Regular.log` | 11,922 |
| `build/logs/XFontPropo-Bold-web.log` | 470 |
| `build/logs/XFontPropo-Bold.log` | 11,910 |
| `build/logs/XFontPropo-BoldItalic-web.log` | 470 |
| `build/logs/XFontPropo-BoldItalic.log` | 11,980 |
| `build/logs/XFontPropo-Italic-web.log` | 470 |
| `build/logs/XFontPropo-Italic.log` | 11,932 |
| `build/logs/XFontPropo-Regular-web.log` | 470 |
| `build/logs/XFontPropo-Regular.log` | 11,935 |
| `build/logs/build_all.log` | 1,057 |
| `build/logs/build_all_brand.log` | 1,057 |
| `build/logs/build_all_watermark.log` | 1,057 |
| `build/logs/build_all_watermark128.log` | 1,057 |
| `build/logs/build_all_watermark256.log` | 1,057 |
| `build/logs/build_preview.log` | 784 |
| `build/logs/build_splited_all.log` | 1,214 |
| `build/logs/fetch_resources.log` | 330 |
| `build/logs/inspect_XFont-Regular.log` | 1,480 |
| `build/logs/splited-XFontMonoSplited-Bold.log` | 12,051 |
| `build/logs/splited-XFontMonoSplited-BoldItalic.log` | 12,121 |
| `build/logs/splited-XFontMonoSplited-Italic.log` | 12,073 |
| `build/logs/splited-XFontMonoSplited-Regular.log` | 12,076 |
| `build/logs/splited-XFontPropoSplited-Bold.log` | 12,063 |
| `build/logs/splited-XFontPropoSplited-BoldItalic.log` | 12,133 |
| `build/logs/splited-XFontPropoSplited-Italic.log` | 12,085 |
| `build/logs/splited-XFontPropoSplited-Regular.log` | 12,088 |
| `build/logs/splited-XFontSplited-Bold.log` | 12,003 |
| `build/logs/splited-XFontSplited-BoldItalic.log` | 12,073 |
| `build/logs/splited-XFontSplited-Italic.log` | 12,025 |
| `build/logs/splited-XFontSplited-Regular.log` | 12,028 |
| `build/logs/symbols.log` | 548 |
| `build/logs/test_build_xfont_dir.log` | 441 |
| `build/logs/test_web_xfont_dir.log` | 340 |
| `build/logs/web_all_brand.log` | 345 |
| `build/logs/web_all_watermark.log` | 345 |
| `build/logs/web_all_watermark256.log` | 345 |

Los logs de build por fuente (`XFont-*.log`) y de subsets (`*-web.log`) se sobrescriben en cada corrida; los resúmenes `build_all_*.log` / `web_all_*.log` conservan corridas anteriores.
