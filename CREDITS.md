# CREDITS — XFont

XFont es una derivada de **Hack 3.003** con los glifos de **Nerd Fonts 3.5.1** (vía `font-patcher --complete`), una **x incrustada en cada glifo con contorno**, dos glifos de marca (X Linux y Kavrion) y cinco glifos extra micro-x. Generada el 2026-12-31. Titular de lo propio: X <x@xscriptor.com> (XFont / Xscriptor Authors).

## Cambios respecto a Hack Nerd Font

- Base: Hack 3.003 (Regular, Bold, Italic, Bold Italic); contornos originales más la marca de agua.
- Añadidos todos los glifos de Nerd Fonts 3.5.1 con `font-patcher` v3.5.1 (`--complete`).
- Renombrado a la familia **XFont** / **XFont Mono** / **XFont Propo** (estilos Regular, Bold, Italic, Bold Italic).
- **x incrustada**: cada glifo con contorno (12,421–12,503 según estilo/variante; todos menos 21 glifos vacíos y los 5 micro-x) lleva una x geométrica de 256 unidades (12.5% del em, trazo 12%) en la esquina inferior derecha de la celda. Config: `src/watermark.json`; script: `scripts/watermark_x.py`. Es un añadido propio de X <x@xscriptor.com>.
- **Glifos de marca**: `xfont-xlinux` (U+F1B05, X estilizada del icono de X Linux) y `xfont-kavrion` (U+F1B06, logo de la organización Kavrion); ver `src/brand/README.md`.
- Añadidos 5 glifos extra micro-x en U+F1B00–U+F1B04 (`xfont-x-nano`, `xfont-x-micro`, `xfont-x-tiny`, `xfont-x-small`, `xfont-x-medium`), diseño original de X <x@xscriptor.com>.
- Se conservan copyright y licencia originales en la tabla `name` (nameID 0, 13, 14).

## Fuente base: Hack 3.003

- Proyecto: Hack — https://github.com/source-foundry/Hack
- Copyright 2018 Source Foundry Authors — licencia **MIT**.
- DejaVu: dominio público.
- Bitstream Vera Sans Mono: Copyright 2003 Bitstream Inc. — **Bitstream Vera License**, Reserved Font Names "Bitstream" y "Vera".
- Texto completo: `LICENSES/Hack-LICENSE.md` (también en `refs/Hack-LICENSE.md`).

## Glifos de iconos: Nerd Fonts 3.5.1

- Proyecto: Nerd Fonts — https://github.com/ryanoasis/nerd-fonts
- Scripts (font-patcher, etc.): Copyright 2014 Ryan L McIntyre — **MIT**.
- Fuentes/glifos: ver `LICENSES/NerdFonts-LICENSE.txt`, `refs/NerdFonts-license-audit.md` y `refs/NerdFonts-src-glyphs-README.md`.
- `glyphnames.json` de referencia: `refs/NerdFonts-glyphnames-3.5.1.json` (v3.5.1, 2026-08-21).

| Set | Upstream | Versión | Licencia | Crédito / archivo local |
|---|---|---|---|---|
| Codicons | microsoft/vscode-codicons | 0.0.45 | CC BY 4.0 | Microsoft; `LICENSES/icons/codicons-LICENSE.txt` |
| Devicons | devicons/devicon | 2.17.0 | MIT | konpa; `LICENSES/icons/devicons-LICENSE` |
| extraglyphs | source-foundry/Hack | - | MIT | Source Foundry Authors |
| Font Awesome | FortAwesome/Font-Awesome | 6.5.1 | CC BY 4.0 | Fonticons, Inc. — https://fontawesome.com; `LICENSES/icons/font-awesome-LICENSE.txt` |
| Font Awesome Extension | AndreLZGava/font-awesome-extension | 0.0.3 | MIT | AndreLZGava |
| Font Logos | lukas-w/font-logos | 1.3.0 | **unlicensed** | Lukas-W; sin licencia explícita en la auditoría upstream |
| Material Design Icons | Templarian/MaterialDesign-Font | 2022-10-06 | Apache 2.0 | Templarian; `LICENSES/icons/materialdesign-LICENSE` |
| Octicons | primer/octicons | 18.3.0 | MIT | GitHub; `LICENSES/icons/octicons-LICENSE` |
| Seti and original | jesseweed/seti-ui | 0.8.1 | MIT | Jesse Weed; `LICENSES/icons/seti-ui-LICENSE.md` |
| Pomicons | gabrielelana/pomicons | 1.001 | OFL 1.1 RFN | Gabriele Lana; `LICENSES/icons/pomicons-LICENSE` |
| Powerline Extra | ryanoasis/powerline-extra-symbols | 1.200 | MIT | Ryan L McIntyre; `LICENSES/icons/powerline-extra-LICENSE` |
| Powerline Symbols | powerline/powerline | 1.000 | MIT | Powerline; `LICENSES/icons/powerline-symbols-LICENSE.txt` |
| Power Symbols IEC | jloughry/Unicode | 2015-02 | MIT | jloughry |
| Weather Icons | erikflowers/weather-icons | 2.0.10 | OFL 1.1 | Erik Flowers; `LICENSES/icons/weather-icons-OFL.txt` |

