# Fonts and glyphs

## Variant and style matrix

XFont ships 12 static TTFs: three widths × four styles. Files use `XFont-<Style>.ttf`, `XFontMono-<Style>.ttf` and `XFontPropo-<Style>.ttf`, where `<Style>` is `Regular`, `Bold`, `Italic` or `BoldItalic`.

| Family | Style | File pattern | Icon behavior |
|---|---|---|---|
| XFont | Regular, Bold, Italic, Bold Italic | `XFont/XFont-*.ttf` | Standard: icons ~1.5 cells wide, 1-cell advance |
| XFont Mono | Regular, Bold, Italic, Bold Italic | `XFontMono-*.ttf` | Forced monospace: icons 1 cell wide |
| XFont Propo | Regular, Bold, Italic, Bold Italic | `XFontPropo-*.ttf` | Proportional icons |

Total size of the 12 TTFs is 37,650,092 bytes. Per-file metrics and SHA-256 hashes are in [../../XFont/MANIFEST.md](../../XFont/MANIFEST.md) and [../../XFont/manifest.json](../../XFont/manifest.json).

## Glyph composition

Each TTF is complete for its style:

- Hack 3.003 base glyphs for that style.
- All Nerd Fonts 3.5.1 glyphs: 10,617/10,617 unique codepoints via `font-patcher --complete`.
- 2 brand glyphs: `xfont-xlinux` U+F1B05 and `xfont-kavrion` U+F1B06.
- 5 extra micro-x glyphs: U+F1B00–U+F1B04.
- Embedded x watermark on every outlined glyph except the 5 micro-x.

This yields 12,447–12,529 glyphs per font.

## Embedded x watermark

Every outlined glyph carries a geometric x of 256 units on a 2048 UPM grid (12.5% em, stroke 12%) in the bottom-right of the cell, bbox `[969, -471, 1225, -215]`. It is omitted only on the 5 micro-x glyphs; brand glyphs include it. Verification is glyph-by-glyph: 12,421/12,421 in `XFont-Regular`, 12,503/12,503 in `XFont-Bold`, and similarly for every other file. Configuration lives in `src/watermark.json` and is applied by `scripts/watermark_x.py`.

## Brand glyphs

Both are 1100 units, centered in the cell, and carry the embedded x watermark.

| Glyph | Codepoint | Origin |
|---|---|---|
| `xfont-xlinux` | U+F1B05 | Stylized X from the official X Linux icon |
| `xfont-kavrion` | U+F1B06 | Kavrion organization logo, official avatar vectorized with potrace |

Provenance is documented in [../../src/brand/README.md](../../src/brand/README.md).

## Micro-x glyphs

Five standalone geometric x glyphs centered in the cell, writable by codepoint:

| Glyph | Codepoint | Size |
|---|---|---|
| `xfont-x-nano` | U+F1B00 | 32 u |
| `xfont-x-micro` | U+F1B01 | 52 u |
| `xfont-x-tiny` | U+F1B02 | 84 u |
| `xfont-x-small` | U+F1B03 | 128 u |
| `xfont-x-medium` | U+F1B04 | 208 u |

## Splited variant

[XFont-Splited/README.md](../../XFont-Splited/README.md) contains a 12-font variant where the embedded x watermark is applied only to icon glyphs (Nerd Fonts + brand), leaving the Hack base text clean. Families are `XFont Splited`, `XFont Mono Splited` and `XFont Propo Splited` (`XFontSplited-*.ttf`, `XFontMonoSplited-*.ttf`, `XFontPropoSplited-*.ttf`).

## Glyph catalog

The full catalog contains 12,420 glyphs in 19 groups: 10,617 Nerd Fonts glyphs, 2 brand glyphs, 5 micro-x glyphs and 1,796 non-PUA base glyphs. Two controls (U+0000 and U+000D) are excluded. Machine-readable data is in [../glifos.csv](../glifos.csv) and [../glifos.json](../glifos.json); generated Markdown catalogs are [glyphs.md](glyphs.md) and [glyphs-summary.md](glyphs-summary.md).

## Web assets and preview

- `web/fonts.css`: 24 `@font-face` faces (base and icon subsets for all 12 variants) with complementary `unicode-range`.
- `web/*-base.woff2`: non-PUA subsets, ~107–115 KB each.
- `web/*-icons.woff2`: PUA icon subsets including brand and micro-x, ~1.01–1.12 MB each.
- [../../preview.html](../../preview.html) and `preview-glyphs.js`: gallery of the 12,420 glyphs with search, set filter, size slider and click-to-copy.

See [usage.md](usage.md) for install and preview commands and [scripts.md](scripts.md) for building these assets.
