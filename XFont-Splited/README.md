# XFont Splited

Variante de **XFont** en la que la x incrustada (marca de agua) aparece **solo en los glifos de icono**, no en el texto base de Hack (letras, números, puntuación, símbolos base).

## Qué cambia

- **x incrustada solo en iconos**: se aplica a los codepoints de iconos de Nerd Fonts 3.5.1 más los 2 glifos de marca (`xfont-xlinux` U+F1B05, `xfont-kavrion` U+F1B06). En `XFontSplited-Regular.ttf`: **10,618/10,618** glifos de icono con x; **1,803** glifos de texto/base Hack sin x (el icono vacío `cod-blank` U+EC03 no tiene contorno y no se marca).
- **Texto sin x**: las letras y símbolos base de Hack quedan limpios, sin la marca de agua.
- **Micro-x extra**: se mantienen los 5 glifos `xfont-x-*` (U+F1B00–U+F1B04), que ya son x por sí mismos y no reciben watermark.
- Sin cambios en la cobertura: 10,617/10,617 codepoints de Nerd Fonts 3.5.1, base Hack 3.003 completa, 2 brand, 5 micro-x; 12,447–12,529 glifos por fuente.
- x incrustada de **256 unidades** (12.5% del em, trazo 12%), bbox `[969, -471, 1225, -215]`, igual que en XFont.

La configuración está en `../src/watermark-splited.json` (`"scope": "icons"`).

## Familias y archivos

| Familia | Archivos | Iconos |
|---|---|---|
| `XFont Splited` | `XFontSplited-{Regular,Bold,Italic,BoldItalic}.ttf` | ~1.5 celdas, avance de 1 celda |
| `XFont Mono Splited` | `XFontMonoSplited-{Regular,Bold,Italic,BoldItalic}.ttf` | 1 celda, monoespaciado forzado |
| `XFont Propo Splited` | `XFontPropoSplited-{Regular,Bold,Italic,BoldItalic}.ttf` | proporcionales |

Son 12 TTF, 37,001,428 bytes en total. Las familias llevan el sufijo `Splited` para poder instalarse junto a XFont sin conflicto de nombres.

## Instalar y usar

Desde la raíz del repo (`fonts/`):

```sh
cp XFont-Splited/XFont*Splited-*.ttf ~/.local/share/fonts/
fc-cache -f
fc-list | grep -i "XFont.*Splited"
```

Nombres para llamarla desde apps y terminal:

- `XFont Splited`
- `XFont Mono Splited` (recomendada para kitty/terminal)
- `XFont Propo Splited`

En kitty: `font_family XFont Mono Splited` o `kitty -o font_family="XFont Mono Splited" -o font_size=14`. Tabla completa por interfaz: [docs/es/nombres.md](../docs/es/nombres.md) · [docs/en/names.md](../docs/en/names.md).

## Reconstruir y verificar

```sh
JOBS=6 scripts/build_splited.sh
.venv/bin/python scripts/verify_family.py --splited --write-manifest
```

- Salida: los 12 TTF en `XFont-Splited/`, `XFont-Splited/MANIFEST.md`, `XFont-Splited/manifest.json` y logs `build/logs/splited-*.log`.
- Verificación: 12/12 fuentes OK; iconos con x y texto sin x comprobados glifo por glifo.

## Licencias

Las fuentes compiladas de esta carpeta se distribuyen bajo **SIL OFL 1.1** (`../LICENSE`, `../OFL.txt`); scripts, docs y diseños propios bajo **MIT** (`../LICENSE-MIT`); glifos de marca X Linux/Kavrion con autorización del dueño (`../LICENSES/XLinux-Kavrion-GPL.md`). Copyright (c) 2026 X <x@xscriptor.com>. Ver `../LICENSES/README.md`.
