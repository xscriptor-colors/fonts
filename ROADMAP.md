# ROADMAP — XFont completa (Hack Nerd Font + x incrustada + brand + micro-x)

Repositorio: `github.com/xscriptor-colors/fonts` (raíz: `fonts/`)
Salida, recursos y reproducción: `fonts/`
Estado: **COMPLETADO** (2026-12-31)

## Objetivo

Familia **XFont** completa y reproducible:

- Base **Hack 3.003** (Regular, Bold, Italic, Bold Italic).
- **Todos** los glifos de **Nerd Fonts 3.5.1** (10,617 codepoints únicos; 10,995 nombres) vía `font-patcher --complete`.
- **x incrustada en cada glifo con contorno** (marca de agua): x geométrica de **256 unidades** sobre UPM 2048 (12.5% del em, trazo 12%; cuádruple del tamaño inicial de 64 u), en la esquina inferior derecha de la celda (bbox `[969, -471, 1225, -215]`). Se omite en los 21 glifos vacíos y en los 5 micro-x; los 2 glifos de marca sí la llevan.
- **Glifos de marca** (independientes, PUA): `xfont-xlinux` U+F1B05 (X estilizada del icono oficial de X Linux) y `xfont-kavrion` U+F1B06 (logo de la organización Kavrion, avatar oficial vectorizado con potrace). 1100 unidades, centrados.
- **Glifos extra micro-x**: 5 glifos (`xfont-x-*`) en U+F1B00–U+F1B04, de 32 a 208 unidades (1.56%–10.16% del em), centrados en la celda.
- **3 anchos x 4 estilos = 12 TTF**, todos completos y discriminados por estilo:
  - `XFont-*` (estándar: iconos ~1.5 celdas, avance 1 celda).
  - `XFontMono-*` (`--mono`, iconos de 1 celda; monoespaciado forzado).
  - `XFontPropo-*` (`--variable-width-glyphs`, iconos proporcionales).
- Licencias, créditos, manifiesto, preview con galería completa (12,420 glifos), subsets web, scripts de build y verificación.

¿Se puede una "completa con todo"? Sí en glifos: cada TTF lleva el set completo de Nerd Fonts 3.5.1 + la base Hack de su estilo + 2 brand + 5 micro-x + la x incrustada en cada glifo con contorno. Los estilos no pueden ir en un único TTF estático: se entregan como familia de 12 archivos. Una variable font requeriría un DesignSpace propio (Hack 3.003 no provee variable upstream); fuera de alcance.

## Matriz de fuentes (todas verificadas OK)

| Archivo | Familia | Estilo | Variante | Bytes | Glifos | NF 3.5.1 | Brand | x en glifos |
|---|---|---|---|---:|---:|---:|---:|---:|
| `XFont-Regular.ttf` | XFont | Regular | estándar | 3,119,172 | 12,447 | 10,617/10,617 | 2/2 | 12,421/12,421 |
| `XFont-Bold.ttf` | XFont | Bold | estándar | 3,129,684 | 12,529 | 10,617/10,617 | 2/2 | 12,503/12,503 |
| `XFont-Italic.ttf` | XFont | Italic | estándar | 3,127,632 | 12,479 | 10,617/10,617 | 2/2 | 12,453/12,453 |
| `XFont-BoldItalic.ttf` | XFont | Bold Italic | estándar | 3,134,228 | 12,482 | 10,617/10,617 | 2/2 | 12,456/12,456 |
| `XFontMono-Regular.ttf` | XFont Mono | Regular | Mono | 3,124,064 | 12,447 | 10,617/10,617 | 2/2 | 12,421/12,421 |
| `XFontMono-Bold.ttf` | XFont Mono | Bold | Mono | 3,134,580 | 12,529 | 10,617/10,617 | 2/2 | 12,503/12,503 |
| `XFontMono-Italic.ttf` | XFont Mono | Italic | Mono | 3,132,528 | 12,479 | 10,617/10,617 | 2/2 | 12,453/12,453 |
| `XFontMono-BoldItalic.ttf` | XFont Mono | Bold Italic | Mono | 3,139,128 | 12,482 | 10,617/10,617 | 2/2 | 12,456/12,456 |
| `XFontPropo-Regular.ttf` | XFont Propo | Regular | Propo | 3,143,684 | 12,447 | 10,617/10,617 | 2/2 | 12,421/12,421 |
| `XFontPropo-Bold.ttf` | XFont Propo | Bold | Propo | 3,154,364 | 12,529 | 10,617/10,617 | 2/2 | 12,503/12,503 |
| `XFontPropo-Italic.ttf` | XFont Propo | Italic | Propo | 3,152,212 | 12,479 | 10,617/10,617 | 2/2 | 12,453/12,453 |
| `XFontPropo-BoldItalic.ttf` | XFont Propo | Bold Italic | Propo | 3,158,816 | 12,482 | 10,617/10,617 | 2/2 | 12,456/12,456 |

