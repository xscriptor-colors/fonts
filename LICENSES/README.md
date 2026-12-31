# Licencias de XFont — mapa de componentes

Copyright (c) 2026 X <x@xscriptor.com> (XFont / Xscriptor Authors).

XFont es un proyecto **multi-licencia por componente**. Este archivo explica qué licencia aplica a cada parte; los textos completos están en esta carpeta y en la raíz de `fonts/`.

| Componente / rutas | Licencia | Archivo de licencia |
|---|---|---|
| Fuentes compiladas: `XFont/XFont*.ttf`, `XFontMono*.ttf`, `XFontPropo*.ttf`, `web/*.woff2` | **SIL Open Font License 1.1** | `../OFL.txt` (copia en `../LICENSE`) |
| Código y documentación propia: `scripts/`, `docs/`, `README.md`, `CREDITS.md`, `preview.html`, `preview-glyphs.js`, `web/fonts.css` | **MIT** | `../LICENSE-MIT` |
| Diseños propios: x incrustada (watermark) y glifos extra micro-x (`src/symbols.json` U+F1B00–U+F1B04, `src/watermark.json`) | **MIT** (donde son separables del binario; el binario combinado se distribuye bajo OFL 1.1) | `../LICENSE-MIT` |
| Glifos de marca `xfont-xlinux` (U+F1B05) y `xfont-kavrion` (U+F1B06) y assets en `src/brand/` | Origen **GPL-3.0-or-later** (proyectos X Linux y Kavrion); incluidos en XFont bajo OFL 1.1 con autorización del propietario del copyright | `XLinux-Kavrion-GPL.md`, `GPL-3.0-or-later.txt` |
| Base Hack 3.003 | **MIT + Bitstream Vera License** (RFN "Bitstream" y "Vera") | `Hack-LICENSE.md` |
| Scripts Nerd Fonts (`font-patcher`, etc.) | **MIT** | `NerdFonts-LICENSE.txt` |
| Glifos de sets Nerd Fonts | Licencias por set: CC BY 4.0, Apache 2.0, OFL 1.1, MIT (Font Logos: "unlicensed") | `icons/README.md`, `icons/*`, `NerdFonts-license-audit.md` |

## Resumen práctico

- **¿Puedo usar XFont en mi web, terminal, proyecto o portfolio?** Sí, gratis, comercial o no, bajo OFL 1.1.
- **¿Puedo modificar la fuente y redistribuirla?** Sí, pero la versión modificada debe seguir bajo OFL 1.1, conservar los avisos de copyright/licencias y no usar nombres reservados ajenos ("Bitstream", "Vera", "Pomicons").
- **¿Puedo vender la fuente?** No por sí sola (OFL y Bitstream Vera lo impiden); sí como parte de un producto mayor.
- **¿Puedo reutilizar los scripts y docs?** Sí, bajo MIT, conservando el aviso de copyright de X.
- **¿Y los logos de X Linux y Kavrion?** Son de proyectos GPL-3.0-or-later de X; como propietario, X autorizó su inclusión como glifos dentro de XFont bajo OFL 1.1. Ver `XLinux-Kavrion-GPL.md`. Las marcas/logos siguen perteneciendo a sus proyectos.

## Aviso sobre Font Logos (`linux-*`)

El set Font Logos 1.3.0 figura como **unlicensed** en la auditoría de Nerd Fonts (no tiene una licencia explícita que autorice su redistribución). Se incluye porque `font-patcher --complete` lo añade, igual que hace Nerd Fonts. Para una release con licencia completamente limpia, reconstruir las fuentes sin `--fontlogos` (sets explícitos) o eliminar el set `linux-*` del paquete.

## Atribuciones obligatorias

- Hack 3.003 — Copyright (c) 2018 Source Foundry Authors (MIT); Bitstream Vera Sans Mono — Copyright (c) 2003 Bitstream, Inc. (Bitstream Vera License).
- Nerd Fonts 3.5.1 — scripts MIT (Copyright (c) 2014 Ryan L McIntyre); glifos de los sets listados en `icons/README.md`: Font Awesome y Codicons (CC BY 4.0), Material Design Icons (Apache 2.0), Pomicons y Weather Icons (OFL 1.1), Octicons, Devicons, Seti-UI, Powerline, Font Awesome Extension, IEC (MIT); Font Logos (unlicensed).
- X Linux y Kavrion — proyectos y logos de X <x@xscriptor.com>, GPL-3.0-or-later; glifos de marca en XFont con autorización del propietario.
- XFont — x incrustada, micro-x, scripts, documentación y preview: Copyright (c) 2026 X <x@xscriptor.com>, MIT; fuentes compiladas OFL 1.1.

Ver también `../CREDITS.md`, `../docs/es/licencias.md` y `../docs/en/licensing.md`. Este documento no es asesoría legal.
