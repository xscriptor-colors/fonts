# Font names by interface

How to call XFont and XFont Splited from terminals, CSS, desktop apps, fontconfig and documents. The folder name `XFont-Splited` is **not** a family name: use the spaced family names from the tables.

## Families

| Use case | Normal family | Splited family (x only on icons) | Files |
|---|---|---|---|
| Terminal / monospace | `XFont Mono` | `XFont Mono Splited` | `XFontMono-*.ttf` / `XFontMonoSplited-*.ttf` |
| Standard Nerd Font widths | `XFont` | `XFont Splited` | `XFont/XFont-*.ttf` / `XFontSplited-*.ttf` |
| Proportional / GUI | `XFont Propo` | `XFont Propo Splited` | `XFontPropo-*.ttf` / `XFontPropoSplited-*.ttf` |

Normal files live in `XFont/`; Splited files live in `XFont-Splited/`.

## Styles and PostScript names

Every family (normal and Splited) includes four styles:

| Style | Weight | CSS style | File / PostScript suffix | Example normal | Example Splited |
|---|---:|---|---|---|---|
| Regular | 400 | normal | `Regular` | `XFont-Regular` | `XFontSplited-Regular` |
| Bold | 700 | normal | `Bold` | `XFont-Bold` | `XFontSplited-Bold` |
| Italic | 400 | italic | `Italic` | `XFont-Italic` | `XFontSplited-Italic` |
| Bold Italic | 700 | italic | `BoldItalic` | `XFont-BoldItalic` | `XFontSplited-BoldItalic` |

For `XFont Mono`, `XFont Propo`, `XFont Mono Splited` and `XFont Propo Splited`, keep the family prefix and add the same suffix: `XFontMono-Bold`, `XFontPropo-Italic`, `XFontMonoSplited-BoldItalic`, `XFontPropoSplited-Regular`.

## Terminal / kitty

In `kitty.conf`:

```conf
font_family      XFont Mono
# or:
font_family      XFont Mono Splited
```

Quick test: `kitty -o font_family="XFont Mono" -o font_size=14` or `kitty -o font_family="XFont Mono Splited" -o font_size=14`. Kitty selects Bold and Italic automatically from the same family.

If an application asks for a PostScript name instead of a family, use names such as `XFontMono-Regular`, `XFontMonoSplited-BoldItalic` or `XFontPropo-Italic`.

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

- Normal families: `"XFont"`, `"XFont Mono"`, `"XFont Propo"`.
- Splited families: `"XFont Splited"`, `"XFont Mono Splited"`, `"XFont Propo Splited"`.
- `web/fonts.css` and `web/*.woff2` cover the **normal** XFont families only. For Splited on the web, create WOFF2 subsets with `scripts/subset_font.py` and declare them with `@font-face` using the ` ... Splited` family names.

## Desktop apps, editors and design tools

Choose the family in the font menu and the style in the style menu:

- Normal: `XFont`, `XFont Mono`, `XFont Propo`.
- Splited: `XFont Splited`, `XFont Mono Splited`, `XFont Propo Splited`.

Use `Mono` for terminals, IDEs and code editors; `Propo` for document, office, design and UI use; plain `XFont` for standard Nerd Font width.

## fontconfig (Linux)

```sh
fc-list | grep -i XFont
fc-match "XFont Mono"
fc-match "XFont Mono Splited:bold:italic"
```

## LaTeX (fontspec / XeLaTeX or LuaLaTeX)

```tex
\setmonofont{XFont Mono}
% Splited:
\setmonofont{XFont Mono Splited}
```

## Summary of exact names

| Kind | Normal | Splited |
|---|---|---|
| Family (mono) | `XFont Mono` | `XFont Mono Splited` |
| Family (standard) | `XFont` | `XFont Splited` |
| Family (proportional) | `XFont Propo` | `XFont Propo Splited` |
| Files | `XFont/XFont*.ttf` | `XFontSplited-*.ttf`, `XFontMonoSplited-*.ttf`, `XFontPropoSplited-*.ttf` in `XFont-Splited/` |
| PostScript examples | `XFontMono-Regular`, `XFontMono-BoldItalic` | `XFontMonoSplited-Regular`, `XFontMonoSplited-BoldItalic` |
