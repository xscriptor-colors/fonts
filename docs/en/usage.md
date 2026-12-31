# Usage

Paths are relative to the repository root (`fonts/`). Commands assume you start in the parent directory of the repository; if you are already inside `fonts/`, skip `cd fonts`.

```sh
git clone https://github.com/xscriptor-colors/fonts && cd fonts
```

## Local install

```sh
cp XFont/XFont*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i XFont
```

The families exposed to applications are `XFont`, `XFont Mono` and `XFont Propo` (plus `XFont Splited`, `XFont Mono Splited` and `XFont Propo Splited` from `XFont-Splited/`), each with Regular, Bold, Italic and Bold Italic styles. Exact family, style, PostScript and per-interface names are in [names.md](names.md).

## Web usage

`web/fonts.css` defines 24 `@font-face` faces (base and icon subsets for the 12 variants) with complementary `unicode-range` rules. Load it from a page served at the repository root:

```html
<link rel="stylesheet" href="web/fonts.css">
```

Use `font-family: "XFont Mono";` (or `XFont` / `XFont Propo`) and a weight/style supported by the family. Serve over HTTP instead of `file://`:

```sh
python3 -m http.server 8000
# open http://localhost:8000/preview.html
```

## Preview

`preview.html` shows the 12 variants, icons, the embedded x watermark, brand glyphs and micro-x. It includes a 12,420-glyph gallery with search, set filter, size slider and click-to-copy, backed by `preview-glyphs.js`.

```sh
python3 -m http.server 8000
# open http://localhost:8000/preview.html
```

## Temporary kitty test

Test the fonts in kitty without installing them system-wide:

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

Inside that window, inspect sample glyphs:

```sh
python3 -c 'print(chr(0xF1B05), chr(0xF1B06), chr(0xF1B00), chr(0xF1B04), chr(0xF120))'
```

Your normal kitty configuration is untouched. Clean up afterwards:

```sh
rm -rf /tmp/xfont-kitty
```

## Usage and license notes

- XFont is free to use in terminals, websites and commercial or non-commercial projects under SIL OFL 1.1.
- Modifying and redistributing the fonts is allowed under OFL 1.1; keep the notices and do not use third-party reserved names.
- Selling the fonts by themselves is not allowed.
- Scripts, documentation, preview and original separable designs (embedded x watermark, micro-x) are MIT.
- Brand glyphs X Linux / Kavrion come from GPL-3.0-or-later projects owned by X and are included under OFL 1.1 with owner authorization.

Full details: [licensing.md](licensing.md) and [../../LICENSES/README.md](../../LICENSES/README.md). Not legal advice.