Total: 37,650,092 bytes. SHA-256 y detalle por fuente: `XFont/MANIFEST.md`, `XFont/manifest.json`.

## Glifos propios

### x incrustada en cada glifo (marca de agua)

- Config: `fonts/src/watermark.json` — `size: 256`, `stroke: 12`, `right_margin: 8`, `bottom_margin: 12`, `skip_empty: true`, `skip_micro: true`.
- Script: `fonts/scripts/watermark_x.py`; añade 2 contornos / 8 puntos al final de cada glifo simple (todos los glifos de la fuente son simples; sin composites). Omite los 5 micro-x vía `skip_watermark` en `src/symbols.json`; los glifos de marca se marcan con la x.
- Verificado glifo por glifo por `fonts/scripts/verify_family.py` (últimos 8 puntos == x esperada).
- Coste: TTF de ~3.12–3.16 MB; los subsets web se regeneraron con la x de 128 u.

### Glifos de marca

| Glifo | Codepoint | Origen | Bbox | Contornos |
|---|---|---|---|---:|
| `xfont-xlinux` | U+F1B05 | X estilizada del icono oficial de X Linux (`src/brand/xlinux-icon.svg`, 24 trazos -> polígonos) | 1093×1100 | 24 (+2 watermark) |
| `xfont-kavrion` | U+F1B06 | Logo de la org Kavrion (avatar oficial GitHub `kavrion`, idéntico a `src/brand/kavrion-logo.png`, potrace 55 curvas) | 1097×1098 | 55 (+2 watermark) |

Provenance en `src/brand/README.md`; paths en `src/symbols.json`.

### Micro-x extra

| Glifo | Codepoint | Tamaño (u) | % em | Bbox verificado |
|---|---|---:|---:|---|
| `xfont-x-nano` | U+F1B00 | 32 | 1.56% | 32x32 |
| `xfont-x-micro` | U+F1B01 | 52 | 2.54% | 52x52 |
| `xfont-x-tiny` | U+F1B02 | 84 | 4.10% | 84x84 |
| `xfont-x-small` | U+F1B03 | 128 | 6.25% | 128x128 |
| `xfont-x-medium` | U+F1B04 | 208 | 10.16% | 208x208 |

Diseño: x geométrica (dos trazos cruzados), centrada en la celda (avance 1233, UPM 2048). `font-patcher --custom` reescala los custom; `scripts/apply_micro_x.py` fija el tamaño exacto de los 7 glifos custom (5 micro-x + 2 brand).

## Checklist de creación

### Fase 0 — Investigación (local, no incluida en el repo público)
- [x] Cómo se crean Hack Nerd Font / font-patcher / sets de glifos.
- [x] Herramientas, licencias, distribución web, cheatsheet.
- [x] Viabilidad de crear una XFont bajo pedido.

