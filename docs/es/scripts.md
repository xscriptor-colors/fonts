# Scripts y reproducción — XFont

Los comandos parten del directorio padre del repo (`git clone https://github.com/xscriptor-colors/fonts && cd fonts`); si ya estás en `fonts/`, omití `cd fonts`. Todas las rutas son relativas a la raíz (`fonts/`). Las salidas reales y el inventario de logs están en [salidas.md](salidas.md).

## Entorno

```sh
cd fonts
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
```

`scripts/requirements.txt` instala `fonttools>=4.69` y `brotli>=1.1` (necesario para WOFF2). `scripts/requirements-trace.txt` (`potracer>=0.0.4`, `pillow>=10`, `numpy>=2`) solo hace falta para re-vectorizar logos; los paths ya están en `src/symbols.json`. Los scripts Python se invocan con `.venv/bin/python`; los `.sh` usan `PYTHON` si está definido, si no `.venv/bin/python`, si no `python3`.

## Scripts

| Script | Función |
|---|---|
| `scripts/fetch_resources.sh` | Descarga y verifica por SHA-256 Hack 3.003, FontPatcher 3.5.1, FontForge AppImage 20251009 y `glyphnames.json`; deja `tools/`, `refs/` y `LICENSES/icons/`. Log: `build/logs/fetch_resources.log`. |
| `scripts/build_fonts.sh [patrón]` | Parchea (`--complete`, `--custom`, `--mono` o `--variable-width-glyphs`), renombra y aplica micro-x, marca y x incrustada. Salida: 12 TTF, `src/xglyphs.ttf`, `build/raw/`, logs. |
| `scripts/verify_family.py` | Verifica nombres, licencias, cobertura Nerd Fonts, base Hack, micro-x, marca y x incrustada. Con `--write-manifest` escribe `XFont/manifest.json` y `XFont/MANIFEST.md`; con `--splited` verifica la variante de `XFont-Splited/`; devuelve 1 si algo falla. |
| `scripts/web_subsets.sh` | Genera `web/*-base.woff2`, `web/*-icons.woff2` y `web/fonts.css` (24 caras). |
| `scripts/build_preview.py` | Genera `preview-glyphs.js` con los 12,420 glifos y 19 grupos. |
| `scripts/build_splited.sh [patrón]` | Construye la variante de 12 TTF en `XFont-Splited/` (x incrustada solo en glifos de icono; familias `* Splited`). Variables `JOBS`, `PYTHON`, `FONTFORGE_APPIMAGE`. |
| `scripts/build_docs.py` | Genera los catálogos bilingües (`docs/es/`, `docs/en/`), los datos (`docs/glifos.csv`, `docs/glifos.json`) y los inventarios de salidas (`docs/es/salidas.md`, `docs/en/outputs.md`). |
| `scripts/make_symbol_font.py` | Genera la fuente de símbolos TTF (`src/xglyphs.ttf`) desde `src/symbols.json` o desde flags de un glifo; admite `size` exacto y curvas Bézier. |
| `scripts/apply_micro_x.py` | Fija tamaño y posición exactos de los 7 glifos custom (5 micro-x + 2 marca) en cada TTF parcheado. |
| `scripts/watermark_x.py` | Incrusta la x de 256 u en cada glifo con contorno según `src/watermark.json`; omite vacíos y micro-x. |
| `scripts/rename_font.py` | Normaliza familia, estilo, full name, PostScript y nombres tipográficos (nameID 1/2/3/4/6/16/17/18); bloquea "Bitstream" y "Vera". |
| `scripts/inspect_font.py` | Inventario y cobertura de codepoints; acepta `--json` y `--reference`. |
| `scripts/subset_font.py` | Subsets WOFF2/WOFF/TTF; por defecto toma los no-PUA; acepta `--only-unicodes`, `--add-unicodes` y `--full`. |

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

Para la variante Splited: `JOBS=6 scripts/build_splited.sh` y `.venv/bin/python scripts/verify_family.py --splited --write-manifest`; ver [../../XFont-Splited/README.md](../../XFont-Splited/README.md). `build_fonts.sh` llama a `fetch_resources.sh` al inicio; el paso explícito deja el log de la descarga. Un checksum que no coincide aborta la descarga. Tiempos medidos en 24 hilos: build ~3 min 38 s con `JOBS=6`; subsets web ~54 s; verificación ~10 s. El repo ya trae los TTF, `web/`, `preview-glyphs.js` y el catálogo; la reproducción solo hace falta para reconstruir.

## Opciones clave

- **`scripts/build_fonts.sh [patrón]`**: el patrón es opcional y filtra por subcadena del nombre de salida (`XFont-Regular`, `XFontMono`, `XFontPropo`). Variables: `JOBS` (paralelismo, por defecto 4), `PYTHON` y `FONTFORGE_APPIMAGE` (si no, busca `fontforge` en `PATH`). Orden por fuente: `make_symbol_font.py`, `font-patcher`, `rename_font.py`, `apply_micro_x.py` y `watermark_x.py`.
- **`scripts/verify_family.py`**: `--quiet` deja solo errores y resumen final; `--write-manifest` regenera `XFont/manifest.json` y `XFont/MANIFEST.md`.
- **`scripts/web_subsets.sh`**: variables `JOBS` y `PYTHON`. Base: todos los no-PUA. Iconos: PUA `E000-F8FF`, `F0000-FFFFD` y `100000-10FFFD`. Reescribe `web/fonts.css` completo.
- **`scripts/watermark_x.py archivo.ttf --config src/watermark.json --symbols src/symbols.json`**: lee `size` (256), `stroke` (12), `right_margin` (8), `bottom_margin` (12), `skip_empty` y `skip_micro`. Solo TTF (`glyf`).
- **`scripts/apply_micro_x.py archivo.ttf --spec src/symbols.json`**: modifica in-place; `--output` cambia el destino. Falla si falta un codepoint del spec.
- **`scripts/make_symbol_font.py`**: modo `--spec JSON` o flags de un glifo (`--glyph-name`, `--codepoint`, `--path`, `--viewbox`, `--size`, `--advance`, `--upem`).
- **`scripts/subset_font.py entrada.ttf salida.woff2`**: `--flavor auto|woff2|woff|ttf`, `--layout-features` y `--no-drop-pfed`.

## Logs y salidas

- `build/logs/symbols.log`: salida de `make_symbol_font.py`.
- `build/logs/<target>.log`: `font-patcher` + renombrado + `apply_micro_x.py` + `watermark_x.py` por TTF.
- `build/logs/<target>-web.log`: subsets base e iconos por TTF.
- `build/logs/build_all_*.log` y `web_all_*.log`: resúmenes de corridas completas; el más reciente es el vigente.
- Artefactos: 12 TTF en `XFont/`, `src/xglyphs.ttf`, `web/*.woff2` + `web/fonts.css`, `preview-glyphs.js`, `XFont/manifest.json`, `XFont/MANIFEST.md` y el catálogo en `docs/`. Inventario, extractos y conteos en [salidas.md](salidas.md).

Para limpiar la prueba temporal de kitty: `rm -rf /tmp/xfont-kitty`. Para reconstruir desde cero, borrá los TTF, `src/xglyphs.ttf`, `web/*`, `preview-glyphs.js`, `XFont/manifest.json`, `XFont/MANIFEST.md`, `docs/glifos.csv`, `docs/glifos.json` y los catálogos/salidas generados en `docs/es/` y `docs/en/`, y corré la reproducción completa.
