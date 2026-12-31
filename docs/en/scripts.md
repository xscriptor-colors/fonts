# Scripts

Paths are relative to the repository root (`fonts/`). Commands assume you start in the parent directory of the repository; if you are already inside `fonts/`, skip `cd fonts`.

## Environment

```sh
git clone https://github.com/xscriptor-colors/fonts && cd fonts
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
```

- `scripts/requirements.txt`: `fonttools>=4.69`, `brotli>=1.1`. `scripts/requirements-trace.txt` is optional (image re-vectorization only).
- Python scripts run with `.venv/bin/python`; shell scripts use `PYTHON`, else `.venv/bin/python`, else `python3`.
- `fetch_resources.sh` fetches pinned inputs: Hack 3.003, FontPatcher 3.5.1, FontForge AppImage 20251009 and `glyphnames.json` 3.5.1.

## Script reference

| Script | Purpose and key options |
|---|---|
| `scripts/fetch_resources.sh` | Downloads and verifies pinned inputs into `tools/`, `refs/NerdFonts-glyphnames-3.5.1.json` and `LICENSES/icons/`. No arguments. |
| `scripts/build_fonts.sh [pattern]` | Builds the 12 TTFs (`--complete --custom`, rename, micro-x, watermark). Optional output-name substring; env `JOBS` (default 4), `PYTHON`, `FONTFORGE_APPIMAGE`. |
| `scripts/make_symbol_font.py` | Builds the symbols TTF from `src/symbols.json` (`--spec`) or one glyph via `--glyph-name`, `--codepoint`, `--path`, `--viewbox`, `--size`, `--advance`, `--upem`, `--family`, `--style`, `--copyright`. |
| `scripts/apply_micro_x.py` | Restores exact size and position of the 7 custom glyphs (5 micro-x + 2 brand) after patching. Takes TTF and `--spec src/symbols.json`; `--output` optional. |
| `scripts/watermark_x.py` | Applies the embedded x watermark using `src/watermark.json` and `src/symbols.json`; skips empty glyphs and micro-x. TTF only. |
| `scripts/rename_font.py` | Normalizes family/style/full/PostScript/typographic names. Options `--family`, `--style`, `--full-name`, `--ps-name`; blocks reserved names `Bitstream` and `Vera`. |
| `scripts/inspect_font.py` | Reports font inventory, metrics and codepoint coverage. Options `--json`, `--reference`, `--no-default-reference`. |
| `scripts/subset_font.py` | Creates WOFF2/WOFF/TTF subsets. Options `--only-unicodes`, `--add-unicodes`, `--full`, `--flavor`, `--layout-features`, `--no-drop-pfed`. |
| `scripts/verify_family.py` | Verifies names, licenses, Nerd Fonts/Hack coverage, micro-x, brand and watermark across the 12 TTFs. Options `--quiet`, `--write-manifest`, `--splited` (variant in `XFont-Splited/`); exits 1 on failure. |
| `scripts/web_subsets.sh` | Generates `web/*-base.woff2`, `web/*-icons.woff2` and `web/fonts.css`. Env `JOBS`, `PYTHON`. |
| `scripts/build_preview.py` | Generates `preview-glyphs.js` with the 12,420-glyph catalog for `preview.html`. No arguments. |
| `scripts/build_splited.sh [pattern]` | Builds the 12 TTF variant in `XFont-Splited/` (x watermark only on icon glyphs; families `* Splited`). Env `JOBS`, `PYTHON`, `FONTFORGE_APPIMAGE`. |
| `scripts/build_docs.py` | Generates bilingual glyph catalogs (`docs/en/`, `docs/es/`), data (`docs/glifos.csv`, `docs/glifos.json`) and outputs inventories (`docs/en/outputs.md`, `docs/es/salidas.md`). No arguments. |

## Full reproduction

```sh
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
scripts/fetch_resources.sh
JOBS=6 scripts/build_fonts.sh
.venv/bin/python scripts/verify_family.py --write-manifest
JOBS=6 scripts/web_subsets.sh
.venv/bin/python scripts/build_preview.py
.venv/bin/python scripts/build_docs.py
```

