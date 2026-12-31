#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

RIBBI = {"regular", "bold", "italic", "bold italic", "bolditalic"}


def get_name(font, name_id):
    for record in font["name"].names:
        if record.nameID == name_id and record.platformID == 3 and record.langID == 0x409:
            return record.toUnicode()
    for record in font["name"].names:
        if record.nameID == name_id:
            try:
                return record.toUnicode()
            except Exception:
                pass
    return ""


def sanitize_ps(value):
    value = re.sub(r"[^A-Za-z0-9]", "", value)
    return value or "Font"


def set_name(font, value, name_id, force=False):
    name_table = font["name"]
    updated = False
    for record in list(name_table.names):
        if record.nameID != name_id:
            continue
        try:
            name_table.setName(value, name_id, record.platformID, record.platEncID, record.langID)
            updated = True
        except UnicodeEncodeError:
            if record.platformID == 1:
                continue
    if not updated or force:
        name_table.setName(value, name_id, 3, 1, 0x409)
        updated = True
    return updated


def version_token(version):
    if not version:
        return "1.000"
    token = version.split(";", 1)[0].strip()
    token = re.sub(r"^Version\s+", "", token, flags=re.IGNORECASE).strip()
    return token or "1.000"


def main():
    parser = argparse.ArgumentParser(description="Renombra una fuente TTF (familia, estilo, full name y PostScript name)")
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("--family", required=True, help="Nueva familia, p. ej. 'XFont' o 'XScriptor Mono'")
    parser.add_argument("--style", help="Nuevo estilo (por defecto el estilo actual)")
    parser.add_argument("--full-name", help="Full name explícito")
    parser.add_argument("--ps-name", help="PostScript name explícito")
    args = parser.parse_args()

    family = args.family.strip()
    if not family:
        print("Error: --family no puede estar vacío", file=sys.stderr)
        return 1
    lowered = family.lower()
    if "bitstream" in lowered or "vera" in lowered:
        print("Error: el nombre no puede contener 'Bitstream' ni 'Vera' (Reserved Font Names de la licencia Bitstream Vera)", file=sys.stderr)
        return 1

    font = TTFont(args.input)
    if "CFF " in font:
        print("Error: esta herramienta solo maneja fuentes TTF (glyf); para OTF/CFF usa FontForge o font-patcher", file=sys.stderr)
        return 1

    current_style = args.style or get_name(font, 17) or get_name(font, 2) or "Regular"
    style = " ".join(current_style.split())
    istitle = style.title().replace("Bolditalic", "Bold Italic")
    style = istitle if style.lower() in RIBBI else style
    full_name = args.full_name or f"{family} {style}"
    ps_name = args.ps_name or f"{sanitize_ps(family)}-{sanitize_ps(style)}"

    is_ribbi = style.lower() in RIBBI
    if is_ribbi:
        legacy_family = family
        legacy_subfamily = style
    else:
        legacy_family = full_name
        legacy_subfamily = "Regular"

    version = version_token(get_name(font, 5))
    unique_id = f"{version};{ps_name}"

    values = {
        1: legacy_family,
        2: legacy_subfamily,
        3: unique_id,
        4: full_name,
        6: ps_name,
        16: family,
        17: style,
        18: full_name,
    }
    for name_id, value in values.items():
        force = name_id in (16, 17)
        set_name(font, value, name_id, force=force)

    font.save(args.output)
    font.close()

    check = TTFont(args.output, lazy=True)
    print(f"Salida: {args.output}")
    for name_id, label in ((1, "Familia"), (2, "Estilo"), (3, "UniqueID"), (4, "Full name"), (6, "PostScript"), (16, "Typo familia"), (17, "Typo estilo")):
        print(f"{label}: {get_name(check, name_id)}")
    check.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
