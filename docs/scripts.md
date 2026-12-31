# Uso de los scripts — XFont

Los comandos asumen que partís del directorio padre del repo (clon típico: `git clone https://github.com/xscriptor-colors/fonts && cd fonts`); si ya estás dentro de `fonts/`, omití el `cd fonts`. Todas las rutas son relativas a la raíz del repo (`fonts/`).

## Entorno

```sh
cd fonts
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
```

- `scripts/requirements.txt`: `fonttools>=4.69`, `brotli>=1.1` (necesario para WOFF2).
- `scripts/requirements-trace.txt`: `potracer>=0.0.4`, `pillow>=10`, `numpy>=2`; solo si se quiere re-vectorizar el logo de Kavrion u otra imagen (no hace falta para reconstruir las fuentes: los paths ya están en `src/symbols.json`).
- Los scripts Python usan `#!/usr/bin/env python3`; se invocan con `.venv/bin/python` para asegurar dependencias.
- Los `.sh` usan `PYTHON` si está definido, si no `.venv/bin/python`, si no `python3`.

## Resumen rápido

| Script | Entrada principal | Salida principal |
|---|---|---|
| `scripts/fetch_resources.sh` | URLs pineadas (Hack 3.003, FontPatcher 3.5.1, FontForge AppImage 20251009, `glyphnames.json`) | `tools/`, `refs/NerdFonts-glyphnames-3.5.1.json`, `LICENSES/icons/` |
| `scripts/build_fonts.sh [patrón]` | `src/symbols.json`, `src/watermark.json`, `tools/` | 12 TTF en `fonts/`, `src/xglyphs.ttf`, `build/logs/*.log`, `build/raw/` |
| `scripts/verify_family.py` | 12 TTF + `refs/` + `src/` + `tools/Hack-v3.003/` | `manifest.json`, `MANIFEST.md`; código 0/1 |
| `scripts/web_subsets.sh` | 12 TTF | `web/*-base.woff2`, `web/*-icons.woff2`, `web/fonts.css`, logs `*-web.log` |
| `scripts/build_preview.py` | `XFont-Regular.ttf`, `refs/glyphnames`, `src/symbols.json` | `preview-glyphs.js` |
| `scripts/build_docs.py` | TTF, `refs/`, `src/`, `manifest.json`, logs | `docs/glifos.md`, `.csv`, `.json`, `glifos-resumen.md`, `salidas.md` |
| `scripts/make_symbol_font.py` | `src/symbols.json` o flags de un glifo | TTF de símbolos (`src/xglyphs.ttf`) |
| `scripts/apply_micro_x.py` | TTF parcheado + `src/symbols.json` | TTF con los 7 glifos custom a tamaño exacto |
| `scripts/watermark_x.py` | TTF + `src/watermark.json` | TTF con la x incrustada en cada glifo con contorno |
| `scripts/rename_font.py` | TTF + nombre de familia/estilo | TTF renombrado (nameID 1/2/3/4/6/16/17/18) |
| `scripts/inspect_font.py` | TTF/OTF/WOFF2 | inventario y cobertura por stdout (o `--json`) |
| `scripts/subset_font.py` | fuente + subset | WOFF2/WOFF/TTF subseteado |

## Reproducción completa

```sh
cd fonts
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
scripts/fetch_resources.sh
JOBS=6 scripts/build_fonts.sh
.venv/bin/python scripts/verify_family.py --write-manifest
JOBS=6 scripts/web_subsets.sh
.venv/bin/python scripts/build_preview.py
.venv/bin/python scripts/build_docs.py
```

Tiempos medidos (24 hilos): build ~3 min 38 s con `JOBS=6`; subsets web ~54 s; verificación ~10 s. `build_fonts.sh` ya llama a `fetch_resources.sh` al inicio.

## `scripts/fetch_resources.sh`

- Sin argumentos. Descarga si falta y verifica SHA-256 de:
  - Hack 3.003 TTF: `https://github.com/source-foundry/Hack/releases/download/v3.003/Hack-v3.003-ttf.zip`
  - FontPatcher v3.5.1: `https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/FontPatcher.zip`
  - FontForge AppImage 20251009: `https://github.com/fontforge/fontforge/releases/download/20251009/FontForge-2025-10-09-Linux-x86_64.AppImage`
  - `glyphnames.json` v3.5.1: `https://raw.githubusercontent.com/ryanoasis/nerd-fonts/v3.5.1/glyphnames.json`
