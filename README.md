# XFont

Familia tipográfica derivada de **Hack 3.003** con todos los glifos de **Nerd Fonts 3.5.1**, glifos de marca (X Linux y Kavrion), una **x incrustada en cada glifo con contorno** (marca de agua de 256 unidades) y 5 micro-x extra. Generada y verificada el 2026-12-31. Roadmap: `ROADMAP.md`.

- 12 fuentes TTF: 3 variantes de ancho × 4 estilos (Regular, Bold, Italic, Bold Italic).
- Cada TTF es **completa**: 10,617/10,617 codepoints únicos de Nerd Fonts 3.5.1 (10,995 nombres) + todos los codepoints de Hack 3.003 de su estilo + 2 glifos de marca (`xfont-xlinux` U+F1B05, `xfont-kavrion` U+F1B06) + 5 micro-x extra (U+F1B00–U+F1B04).
- **x incrustada**: cada glifo con contorno (12,421 en XFont-Regular; todos menos los 21 vacíos y los 5 micro-x) lleva una x de **256 unidades** (12.5% del em, trazo 12%) en la esquina inferior derecha de la celda. A tamaño normal es sutil.
- `XFont` = estándar (iconos ~1.5 celdas, avance de 1 celda), `XFont Mono` = iconos de 1 celda (monoespaciado forzado), `XFont Propo` = iconos proporcionales.
- No es una variable font: los estilos van discriminados en archivos separados (12 TTF).
- **Documentación operativa**: `docs/README.md` (índice), `docs/scripts.md` (uso de scripts y salidas), `docs/salidas.md` (salidas reales), `docs/glifos.md` / `.csv` / `.json` (los 12,420 códigos de glifos) y `docs/licencias.md` (situación y recomendación de licencia).

## Fuentes

| Archivo | Familia | Estilo | Variante | Bytes | Glifos | Cobertura NF 3.5.1 | x incrustada |
|---|---|---|---|---:|---:|---:|---:|
| `XFont-Regular.ttf` | XFont | Regular | estándar | 3,119,172 | 12,447 | 10,617/10,617 | 12,421/12,421 |
| `XFont-Bold.ttf` | XFont | Bold | estándar | 3,129,684 | 12,529 | 10,617/10,617 | 12,503/12,503 |
| `XFont-Italic.ttf` | XFont | Italic | estándar | 3,127,632 | 12,479 | 10,617/10,617 | 12,453/12,453 |
| `XFont-BoldItalic.ttf` | XFont | Bold Italic | estándar | 3,134,228 | 12,482 | 10,617/10,617 | 12,456/12,456 |
| `XFontMono-Regular.ttf` | XFont Mono | Regular | Mono | 3,124,064 | 12,447 | 10,617/10,617 | 12,421/12,421 |
| `XFontMono-Bold.ttf` | XFont Mono | Bold | Mono | 3,134,580 | 12,529 | 10,617/10,617 | 12,503/12,503 |
| `XFontMono-Italic.ttf` | XFont Mono | Italic | Mono | 3,132,528 | 12,479 | 10,617/10,617 | 12,453/12,453 |
| `XFontMono-BoldItalic.ttf` | XFont Mono | Bold Italic | Mono | 3,139,128 | 12,482 | 10,617/10,617 | 12,456/12,456 |
| `XFontPropo-Regular.ttf` | XFont Propo | Regular | Propo | 3,143,684 | 12,447 | 10,617/10,617 | 12,421/12,421 |
| `XFontPropo-Bold.ttf` | XFont Propo | Bold | Propo | 3,154,364 | 12,529 | 10,617/10,617 | 12,503/12,503 |
| `XFontPropo-Italic.ttf` | XFont Propo | Italic | Propo | 3,152,212 | 12,479 | 10,617/10,617 | 12,453/12,453 |
| `XFontPropo-BoldItalic.ttf` | XFont Propo | Bold Italic | Propo | 3,158,816 | 12,482 | 10,617/10,617 | 12,456/12,456 |

Detalle completo con SHA-256 y columna Brand: `MANIFEST.md` y `manifest.json`. Total: 12 fuentes, 37,650,092 bytes.

## x incrustada en cada glifo (marca de agua)

