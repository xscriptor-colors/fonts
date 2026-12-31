# Licencias de los sets de iconos

Archivos de licencia copiados desde `tools/FontPatcher-v3.5.1/src/glyphs/` (Nerd Fonts v3.5.1). La referencia autoritativa es `refs/NerdFonts-license-audit.md` y `refs/NerdFonts-src-glyphs-README.md`.

| Set | Licencia | Archivo local |
|---|---|---|
| Codicons | CC BY 4.0 | `codicons-LICENSE.txt` |
| Devicons | MIT | `devicons-LICENSE` |
| Font Awesome | CC BY 4.0 (iconos usados por Nerd Fonts) | `font-awesome-LICENSE.txt` |
| Font Awesome Extension | MIT | sin archivo separado en FontPatcher; ver auditoría upstream |
| Font Logos | unlicensed | sin archivo; ver auditoría upstream |
| Material Design Icons | Apache 2.0 | `materialdesign-LICENSE` |
| Octicons | MIT | `octicons-LICENSE` |
| Seti-UI + original | MIT | `seti-ui-LICENSE.md` |
| Pomicons | SIL OFL 1.1 RFN | `pomicons-LICENSE` |
| Powerline Extra | MIT | `powerline-extra-LICENSE` |
| Powerline Symbols | MIT | `powerline-symbols-LICENSE.txt` |
| Power Symbols IEC | MIT | sin archivo separado en FontPatcher; ver auditoría upstream |
| Weather Icons | SIL OFL 1.1 | `weather-icons-OFL.txt`, `weather-icons-OFL-FAQ.txt` |
| Hack (base y extraglyphs) | MIT + Bitstream Vera | `../Hack-LICENSE.md` |
| Nerd Fonts (scripts/documentación) | MIT + OFL 1.1 | `../NerdFonts-LICENSE.txt` |

Notas:

- **Font Awesome**: la auditoría de Nerd Fonts indica CC BY 4.0 para los iconos usados; se incluye también el archivo de licencia que trae FontPatcher.
- **Pomicons** y **Weather Icons** usan OFL 1.1; se incluye el texto OFL. Pomicons declara Reserved Font Name ("Pomicons" no se usa como nombre de esta fuente).
- **Font Logos** aparece como "unlicensed" en la auditoría de Nerd Fonts; se incluye porque `--complete` lo añade. Para una variante sin ese set, construir con sets explícitos (`--fontawesome`, `--codicons`, `--material`, `--weather`, `--powerline`, `--powerlineextra`, `--pomicons`, `--octicons`, `--powersymbols`) sin `--complete` y sin `--fontlogos`.
- **Material Design Icons**: Apache 2.0; conservar la licencia y el aviso de cambios.
- Los textos completos de Hack y Nerd Fonts están en `LICENSES/` (un nivel arriba).