- Extrae Hack en `tools/Hack-v3.003/`, FontPatcher en `tools/FontPatcher-v3.5.1/`, marca ejecutable el AppImage y copia las licencias de `src/glyphs` a `LICENSES/icons/`.
- Salida esperada: bloque `Recursos listos:` con las rutas. Si un checksum no coincide, sale con error y no continúa.
- Log capturado: `build/logs/fetch_resources.log`.

## `scripts/build_fonts.sh`

```sh
JOBS=6 scripts/build_fonts.sh                 # las 12 fuentes
JOBS=2 scripts/build_fonts.sh XFontMono-Bold  # solo las que contengan el patrón
```

- Argumento opcional: subcadena del nombre de salida (`XFont-Regular`, `XFontMono`, `XFontPropo`, etc.); si se omite, construye las 12.
- Variables: `JOBS` (paralelismo, por defecto 4), `PYTHON`, `FONTFORGE_APPIMAGE` (para usar otro FontForge/AppImage; si no, busca `fontforge` en `PATH`).
- Pasos por fuente:
  1. `make_symbol_font.py src/xglyphs.ttf --spec src/symbols.json`.
  2. `font-patcher BASE --complete --custom src/xglyphs.ttf --name <FamiliaPS>-<EstiloPS> [--mono | --variable-width-glyphs] -out build/raw/<target>/ --no-progressbars --quiet`.
  3. `rename_font.py` para normalizar familia (`XFont`, `XFont Mono`, `XFont Propo`) y estilo (`Regular`, `Bold`, `Italic`, `Bold Italic`).
  4. `apply_micro_x.py`: fija tamaño/posición exactos de los 7 glifos custom (5 micro-x + 2 brand).
  5. `watermark_x.py`: incrusta la x de 256 u según `src/watermark.json` en cada glifo con contorno salvo los micro-x.
- Matriz: `XFont`, `XFontMono`, `XFontPropo` × `Regular`, `Bold`, `Italic`, `BoldItalic`; bases `tools/Hack-v3.003/ttf/Hack-{Regular,Bold,Italic,BoldItalic}.ttf`.
- Salidas: `fonts/XFont*.ttf` (12), `src/xglyphs.ttf`, `build/raw/<target>/*.ttf` (intermedios), `build/logs/symbols.log`, `build/logs/<target>.log`, y stdout con líneas `[build]` / `[ok]` + resumen.
- Si falla font-patcher, imprime error y las últimas 20 líneas del log y devuelve código distinto de 0.
- Log de la última corrida completa: `build/logs/build_all*.log` (el más reciente es el vigente).

## `scripts/verify_family.py`

```sh
.venv/bin/python scripts/verify_family.py                  # informe por stdout
.venv/bin/python scripts/verify_family.py --quiet          # solo errores / resumen final
.venv/bin/python scripts/verify_family.py --write-manifest # además escribe manifest.json y MANIFEST.md
```

Comprueba por cada una de las 12 fuentes:

- Nombres: familia, subestilo, full name, PostScript, typographic family/subfamily; sin palabras reservadas `bitstream`/`vera`.
- Licencias: `nameID 0` contiene Source Foundry/Bitstream; `nameID 13` contiene MIT + Bitstream; `nameID 14` URL de licencia.
- Cobertura: 10,617/10,617 codepoints de `refs/NerdFonts-glyphnames-3.5.1.json`; todos los codepoints de la base Hack del estilo.
- Glifos custom: 5 micro-x con bbox exacto, centrado y `hmtx`; 2 brand presentes y no vacíos.
- x incrustada: últimos 8 puntos de cada glifo elegible (no vacío, no micro-x) iguales a la x esperada según `src/watermark.json` y el avance.
- Escribe en `manifest.json` (completo, con SHA-256) y `MANIFEST.md` (tabla resumida). Devuelve código 1 si algo falla.

Salida esperada (resumen): 12 líneas `[OK] ... | micro-x 5/5 | brand 2/2 | x en glifos N/N` y `OK: 12/12 fuentes verificadas, 37,650,092 bytes totales`.

## `scripts/web_subsets.sh`

```sh
JOBS=6 scripts/web_subsets.sh
```

- Variables: `JOBS`, `PYTHON`.
- Por cada TTF genera:
  - `web/<target>-base.woff2`: todos los codepoints no-PUA (texto/símbolos base).
  - `web/<target>-icons.woff2`: PUA `E000-F8FF`, `F0000-FFFFD`, `100000-10FFFD` (iconos Nerd Fonts + brand + micro-x).
- Genera `web/fonts.css` con 24 caras `@font-face` (12 variantes × base/iconos) y `unicode-range` complementario; `font-display: swap`.
- Logs: `build/logs/<target>-web.log`; stdout `[web] <target>` + resumen final.
- `web/fonts.css` se reescribe completo en cada ejecución.