- Cada glifo con contorno recibe dos contornos extra que forman una **x geométrica de 256 unidades** (12.5% del em sobre UPM 2048, trazo 12%) en la esquina inferior derecha de la celda: bbox `[969, -471, 1225, -215]` para el avance 1233. Es el doble del tamaño anterior (128 u) y el cuádruple del inicial (64 u).
- Se omite en los 21 glifos vacíos (espacios/controles sin contorno) y en los 5 micro-x (que ya son x). Los 2 glifos de marca sí llevan la x incrustada. Verificado glifo por glifo por `scripts/verify_family.py` (12,421/12,421 en XFont-Regular; 12,503/12,503 en Bold; etc.).
- Configurable en `src/watermark.json` (`size`, `stroke`, `right_margin`, `bottom_margin`; `skip_empty`, `skip_micro`); se aplica con `scripts/watermark_x.py` al final del build.
- Coste: +8 puntos y +2 contornos por glifo; los TTF pasan de ~2.75 MB a ~3.12–3.16 MB.

## Glifos de marca: X Linux y Kavrion

Dos glifos independientes añadidos en las 12 fuentes (PUA libre tras los micro-x); ambos de 1100 unidades, centrados en la celda y con la x incrustada:

| Glifo | Codepoint | Origen | Bbox | Contornos |
|---|---|---|---|---:|
| `xfont-xlinux` | U+F1B05 | X estilizada del icono oficial de X Linux (`src/brand/xlinux-icon.svg`, trazos expandidos a polígonos) | 1093×1100 | 24 (+2 de watermark) |
| `xfont-kavrion` | U+F1B06 | Logo de la org Kavrion (avatar oficial GitHub `kavrion`, idéntico a `src/brand/kavrion-logo.png`, vectorizado con potrace: 55 curvas) | 1097×1098 | 55 (+2 de watermark) |

Detalle de provenance en `src/brand/README.md`. Los paths finales están en `src/symbols.json`.

## Micro-x extra: 5 glifos propios

Además de la x incrustada en cada glifo y los 2 glifos de marca, se añadieron 5 glifos extra de micro-x (x geométricas centradas en la celda, UPM 2048, avance 1233), escribibles por su codepoint:

| Glifo | Codepoint | Tamaño | % del em | Aprox. a 16 px |
|---|---|---:|---:|---:|
| `xfont-x-nano` | U+F1B00 | 32 u | 1.56% | 0.25 px |
| `xfont-x-micro` | U+F1B01 | 52 u | 2.54% | 0.41 px |
| `xfont-x-tiny` | U+F1B02 | 84 u | 4.10% | 0.66 px |
| `xfont-x-small` | U+F1B03 | 128 u | 6.25% | 1.00 px |
| `xfont-x-medium` | U+F1B04 | 208 u | 10.16% | 1.63 px |

`font-patcher --custom` reescala los glifos custom al tamaño de icono; por eso `scripts/apply_micro_x.py` restaura el tamaño exacto tras el parcheo (verificado: bbox 32, 52, 84, 128, 208 unidades).

## Uso web

- `web/fonts.css` contiene las 24 caras `@font-face` (base no-PUA + iconos PUA con `unicode-range`) para las 12 variantes.
- `web/<archivo>-base.woff2`: subset no-PUA (~107–115 KB; 1,327,952 bytes los 12).
- `web/<archivo>-icons.woff2`: subset PUA completo, incluidos brand y micro-x (~1.01–1.12 MB; 12,568,156 bytes los 12).
- `preview.html` muestra las 12 variantes, iconos, x incrustada, glifos de marca y micro-x, e incluye una **galería completa de 12,420 glifos** (10,617 Nerd Fonts + 2 brand + 5 micro-x + 1,796 base no-PUA) con búsqueda por nombre/codepoint, filtro por set, deslizador de tamaño y copia al clic. Los datos de la galería están en `preview-glyphs.js` (generado por `scripts/build_preview.py`). Servir con `python3 -m http.server` desde esta carpeta para evitar restricciones de `file://`.

## Instalación local

```sh
cp XFont*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i XFont
```

En el sistema no se instalaron las fuentes; quedan en esta carpeta listas para copiar.

## Reproducción

Requisitos: Linux x86_64 (AppImage), `curl`, `unzip`, `python3` + venv. Los recursos ya están en `tools/` y `refs/`; si faltan, `fetch_resources.sh` los descarga con versiones y SHA-256 pineados. Los comandos asumen que partís del directorio padre del repo; si ya estás dentro de `fonts/`, omití el `cd fonts`.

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

