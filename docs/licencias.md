# Licencias de XFont — resumen simple

Titular de lo propio: **X <x@xscriptor.com>** (XFont / Xscriptor Authors), año 2026.

## Decisión tomada

| Qué | Licencia | Archivo |
|---|---|---|
| Las fuentes (`XFont*.ttf` y `web/*.woff2`) | **SIL OFL 1.1** (Open Font License) | `../LICENSE` y `../OFL.txt` |
| Los scripts, documentación, preview y diseños propios (x incrustada, micro-x) | **MIT** | `../LICENSE-MIT` |
| Glifos de marca X Linux / Kavrion | Proyectos **GPL-3.0-or-later** de X; glifos incluidos en XFont bajo OFL 1.1 con autorización del dueño | `../LICENSES/XLinux-Kavrion-GPL.md` y `../LICENSES/GPL-3.0-or-later.txt` |
| Hack 3.003 (base) | MIT + Bitstream Vera (RFN "Bitstream" y "Vera") | `../LICENSES/Hack-LICENSE.md` |
| Glifos de Nerd Fonts | Licencia de cada set (CC BY 4.0, Apache 2.0, OFL 1.1, MIT; Font Logos "unlicensed") | `../LICENSES/icons/` y `../refs/` |

El mapa completo está en `../LICENSES/README.md`. Los créditos, en `../CREDITS.md`.

## Por qué las fuentes van con OFL y no con MIT

- Algunos sets de iconos que ya vienen dentro de Nerd Fonts (Pomicons, Weather Icons) son **OFL 1.1**, y la OFL obliga a que la fuente derivada que los contiene siga siendo OFL.
- La OFL es la licencia estándar de fuentes: permite usar, copiar, modificar, embeber y redistribuir gratis (también comercialmente); no permite vender la fuente por sí sola; si se modifica y redistribuye, debe seguir bajo OFL y conservar los avisos.
- Todo lo que es nuestro y se puede separar de la fuente (scripts, docs, preview, diseño de la x y micro-x) queda en **MIT**, lo más permisivo posible, como pediste.
- Los logos de X Linux y Kavrion: los proyectos son GPL-3.0-or-later y vos sos el dueño; como propietario autorizaste que esos dos glifos derivados se incluyan en XFont bajo OFL 1.1. Los proyectos X Linux y Kavrion siguen en GPL; queda documentado en `../LICENSES/XLinux-Kavrion-GPL.md` y se incluye el texto GPL.

## Qué se puede hacer

- Usar XFont en terminal, web, portfolio, proyectos comerciales o no: sí, gratis.
- Modificar la fuente y compartirla: sí, bajo OFL 1.1, cambiando los nombres reservados ajenos si se usan ("Bitstream", "Vera", "Pomicons").
- Vender la fuente sola: no (OFL/Bitstream Vera).
- Reutilizar scripts y docs: sí, MIT, manteniendo el aviso de copyright de X.

## Pendiente / decisión opcional

- **Font Logos (`linux-*`)**: figura como "unlicensed" en la auditoría de Nerd Fonts. Se incluye porque `font-patcher --complete` lo añade, igual que en Nerd Fonts. Para una licencia 100 % limpia conviene generar una variante sin ese set (ver `../LICENSES/icons/README.md`).
- **Reserved Font Name "XFont"**: no se declaró; si querés impedir que versiones modificadas usen el nombre XFont, se puede agregar `with Reserved Font Name "XFont"` en el encabezado de `../OFL.txt` y `../LICENSE`.
- **Logo de Kavrion**: el avatar oficial se puede usar como marca; si querés registrar marca, es un trámite aparte.

No es asesoría legal; es la opción estándar y coherente con las licencias upstream.
