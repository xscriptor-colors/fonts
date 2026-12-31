# X Linux y Kavrion — origen GPL y autorización para XFont

## Hecho

- **X Linux** (proyecto `equislinux`) y **Kavrion Kernel** (organización GitHub `kavrion`) son proyectos de **X <x@xscriptor.com>**, titulares del copyright, y se distribuyen bajo **GPL-3.0-or-later**.
- Los assets originales usados para los glifos de marca están en `../src/brand/`:
  - `xlinux-icon.svg`, icono de X Linux (copia de `equislinux/web/public/logos/xlinux-icon.svg`).
  - `kavrion-logo.png`, logo de Kavrion (avatar oficial de la org `kavrion`, idéntico a `kavrion-web/public/kavrion-logo.png`).
- Los glifos derivados son `xfont-xlinux` (U+F1B05) y `xfont-kavrion` (U+F1B06), vectorizados para XFont.

## Decisión (recomendada e implementada)

Como propietario del copyright de X Linux, Kavrion y de los logos, **X autoriza la inclusión de los dos glifos de marca derivados dentro de XFont bajo SIL Open Font License 1.1**, junto con el resto de la fuente, para que XFont se pueda distribuir de forma coherente y sin mezclar licencias incompatibles dentro del binario.

- Los proyectos upstream **X Linux** y **Kavrion Kernel**, su código fuente y sus assets originales **siguen siendo GPL-3.0-or-later**; esta autorización solo cubre los dos glifos derivados incorporados a XFont.
- El texto completo de GPL-3.0-or-later está en `GPL-3.0-or-later.txt`.
- Las marcas y logos pertenecen a sus proyectos (X / Xscriptor). Si alguien quiere reutilizar los assets `src/brand/` por separado, aplica la GPL-3.0-or-later de esos proyectos.
- Si en el futuro se prefiere una variante de XFont sin glifos de marca o con ellos bajo GPL aparte, alcanza con quitar las entradas `xfont-xlinux` y `xfont-kavrion` de `../src/symbols.json` y reconstruir (ver `../docs/es/scripts.md` o `../docs/en/scripts.md`).

## Por qué esta vía

- X es el dueño de los derechos: puede licenciar sus propios logos para este uso concreto (incluirlos en XFont bajo OFL 1.1) sin cambiar la licencia GPL de los proyectos X Linux/Kavrion.
- Mantener los glifos de marca bajo GPL dentro de una fuente OFL generaría dudas de compatibilidad para quien reciba el binario; la autorización del propietario deja la fuente completa bajo OFL 1.1 y documenta el origen GPL.

Nota: este texto documenta una decisión y autorización del propietario; no es asesoría legal.
