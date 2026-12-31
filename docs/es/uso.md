# Uso — XFont

El repo es `github.com/xscriptor-colors/fonts`; al clonarlo queda la carpeta `fonts/`. Los comandos parten del directorio padre del repo; si ya estás en `fonts/`, omití `cd fonts`.

Los nombres exactos de familia, estilo, PostScript y por interfaz (kitty, CSS, apps, fontconfig, LaTeX) están en [nombres.md](nombres.md).

## Instalación local

Los 12 TTF están en `XFont/`. En Linux:

```sh
cd fonts
cp XFont/XFont*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i XFont
```

Tras copiarlos quedan disponibles las familias `XFont`, `XFont Mono` y `XFont Propo`, cada una con Regular, Bold, Italic y Bold Italic. En kitty, por ejemplo: `font_family="XFont Mono"`. Para desinstalar, borrá los `XFont/XFont*.ttf` de `~/.local/share/fonts/` y repetí `fc-cache -f`.

## Uso web

`web/fonts.css` reúne las 24 caras `@font-face` (12 variantes, base + iconos) con `unicode-range` complementario y `font-display: swap`. Los subsets base cubren el texto no-PUA (~107–115 KB por archivo); los de iconos cubren el PUA completo, incluidos marca y micro-x (~1.01–1.12 MB).

Enlazá `web/fonts.css` desde la página y serví el repo por HTTP:

```sh
cd fonts
python3 -m http.server 8000
```

Abrir `http://localhost:8000/preview.html`. No uses `file://` para el preview: las restricciones del navegador pueden impedir la carga de los WOFF2 y de `preview-glyphs.js`.

## Preview

`preview.html` + [../../preview-glyphs.js](../../preview-glyphs.js) muestran las 12 variantes, iconos, x incrustada, glifos de marca y micro-x. La galería incluye los 12,420 glifos con búsqueda por nombre o codepoint, filtro por set, deslizador de tamaño y copia al clic.

## Probar en kitty sin instalar

Este flujo usa un fontconfig temporal en `/tmp/xfont-kitty` y no toca la instalación del sistema:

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

Dentro de esa ventana:

```sh
python3 -c 'print(chr(0xF1B05), chr(0xF1B06), chr(0xF1B00), chr(0xF1B04), chr(0xF120))'
```

Al cerrar, kitty normal no cambia. Limpiar con `rm -rf /tmp/xfont-kitty`.

## Licencias de uso

Usar XFont en terminal, web o proyectos comerciales es gratis bajo SIL OFL 1.1; también podés embeberla y redistribuirla conservando los avisos. Vender la fuente por sí sola no está permitido. Si la modificás y redistribuís, sigue bajo OFL 1.1 y no puede usar nombres reservados ajenos. Los scripts, docs, preview y diseños propios van bajo MIT; los glifos de marca X Linux y Kavrion tienen origen GPL-3.0-or-later y se incluyen con autorización del dueño; Font Logos (`linux-*`) figura como unlicensed en upstream.

Detalle en [licencias.md](licencias.md) y [../../LICENSES/README.md](../../LICENSES/README.md). Este texto no es asesoría legal.