### Fase 1 — Estructura y roadmap
- [x] Carpetas `fonts/{scripts,src,refs,tools,LICENSES,build,web}`.
- [x] Scripts base (`inspect_font.py`, `subset_font.py`, `rename_font.py`, `make_symbol_font.py`).
- [x] Referencias y licencias en `fonts/refs` y `fonts/LICENSES`.
- [x] `ROADMAP.md` en el workspace (`fonts/ROADMAP.md`).

### Fase 2 — Recursos (en `fonts/tools/`)
- [x] Hack 3.003 TTF, 4 estilos.
- [x] FontPatcher v3.5.1 (`font-patcher`, `glyphnames.json`, `src/glyphs`, helpers).
- [x] FontForge AppImage 20251009 Linux x86_64.
- [x] `scripts/fetch_resources.sh` con URLs y SHA-256 pineados.
- [x] Venv local `.venv` con fontTools 4.69.1 + brotli (+ potrace/potracer/pillow/numpy para vectorizar logos).

### Fase 3 — Glifos propios
- [x] `make_symbol_font.py` con `--size` exacto y `Cu2QuPen` para curvas (logos).
- [x] `src/symbols.json` con los 5 micro-x (`kind: micro`, `skip_watermark: true`).
- [x] `src/xglyphs.ttf` generado (8 glifos incl. .notdef).
- [x] `scripts/apply_micro_x.py` para fijar tamaño/posición exactos de los 7 glifos custom.
- [x] `src/watermark.json` y `scripts/watermark_x.py`: x de 128 u incrustada en cada glifo con contorno (salvo micro-x).
- [x] Logo de Kavrion localizado (org GitHub `kavrion`, avatar idéntico a `kavrion-logo.png`), vectorizado con potrace/potracer y convertido a path; assets en `src/brand/`.
- [x] X estilizada de X Linux generada desde `xlinux-icon.svg` (24 trazos -> polígonos); assets en `src/brand/`.
- [x] `xfont-xlinux` U+F1B05 y `xfont-kavrion` U+F1B06 añadidos a `src/symbols.json`.
- [x] Verificación de micro-x, brand y x incrustada en los 12 TTF.

### Fase 4 — Pipeline reproducible
- [x] `scripts/fetch_resources.sh`.
- [x] `scripts/build_fonts.sh` (12 variantes, `--complete`, `--custom`, `--mono`/`--variable-width-glyphs`, renombrado, apply_micro_x, watermark x, paralelo con `JOBS`).
- [x] `scripts/verify_family.py` (cobertura, nombres, licencias, micro-x, brand, x incrustada, checksums, manifiesto).
- [x] `scripts/web_subsets.sh` (WOFF2 base + iconos y `web/fonts.css`).
- [x] `scripts/build_preview.py` (datos de la galería completa de glifos; 12,420 en 19 grupos).
- [x] `scripts/build_docs.py` (catálogos bilingües en `docs/es/` y `docs/en/`, datos en `docs/glifos.csv` y `docs/glifos.json`, salidas en `docs/es/salidas.md` y `docs/en/outputs.md`).
- [x] `scripts/requirements.txt` y README de reproducción.

### Fase 5 — Compilación de las 12 fuentes
- [x] XFont × {Regular, Bold, Italic, BoldItalic}
- [x] XFont Mono × {Regular, Bold, Italic, BoldItalic}
- [x] XFont Propo × {Regular, Bold, Italic, BoldItalic}
- [x] Nombres normalizados (familia, estilo, full name, PostScript, typographic).
- [x] 5 micro-x + 2 brand aplicados con tamaño exacto.
- [x] x incrustada (128 u) aplicada a todos los glifos con contorno salvo los 5 micro-x.
- [x] Tiempo: ~3 min 38 s con `JOBS=6` (~66 s por fuente).

