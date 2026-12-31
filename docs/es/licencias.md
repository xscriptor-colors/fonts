# Licencias — XFont

XFont se distribuye con una licencia por componente. Titular de lo propio: X <x@xscriptor.com> (XFont / Xscriptor Authors), 2026.

| Componente | Licencia | Archivo |
|---|---|---|
| Fuentes compiladas (`XFont/XFont*.ttf`, `XFontMono*.ttf`, `XFontPropo*.ttf`, `web/*.woff2`) | SIL OFL 1.1 | [../../LICENSE](../../LICENSE), [../../OFL.txt](../../OFL.txt) |
| Scripts, documentación, preview y diseños propios (x incrustada, micro-x) | MIT | [../../LICENSE-MIT](../../LICENSE-MIT) |
| Glifos de marca X Linux y Kavrion | Origen GPL-3.0-or-later (proyectos de X); incluidos en XFont bajo OFL 1.1 con autorización del dueño | [../../LICENSES/XLinux-Kavrion-GPL.md](../../LICENSES/XLinux-Kavrion-GPL.md), [../../LICENSES/GPL-3.0-or-later.txt](../../LICENSES/GPL-3.0-or-later.txt) |
| Base Hack 3.003 | MIT + Bitstream Vera (nombres reservados "Bitstream" y "Vera") | [../../LICENSES/Hack-LICENSE.md](../../LICENSES/Hack-LICENSE.md) |
| Glifos de Nerd Fonts | Licencia por set: CC BY 4.0, Apache 2.0, OFL 1.1, MIT; Font Logos "unlicensed" | [../../LICENSES/icons/README.md](../../LICENSES/icons/README.md) y `refs/` |

El mapa completo está en [../../LICENSES/README.md](../../LICENSES/README.md); los créditos, en [../../CREDITS.md](../../CREDITS.md).

## Por qué OFL en las fuentes

Algunos sets de Nerd Fonts (Pomicons, Weather Icons) son OFL 1.1, y la OFL exige que la fuente derivada que los contiene siga bajo OFL. La licencia permite usar, copiar, modificar, embeber y redistribuir gratis, también con fines comerciales; no permite vender la fuente por sí sola y obliga a conservar avisos y a mantener la OFL en versiones modificadas.

Todo lo propio que se puede separar del binario (scripts, docs, preview, diseño de la x incrustada y micro-x) queda bajo MIT. Los glifos de marca X Linux y Kavrion vienen de proyectos GPL-3.0-or-later de X; como propietario del copyright, X autorizó su inclusión derivada en XFont bajo OFL 1.1. Los proyectos y assets originales siguen en GPL-3.0-or-later.

## Qué se puede hacer

- Usar XFont en terminal, web o proyectos comerciales o no: sí, gratis bajo OFL 1.1.
- Modificar la fuente y compartirla: sí, bajo OFL 1.1, conservando los avisos y sin usar nombres reservados ajenos.
- Vender la fuente por sí sola: no.
- Reutilizar scripts, docs, preview y diseños propios: sí, bajo MIT, conservando el aviso de copyright de X.

## Font Logos (`linux-*`)

El set Font Logos figura como "unlicensed" en la auditoría de Nerd Fonts. Se incluye porque `font-patcher --complete` lo añade, igual que en Nerd Fonts. Para una variante sin ese set, ver [../../LICENSES/icons/README.md](../../LICENSES/icons/README.md).

Este resumen no es asesoría legal.
