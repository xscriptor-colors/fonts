# XFont

Fuentes **XFont** normales (12 TTF): la familia estándar derivada de Hack 3.003 con Nerd Fonts 3.5.1, glifos de marca (X Linux y Kavrion), 5 micro-x extra y la x incrustada de 256 unidades en cada glifo con contorno (salvo los 5 micro-x).

## Familias y archivos

| Familia | Archivos | Iconos |
|---|---|---|
| `XFont` | `XFont-{Regular,Bold,Italic,BoldItalic}.ttf` | ~1.5 celdas, avance de 1 celda |
| `XFont Mono` | `XFontMono-{Regular,Bold,Italic,BoldItalic}.ttf` | 1 celda, monoespaciado forzado |
| `XFont Propo` | `XFontPropo-{Regular,Bold,Italic,BoldItalic}.ttf` | proporcionales |

Son 12 TTF, 37,650,092 bytes. Cada uno tiene 12,447–12,529 glifos y cobertura 10,617/10,617 de Nerd Fonts 3.5.1. La x incrustada está en 12,421/12,421 glifos con contorno en `XFont-Regular` (se omiten los 21 vacíos y los 5 micro-x; 12,503 en Bold).

La variante con x solo en iconos está en [`../XFont-Splited/`](../XFont-Splited/README.md).

## Instalar y usar

Desde la raíz del repo (`fonts/`):

```sh
cp XFont/XFont*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i "XFont"
```

Nombres para llamarla: `XFont`, `XFont Mono` (recomendada para terminal) y `XFont Propo`. Tabla completa por interfaz (kitty, CSS, apps, fontconfig, LaTeX) en [`../docs/es/nombres.md`](../docs/es/nombres.md) y [`../docs/en/names.md`](../docs/en/names.md).

En kitty: `font_family XFont Mono` o `kitty -o font_family="XFont Mono" -o font_size=14`.

## Reconstruir y verificar

```sh
JOBS=6 scripts/build_fonts.sh
.venv/bin/python scripts/verify_family.py --write-manifest
```

- Salida: los 12 TTF en `XFont/`, `XFont/MANIFEST.md`, `XFont/manifest.json` y logs `build/logs/<target>.log`.
- Verificación: 12/12 fuentes OK.

## Licencias

Fuentes compiladas: **SIL OFL 1.1** (`../LICENSE`, `../OFL.txt`); scripts, docs y diseños propios bajo **MIT** (`../LICENSE-MIT`); glifos de marca X Linux/Kavrion con autorización del dueño (`../LICENSES/XLinux-Kavrion-GPL.md`). Copyright (c) 2026 X <x@xscriptor.com>. Ver `../LICENSES/README.md`.