## `scripts/build_preview.py`

```sh
.venv/bin/python scripts/build_preview.py
```

- Lee `XFont-Regular.ttf`, `refs/NerdFonts-glyphnames-3.5.1.json` y `src/symbols.json`.
- Escribe `preview-glyphs.js` (asigna `window.XFONT_PREVIEW` con `total`, `groups` y `glyphs`).
- Catálogo: 12,420 glifos en 19 grupos (excluye 2 controles U+0000 y U+000D); incluye `c`, `h` (hex), `n` (nombres), `g` (grupo) y `m` (tamaño) para micro-x.
- Salida por stdout: recuento total, grupos con conteos y codepoints mapeados/excluidos.
- `preview.html` consume ese JS para la galería con búsqueda, filtro por set, deslizador y copia al clic.

## `scripts/build_docs.py`

```sh
.venv/bin/python scripts/build_docs.py
```

- No requiere argumentos. Genera en `docs/`:
  - `glifos.md`: catálogo completo legible (12,420 filas agrupadas, con código, carácter HTML, nombres/alias, tipo y tamaño).
  - `glifos.csv`: `codepoint,hex,char,name,aliases,group,group_label,kind,size_units`.
  - `glifos.json`: catálogo machine-readable con metadatos, grupos, watermark y totales.
  - `glifos-resumen.md`: conteos y rangos por grupo, brand y micro-x.
  - `salidas.md`: inventario de artefactos, verificación, extractos reales de logs e inventario de `build/logs/` (usa `manifest.json` y logs si existen).
- Si falta `XFont-Regular.ttf` o algún glifo custom, devuelve error.
- Salida por stdout: total catalogado, grupos, tipos, excluidos y confirmación de `docs/salidas.md`.

## `scripts/make_symbol_font.py`

```sh
.venv/bin/python scripts/make_symbol_font.py src/xglyphs.ttf --spec src/symbols.json
```

- Flags de un solo glifo: `--glyph-name`, `--codepoint` (hex, p. ej. `F1B00`), `--path` (atributo `d` SVG), `--viewbox "minx miny ancho alto"` (por defecto `0 0 100 100`), `--size` (tamaño máximo exacto en unidades de fuente; si se omite ajusta a la celda), `--advance` (1233), `--upem` (2048), `--family`, `--style`, `--copyright`.
- Modo `--spec JSON`: `{"family","style","upem","advance","copyright","glyphs":[{"name","codepoint","path","viewbox","size","advance"}]}`. Campos extra usados por el proyecto: `kind` (`micro`/`brand`) y `skip_watermark` (bool) — los leen `watermark_x.py`, `verify_family.py`, `build_preview.py`, `build_docs.py`.
- Acepta paths SVG con líneas y curvas Bézier cúbicas: se convierten a cuadráticas con `Cu2QuPen` antes de `TTGlyphPen`.
- Salida: TTF de símbolos con `.notdef` + glifos; por stdout lista nombre, codepoint, bbox y total.

## `scripts/apply_micro_x.py`

```sh
.venv/bin/python scripts/apply_micro_x.py XFont-Regular.ttf --spec src/symbols.json
```

- Corrige en el TTF parcheado los 7 glifos custom (5 micro-x + 2 brand): recalcula contorno con `make_glyph` (tamaño/centro exactos), actualiza `glyf`, `hmtx` (`advance`, `lsb=xMin`) y guarda (in-place salvo `--output`).
- `font-patcher --custom` reescala los glifos custom; este paso restaura el tamaño real (micro-x 32–208 u; brand 1100 u).
- Salida: `Glifos custom corregidos en <archivo>: 7` + línea por glifo con bbox y avance. Falla si falta un codepoint del spec.

## `scripts/watermark_x.py`

```sh
.venv/bin/python scripts/watermark_x.py XFont-Regular.ttf \
  --config src/watermark.json --symbols src/symbols.json
```

- Lee `src/watermark.json`: `size` (256 u), `stroke` (12, % del viewbox), `right_margin` (8), `bottom_margin` (12), `default_advance` (1233), `skip_empty` (true), `skip_micro` (true).
- Para cada glifo simple con contorno (todos los de la fuente): añade 2 contornos / 8 puntos al final (dos trapecios que forman una x) en la esquina inferior derecha del descender; actualiza `endPtsOfContours`, `numberOfContours`, flags, bounds, `hmtx` (`lsb = xMin`) y `head` bbox global.
- Omite glifos vacíos (`numberOfContours<=0`, 21) y los glifos con `skip_watermark`/`kind=micro` (5 micro-x). Los 2 brand sí llevan x.
- Con `size=256`: bbox `[969, -471, 1225, -215]` sobre avance 1233, UPM 2048.
- Salida: `Watermark x en <archivo>: N glifos | omitidos vacíos: 21 | omitidos micro-x: 5 | x de 256u (stroke 12%) bbox [...] | +N contornos`.
- Solo TTF (`glyf`); si el font tuviera glifos compuestos no los maneja (los actuales son todos simples).

