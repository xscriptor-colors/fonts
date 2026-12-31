# XFont — documentación del proyecto

Carpeta `fonts/docs/` con la documentación operativa de XFont: cómo usar y reproducir los scripts, qué salidas genera cada uno, el catálogo completo de glifos y el análisis de licencias.

## Estado actual (2026-12-31)

- **12 fuentes TTF** en `fonts/`: `XFont-*`, `XFontMono-*`, `XFontPropo-*` × Regular, Bold, Italic, Bold Italic.
- **12,447–12,529 glifos** por fuente; **10,617/10,617** codepoints únicos de Nerd Fonts 3.5.1 + base Hack 3.003 completa de cada estilo.
- **x incrustada (marca de agua)**: 256 unidades (12.5% del em, trazo 12%, bbox `[969, -471, 1225, -215]`) en cada glifo con contorno salvo los 5 micro-x; 12,421/12,421 en XFont-Regular; 12,503 en Bold; etc.
- **Glifos de marca**: `xfont-xlinux` U+F1B05 (X estilizada de X Linux) y `xfont-kavrion` U+F1B06 (logo de la organización Kavrion, vectorizado con potrace); 1100 u.
- **Micro-x extra**: `xfont-x-nano` U+F1B00 (32 u), `xfont-x-micro` U+F1B01 (52), `xfont-x-tiny` U+F1B02 (84), `xfont-x-small` U+F1B03 (128), `xfont-x-medium` U+F1B04 (208).
- **Catálogo completo**: 12,420 glifos catalogados (10,617 Nerd Fonts + 2 brand + 5 micro-x + 1,796 base no-PUA); se excluyen 2 controles (U+0000, U+000D).
- **Web**: 24 WOFF2 (`web/`) + `web/fonts.css`; total web 13,896,108 bytes.
- **Preview**: `preview.html` + `preview-glyphs.js` (galería de 12,420 glifos con búsqueda, filtro, tamaño y copia).
- **Total TTF**: 37,650,092 bytes. Verificación: `verify_family.py` 12/12 OK.

## Documentos

| Archivo | Contenido |
|---|---|
| `scripts.md` | Cómo usar cada script, parámetros, entradas, salidas, logs y flujos de reproducción |
| `salidas.md` | Salidas reales de los scripts (generado por `build_docs.py`): inventario de artefactos, verificación, subsets web, extractos de logs e inventario de logs |
| `glifos.md` | Catálogo completo de los 12,420 glifos agrupados por set, con código, carácter, nombres/alias, tipo y tamaño |
| `glifos-resumen.md` | Conteos y rangos por grupo; tablas de brand y micro-x; resumen de watermark |
| `glifos.csv` | Catálogo completo en CSV: `codepoint,hex,char,name,aliases,group,group_label,kind,size_units` |
| `glifos.json` | Catálogo completo en JSON (metadatos, grupos, watermark, lista de glifos) |
| `licencias.md` | Licencias aplicadas: OFL 1.1 fuentes, MIT scripts/docs, nota GPL de X Linux/Kavrion, Font Logos y archivos de licencia |

Otros documentos del proyecto fuera de esta carpeta:

- `../README.md`: descripción de XFont, tabla de fuentes, uso web, instalación y estructura.
- `../ROADMAP.md`: roadmap y checklist completado (en la raíz del repo).
- `../CREDITS.md`: créditos de Hack, Nerd Fonts, sets de iconos, brand y glifos propios.
- `../MANIFEST.md` / `../manifest.json`: manifiesto de las 12 fuentes con SHA-256 y métricas.
- `../LICENSES/` y `../refs/`: textos de licencias y referencias; `../src/brand/README.md`: provenance de logos.
- `../xfont/`: investigación base (cómo se crean las fuentes, herramientas, licencias, viabilidad).

## Uso rápido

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

Ver el detalle de cada script en `scripts.md` y las salidas reales en `salidas.md`. Los comandos asumen que partís del directorio padre del repo; si ya estás dentro de `fonts/`, omití el `cd fonts`.

## Ver el preview

```sh
cd fonts
python3 -m http.server 8000
```

Abrir `http://localhost:8000/preview.html`.

### Probar en kitty sin instalar (temporal)

```sh
mkdir -p /tmp/xfont-kitty/fonts /tmp/xfont-kitty/cache
ln -sf "$PWD"/XFont*.ttf /tmp/xfont-kitty/fonts/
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

Dentro de esa ventana: `python3 -c 'print(chr(0xF1B05), chr(0xF1B06), chr(0xF1B00), chr(0xF1B04), chr(0xF120))'`. Al cerrar, kitty normal no cambia; limpiar con `rm -rf /tmp/xfont-kitty`.

## Estructura de `fonts/`

```
fonts/
├── XFont-*.ttf, XFontMono-*.ttf, XFontPropo-*.ttf   (12 fuentes)
├── README.md, CREDITS.md, MANIFEST.md, manifest.json, LICENSE, OFL.txt, LICENSE-MIT, .gitignore
├── preview.html, preview-glyphs.js
├── docs/            (esta carpeta)
├── scripts/         (build, verificación, subsets, preview, docs, utilidades)
├── src/             (symbols.json, watermark.json, xglyphs.ttf, brand/)
├── web/             (24 WOFF2 + fonts.css)
├── refs/            (glyphnames 3.5.1, licencias, auditoría, README)
├── tools/           (Hack 3.003, FontPatcher 3.5.1, FontForge AppImage)
├── build/logs/      (logs de build, subsets, fetch, preview, docs)
├── build/raw/       (TTF intermedios de font-patcher)
└── LICENSES/        (mapa en LICENSES/README.md, Hack, Nerd Fonts, GPL X Linux/Kavrion, sets en LICENSES/icons/)
```