`build_fonts.sh` also calls `fetch_resources.sh` at the start. For the Splited variant run `JOBS=6 scripts/build_splited.sh` and `.venv/bin/python scripts/verify_family.py --splited --write-manifest`; see [../../XFont-Splited/README.md](../../XFont-Splited/README.md). To build a single variant, pass a pattern such as `JOBS=2 scripts/build_fonts.sh XFontMono-Bold`. The build runs in parallel with `JOBS` (about 3 min 38 s for all 12 with `JOBS=6` on 24 threads; web subsets about 54 s; verification about 10 s).

## Notes on key scripts

- `build_fonts.sh` per target: generate `src/xglyphs.ttf` from `src/symbols.json`; run `font-patcher --complete --custom` (`--mono` for XFont Mono, `--variable-width-glyphs` for XFont Propo); `rename_font.py`; `apply_micro_x.py`; `watermark_x.py` last.
- `verify_family.py` checks names, license records, 10,617/10,617 Nerd Fonts coverage plus the Hack base, exact micro-x bounds and advance, brand glyphs, and the last 8 points of every eligible glyph against the watermark. `--write-manifest` writes `XFont/manifest.json` and `XFont/MANIFEST.md`.
- `src/watermark.json` sets `size` 256, `stroke` 12, `right_margin` 8, `bottom_margin` 12, `default_advance` 1233, `skip_empty`, `skip_micro`; watermark bbox is `[969, -471, 1225, -215]` on 2048 UPM. `src/symbols.json` carries `kind` (`micro`/`brand`) and `skip_watermark`, read by `watermark_x.py`, `verify_family.py`, `build_preview.py` and `build_docs.py`.
- `web_subsets.sh` rewrites `web/fonts.css` (24 faces) each run, splitting base (non-PUA) and icon (PUA) subsets.
- `build_preview.py` reads `XFont-Regular.ttf`, Nerd Fonts glyph names and `src/symbols.json`; writes `preview-glyphs.js`.
- `build_docs.py` writes `docs/en/glyphs.md`, `docs/en/glyphs-summary.md`, `docs/en/outputs.md`, `docs/es/glifos.md`, `docs/es/glifos-resumen.md`, `docs/es/salidas.md`, `docs/glifos.csv` and `docs/glifos.json`; it fails if `XFont-Regular.ttf` or a custom glyph is missing.
- `subset_font.py` defaults to non-PUA codepoints; use `--full`, `--only-unicodes` or `--add-unicodes` for other subsets. Output flavor follows the extension (WOFF2 needs `brotli`).

## Logs and outputs

- `build/logs/fetch_resources.log`: resource fetch and checksum checks.
- `build/logs/symbols.log`: symbol font generation.
- `build/logs/<target>.log`: full font-patcher, rename, micro-x and watermark steps.
- `build/logs/<target>-web.log`: subset generation per target.
- `build/logs/build_all_*.log`, `build/logs/web_all_*.log`: full-run summaries (latest run is current).
- `build/raw/<target>/`: intermediate patched TTFs.
- Repository root: 12 `XFont/XFont*.ttf`, `XFont/manifest.json`, `XFont/MANIFEST.md`, `preview-glyphs.js`; `web/`: 24 WOFF2 + `fonts.css`; `docs/`: bilingual docs, catalogs and outputs.

Real outputs, inventory and log excerpts are documented in [outputs.md](outputs.md).

## Cleanup and rebuild from scratch

```sh
rm -rf /tmp/xfont-kitty
```

To rebuild from scratch, remove `XFont/XFont*.ttf`, `src/xglyphs.ttf`, `web/*`, `preview-glyphs.js`, `XFont/manifest.json`, `XFont/MANIFEST.md`, `docs/glifos.csv`, `docs/glifos.json`, `docs/en/glyphs.md`, `docs/en/glyphs-summary.md`, `docs/en/outputs.md`, `docs/es/glifos.md`, `docs/es/glifos-resumen.md` and `docs/es/salidas.md`, then run the full reproduction flow again. See [usage.md](usage.md) for installation and kitty tests and [licensing.md](licensing.md) for license terms.
