# XFont

XFont is a typeface family derived from Hack 3.003 with all Nerd Fonts 3.5.1 glyphs, two brand glyphs, an embedded x watermark in every outlined glyph, and five extra micro-x glyphs. It ships as 12 static TTF files: three widths across four styles.

## Quick facts

- 12 TTFs: families `XFont`, `XFont Mono`, `XFont Propo` × styles Regular, Bold, Italic, Bold Italic.
- 10,617/10,617 unique Nerd Fonts 3.5.1 codepoints, plus the complete Hack 3.003 base of each style.
- 2 brand glyphs (`xfont-xlinux` U+F1B05, `xfont-kavrion` U+F1B06) and 5 micro-x glyphs (U+F1B00–U+F1B04).
- 12,447–12,529 glyphs per font; 37,650,092 bytes total across the 12 TTFs.
- Embedded x watermark: 256 units on a 2048 UPM grid (12.5% em, stroke 12%), bbox `[969, -471, 1225, -215]`, bottom-right of the cell, in every outlined glyph except the 5 micro-x.
- Variant **XFont-Splited** in `XFont-Splited/`: same 12 fonts with the embedded x only on icon glyphs (base Hack text has no x). See [XFont-Splited/README.md](XFont-Splited/README.md).
- Glyph catalog: 12,420 glyphs in 19 groups (10,617 Nerd Fonts + 2 brand + 5 micro-x + 1,796 non-PUA base; excludes 2 controls U+0000 and U+000D).
- Web: 24 WOFF2 subsets in `web/` plus `web/fonts.css`; preview gallery in `preview.html` + `preview-glyphs.js`.
- Not a variable font: each style is a separate file.

## Variants

| Family | Files | Icon behavior |
|---|---|---|
| XFont | `XFont-Regular.ttf`, `XFont-Bold.ttf`, `XFont-Italic.ttf`, `XFont-BoldItalic.ttf` | Standard: icons ~1.5 cells wide, 1-cell advance |
| XFont Mono | `XFontMono-*.ttf` | Forced monospace: icons 1 cell wide |
| XFont Propo | `XFontPropo-*.ttf` | Proportional icons |

Every family includes Regular, Bold, Italic and Bold Italic. See `XFont/MANIFEST.md` and `XFont/manifest.json` for SHA-256 hashes and per-file metrics.

## Quick start

Commands assume you start in the parent directory of the repository; if you are already inside `fonts/`, skip `cd fonts`.

```sh
git clone https://github.com/xscriptor-colors/fonts && cd fonts
```

Install locally:

```sh
cp XFont/XFont*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i XFont
```

Preview (serve over HTTP to avoid `file://` restrictions):

```sh
python3 -m http.server 8000
# open http://localhost:8000/preview.html
```

Temporary kitty test without installing:

```sh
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

Clean up with `rm -rf /tmp/xfont-kitty`. See `docs/en/usage.md` for details.

## Documentation

- `docs/en/README.md`: English documentation index.
- `docs/en/fonts.md`: variants, glyph composition, watermark, brand glyphs, micro-x, catalog and web summary.
- `docs/en/names.md`: family, style, PostScript and interface names (kitty, CSS, apps, fontconfig, LaTeX).
- `docs/en/usage.md`: install, web usage, preview and temporary kitty test.
- `docs/en/scripts.md`: scripts, reproduction flow, options and logs.
- `docs/en/outputs.md`: generated outputs inventory.
- `docs/en/glyphs.md` and `docs/en/glyphs-summary.md`: generated glyph catalog.
- `docs/en/licensing.md`: license summary; full map in `LICENSES/README.md`.
- `ROADMAP.md`, `CREDITS.md`, `XFont/MANIFEST.md`, `src/brand/README.md`: roadmap, credits, manifest and brand provenance.
- `docs/es/README.md`: Spanish documentation.
- `docs/es/nombres.md`: nombres de familia, estilo, PostScript e interfaces (kitty, CSS, apps, fontconfig, LaTeX).

## License

- Compiled fonts (`XFont/XFont*.ttf`, `web/*.woff2`): SIL OFL 1.1 (`LICENSE`, `OFL.txt`).
- Scripts, documentation, preview and original separable designs (embedded x watermark, micro-x): MIT (`LICENSE-MIT`).
- Brand glyphs X Linux / Kavrion: GPL-3.0-or-later projects owned by X; glyphs included in XFont under OFL 1.1 with owner authorization (`LICENSES/XLinux-Kavrion-GPL.md`, `LICENSES/GPL-3.0-or-later.txt`).
- Font Logos (`linux-*`): unlicensed upstream, included by `--complete`.
- Copyright holder: X <x@xscriptor.com>. Not legal advice.