Otros conjuntos automáticos: Braille (Unicode), Box Drawing, Heavy Angle Brackets, Progress Indicators.

## Glifos propios: x incrustada y micro-x

- **x incrustada (marca de agua)**: x geométrica de 256 unidades (12.5% del em, trazo 12%) en la esquina inferior derecha de la celda, añadida como dos contornos extra a cada glifo con contorno (excepto los 5 micro-x); Copyright 2026 X <x@xscriptor.com>. Config `src/watermark.json`; aplicación `scripts/watermark_x.py`.
- **Micro-x extra**: `xfont-x-nano` U+F1B00 (32 unidades), `xfont-x-micro` U+F1B01 (52), `xfont-x-tiny` U+F1B02 (84), `xfont-x-small` U+F1B03 (128), `xfont-x-medium` U+F1B04 (208) sobre UPM 2048.
- Diseño original geométrico (dos trazos diagonales cruzados), Copyright 2026 X <x@xscriptor.com>.
- Fuente de verdad: `src/symbols.json`; generados con `scripts/make_symbol_font.py` y fijados con `scripts/apply_micro_x.py`.

## Glifos de marca

- `xfont-xlinux` (U+F1B05): X estilizada derivada del icono oficial de X Linux (repo `equislinux`, `web/public/logos/xlinux-icon.svg`; copia en `src/brand/xlinux-icon.svg`); 24 trazos convertidos a polígonos monocromos.
- `xfont-kavrion` (U+F1B06): logo de la organización Kavrion, avatar oficial de GitHub (org `kavrion`, idéntico bit a bit a `src/brand/kavrion-logo.png` / `kavrion.xscriptor.io/public/kavrion-logo.png`), vectorizado con potrace/potracer (55 curvas) y centrado en la celda.
- Ambos de 1100 unidades, con la x incrustada; las marcas y logos pertenecen a sus proyectos (X Linux / Kavrion, X <x@xscriptor.com>). X Linux y Kavrion son proyectos GPL-3.0-or-later de X; como propietario, X autoriza la inclusión de estos dos glifos derivados en XFont bajo OFL 1.1 (ver `LICENSES/XLinux-Kavrion-GPL.md`; texto GPL en `LICENSES/GPL-3.0-or-later.txt`).

## Licencias de XFont

- **Fuentes compiladas** (`XFont/XFont*.ttf`, `web/*.woff2`): **SIL OFL 1.1** — `LICENSE` y `OFL.txt`; Copyright (c) 2026 X <x@xscriptor.com>, con avisos de Hack/Bitstream Vera y de los sets de Nerd Fonts en `LICENSES/`.
- **Scripts, docs, preview, x incrustada, micro-x** (lo propio separable): **MIT** — `LICENSE-MIT`.
- **Glifos de marca X Linux / Kavrion**: origen GPL-3.0-or-later (proyectos de X), incluidos en XFont bajo OFL 1.1 con autorización del propietario — `LICENSES/XLinux-Kavrion-GPL.md` y `LICENSES/GPL-3.0-or-later.txt`.
- **Terceros**: ver `LICENSES/README.md`, `LICENSES/icons/README.md` y `refs/`.

## Herramientas

- FontForge 20251009 AppImage (GPLv3; herramienta de build, no forma parte de la fuente).
- Nerd Fonts `font-patcher` v3.5.1 (MIT).
- fontTools 4.69.1 (MIT) y brotli para subsets WOFF2.

## Atribución sugerida para la web

> XFont es una derivada de Hack (© Source Foundry Authors, MIT/Bitstream Vera) con glifos de Nerd Fonts 3.5.1 (Font Awesome CC BY 4.0, Codicons CC BY 4.0, Material Design Icons Apache 2.0, Octicons/Devicons/Seti-UI MIT, Pomicons/Weather Icons OFL 1.1) y micro-x / x incrustada / glifos de marca (X Linux, Kavrion) propios de X <x@xscriptor.com>. Licencias completas en `LICENSES/`; fuentes bajo SIL OFL 1.1 (`LICENSE` / `OFL.txt`) y scripts/docs propios bajo MIT (`LICENSE-MIT`).