Tiempos medidos en esta máquina (24 hilos): build de las 12 fuentes ~3 min 38 s con `JOBS=6` (~66 s por fuente); subsets web ~54 s.

### Scripts

| Script | Función |
|---|---|
| `scripts/fetch_resources.sh` | Descarga/verifica Hack 3.003, FontPatcher 3.5.1, FontForge AppImage 20251009 y `glyphnames.json`; extrae y copia licencias |
| `scripts/build_fonts.sh [patrón]` | Parchea (`--complete`, `--custom`, `--mono`/`--variable-width-glyphs`), renombra y aplica micro-x; acepta patrón y `JOBS` |
| `scripts/make_symbol_font.py` | Genera la fuente de símbolos TTF desde `src/symbols.json` (soporta `size` exacto) |
| `scripts/apply_micro_x.py` | Corrige tamaño/posición exactos de los 7 glifos custom (5 micro-x + 2 brand) en cada TTF parcheado |
| `scripts/watermark_x.py` | Incrusta la x de 128 u en cada glifo con contorno (config `src/watermark.json`; omite los micro-x) |
| `scripts/rename_font.py` | Normaliza familia, estilo, full name, PostScript y nombres tipográficos |
| `scripts/inspect_font.py` | Inventario y cobertura de codepoints |
| `scripts/subset_font.py` | Subsets WOFF2/WOFF/TTF |
| `scripts/verify_family.py` | Verifica las 12 fuentes (cobertura, nombres, licencias, micro-x) y escribe el manifiesto |
| `scripts/web_subsets.sh` | Genera `web/*.woff2` y `web/fonts.css` |
| `scripts/build_preview.py` | Genera `preview-glyphs.js` con los 12,420 glifos para la galería de `preview.html` |
| `scripts/build_docs.py` | Genera el catálogo completo de glifos en `docs/` (`glifos.md`, `.csv`, `.json`, resumen) y `docs/salidas.md` |

## Estructura

```
fonts/
├── XFont-*.ttf, XFontMono-*.ttf, XFontPropo-*.ttf   (12 fuentes finales)
├── README.md, CREDITS.md, MANIFEST.md, manifest.json
├── LICENSES/            (Hack, Nerd Fonts y licencias de sets en LICENSES/icons/)
├── refs/                (glyphnames 3.5.1, licencias, auditoría, tabla de sets)
├── src/                 (symbols.json, watermark.json, xglyphs.ttf, brand/)
├── scripts/             (build, verificación, subsets, utilidades)
├── tools/               (Hack 3.003, FontPatcher 3.5.1, FontForge AppImage)
├── web/                 (subsets WOFF2 + fonts.css)
├── build/logs/          (logs del build)
├── preview.html         (muestra + galería completa de glifos)
├── preview-glyphs.js    (datos de la galería: 12,420 glifos)
└── docs/                (README, scripts.md, salidas.md, glifos.*, licencias.md)
```

## Licencias

Titular de lo propio: X <x@xscriptor.com> (año 2026). Mapa completo en `LICENSES/README.md` y resumen en `docs/licencias.md`.

- **Fuentes compiladas** (`XFont*.ttf`, `web/*.woff2`): **SIL OFL 1.1** — `LICENSE` / `OFL.txt`. Incluye la base Hack (MIT + Bitstream Vera, RFN "Bitstream" y "Vera") y glifos Nerd Fonts (CC BY 4.0, Apache 2.0, OFL 1.1, MIT; ver `LICENSES/icons/` y `refs/`).
- **Scripts, docs, preview y diseños propios** (x incrustada, micro-x): **MIT** — `LICENSE-MIT`.
- **Glifos de marca X Linux / Kavrion**: los proyectos son GPL-3.0-or-later de X; como propietario, X autoriza su inclusión como glifos en XFont bajo OFL 1.1 — `LICENSES/XLinux-Kavrion-GPL.md` + `LICENSES/GPL-3.0-or-later.txt`.
- **Font Logos** (`linux-*`) figura como "unlicensed" en la auditoría upstream; se incluye por `--complete` (ver `LICENSES/icons/README.md` para una variante sin ese set).
- **.gitignore**: excluye `.venv/`, `tools/`, `build/`, `src/xglyphs.ttf` y temporales; las fuentes, web, docs y scripts quedan versionables.