## `scripts/rename_font.py`

```sh
.venv/bin/python scripts/rename_font.py entrada.ttf salida.ttf --family "XFont Mono" --style Bold
```

- Opciones: `--family` (obligatoria), `--style` (por defecto el actual), `--full-name`, `--ps-name`.
- Actualiza nameID 1 (familia legacy), 2 (subfamilia), 3 (UniqueID), 4 (full name), 6 (PostScript), 16/17 (typographic), 18 (compatible full si existe); conserva 0, 5 (versión), 13 (licencia) y 14 (URL).
- Estilos RIBBI (`Regular`, `Bold`, `Italic`, `Bold Italic`): familia legacy = family. Para el resto: nameID 1 = `family style`, nameID 2 = `Regular`, y 16/17 con family/style.
- Bloquea nombres que contengan `Bitstream` o `Vera` (Reserved Font Names de la licencia Vera).
- Solo TTF (`glyf`); para OTF/CFF usar FontForge/font-patcher. Salida: resumen de nombres resultantes.

## `scripts/inspect_font.py`

```sh
.venv/bin/python scripts/inspect_font.py XFont-Regular.ttf
.venv/bin/python scripts/inspect_font.py XFont-Regular.ttf --json
.venv/bin/python scripts/inspect_font.py fuente.ttf --reference refs/NerdFonts-glyphnames-3.5.1.json
```

- Opciones: `--reference`, `--no-default-reference`, `--json`.
- Informa: tamaño, flavor, tablas, familia/estilo/full/PostScript/typographic, versión, copyright, licencia, UPM, hhea, peso OS/2, glifos totales, `numGlyphs`, cmap, PUA/no-PUA, rango, anchos más comunes, features GSUB/GPOS y cobertura contra `glyphnames.json` (nombre/version, únicos, faltantes por prefijo).
- Con la referencia por defecto (`refs/NerdFonts-glyphnames-3.5.1.json`) reporta cobertura 10,617/10,617 en las 12 fuentes actuales. Devuelve 1 si el archivo no se puede abrir.

## `scripts/subset_font.py`

```sh
.venv/bin/python scripts/subset_font.py XFont-Regular.ttf salida.woff2
.venv/bin/python scripts/subset_font.py XFont-Regular.ttf iconos.woff2 --only-unicodes e0b0-e0b3,23fb,ea60-ec84
.venv/bin/python scripts/subset_font.py XFont-Regular.ttf base.woff2 --add-unicodes f1b05,f1b06
.venv/bin/python scripts/subset_font.py XFont-Regular.ttf full.woff2 --full
```

- Por defecto: todos los codepoints no-PUA (texto base).
- `--add-unicodes SPEC`: añade codepoints/rangos hex (coma) al subset base.
- `--only-unicodes SPEC`: solo esos codepoints/rangos (acepta prefijo `U+`).
- `--full`: todos los codepoints del cmap.
- `--flavor auto|woff2|woff|ttf`: por defecto `auto` según extensión de salida; `woff2` requiere `brotli`.
- `--layout-features` (por defecto `*`), `--no-drop-pfed` (conservar tabla privada de FontForge; por defecto se elimina `PfEd`).
- Salida: `Entrada/Salida` bytes y porcentaje, codepoints solicitados/incluidos/ausentes (muestra), flavor. Falla si el subset queda vacío o falta brotli para WOFF2.

## Logs y limpieza

- `build/logs/symbols.log`: salida de `make_symbol_font.py`.
- `build/logs/<target>.log`: salida completa de `font-patcher` + renombrado + `apply_micro_x.py` + `watermark_x.py` para cada TTF.
- `build/logs/<target>-web.log`: salida de `subset_font.py` para base e iconos.
- `build/logs/build_all_*.log` y `web_all_*.log`: resúmenes de corridas completas.
- Para limpiar temporales de prueba en kitty: `rm -rf /tmp/xfont-kitty`. Para reconstruir desde cero: borrar `XFont*.ttf`, `src/xglyphs.ttf`, `web/*`, `preview-glyphs.js`, `manifest.json`, `MANIFEST.md`, `docs/glifos.*`, `docs/glifos-resumen.md`, `docs/salidas.md` y volver a correr la reproducción completa.