### Fase 6 — Verificación
- [x] 12/12 fuentes con cobertura 10,617/10,617 codepoints de Nerd Fonts 3.5.1.
- [x] Base Hack 3.003 completa por estilo (1,548 Regular; 1,624 Bold; 1,568 Italic; 1,570 Bold Italic).
- [x] 5/5 micro-x con bbox esperado y centrado; 2/2 glifos de marca presentes.
- [x] x incrustada verificada en todos los glifos con contorno (12,421–12,503 por estilo/variante; omitidos 21 vacíos + 5 micro-x).
- [x] Nombres correctos (sin "Bitstream"/"Vera"; estilos RIBBI; PS names XFont-Regular, XFontMono-BoldItalic, XFontPropo-Italic, etc.).
- [x] Licencias conservadas (nameID 0/13/14) + `LICENSES/` + `CREDITS.md`.
- [x] `XFont/MANIFEST.md` / `XFont/manifest.json` generados (37,650,092 bytes totales).

### Fase 7 — Empaquetado y extras
- [x] `fonts/README.md` con uso, instalación, estructura y reproducción.
- [x] `fonts/preview.html` con estilos, muestra de la x incrustada (glifos a 220 px), glifos de marca, micro-x, y galería completa de 12,420 glifos (búsqueda, filtro por set, tamaño ajustable, copia al clic) + `preview-glyphs.js`.
- [x] Subsets WOFF2 base/iconos para las 12 variantes en `fonts/web/` (base 1,327,952 bytes; iconos 12,568,156 bytes; total 13,896,108 bytes) + `web/fonts.css`, regenerados con brand y x de 128 u.
- [x] `CREDITS.md`, `LICENSES/icons/README.md`, `refs/`, `src/brand/README.md`.
- [x] Carpeta `fonts/docs/`: hub `README.md`, docs separados por idioma en `docs/es/` (`README.md`, `fuentes.md`, `uso.md`, `scripts.md`, `licencias.md`, `glifos.md`, `glifos-resumen.md`, `salidas.md`) y `docs/en/` (`README.md`, `fonts.md`, `usage.md`, `scripts.md`, `licensing.md`, `glyphs.md`, `glyphs-summary.md`, `outputs.md`), más datos en `docs/glifos.csv` y `docs/glifos.json` (12,420 códigos).
- [x] Licencias aplicadas: `LICENSE`/`OFL.txt` (SIL OFL 1.1 para fuentes), `LICENSE-MIT` (MIT para scripts/docs/diseños propios), `LICENSES/README.md` (mapa), `LICENSES/XLinux-Kavrion-GPL.md` + `LICENSES/GPL-3.0-or-later.txt` (origen GPL y autorización del dueño para los glifos de marca), copyright X <x@xscriptor.com>.
- [x] `.gitignore` en `fonts/` (excluye `.venv/`, `tools/`, `build/`, `src/xglyphs.ttf`, caches y temporales).
- [x] Roadmap actualizado.

## Notas de licencias

- Hack: MIT + Bitstream Vera (RFN "Bitstream" y "Vera"); renombrada a XFont y conservando avisos.
- Nerd Fonts scripts: MIT; sets: Font Awesome/Codicons CC BY 4.0, Material Design Apache 2.0, Pomicons/Weather OFL 1.1, Octicons/Devicons/Seti-UI/Powerline/Font Awesome Extension/IEC MIT; Font Logos "unlicensed" (incluido por `--complete`; ver `fonts/LICENSES/icons/README.md` para una variante sin ese set).
- X incrustada, micro-x y glifos de marca: propios de Xscriptor; logos/marcas de X Linux y Kavrion pertenecen a sus proyectos.

## Reproducción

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

Todo el detalle de comandos y estructura está en `fonts/docs/` (`docs/README.md`, `docs/en/`, `docs/es/`) y `fonts/README.md`.

## Futuro / fuera de alcance

- Variable font real (requiere DesignSpace; Hack upstream no lo provee).
- Símbolos de marca adicionales.
- Ajustar tamaño/posición de la x incrustada: editar `fonts/src/watermark.json` y reconstruir (`size`, `stroke`, márgenes). Actualmente 256 u (12.5% del em).
- CI de build reproducible + publicación de paquetes.
