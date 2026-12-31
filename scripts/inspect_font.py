#!/usr/bin/env python3
import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

from fontTools.ttLib import TTFont

PUA_RANGES = ((0xE000, 0xF8FF), (0xF0000, 0xFFFFD), (0x100000, 0x10FFFD))
DEFAULT_REFERENCE = Path(__file__).resolve().parent.parent / "refs" / "NerdFonts-glyphnames-3.5.1.json"


def is_pua(cp):
    return any(lo <= cp <= hi for lo, hi in PUA_RANGES)


def name_value(font, name_id):
    if "name" not in font:
        return ""
    for platform, lang in ((3, 0x409), (0, None)):
        for record in font["name"].names:
            if record.nameID != name_id:
                continue
            if record.platformID == platform and (lang is None or record.langID == lang):
                try:
                    return record.toUnicode()
                except Exception:
                    pass
    return ""


def feature_tags(font, table):
    if table not in font:
        return []
    try:
        t = font[table].table
        if not t.FeatureList:
            return []
        return sorted({record.FeatureTag for record in t.FeatureList.FeatureRecord})
    except Exception:
        return []


def load_reference(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    metadata = data.pop("METADATA", {})
    entries = {}
    for glyph_name, value in data.items():
        if "code" in value:
            entries[glyph_name] = int(value["code"], 16)
    return metadata, entries


def analyze(path, reference_path=None):
    font = TTFont(path, lazy=True)
    cmap = font.getBestCmap() or {}
    codes = sorted(cmap)
    pua = [cp for cp in codes if is_pua(cp)]
    metrics = font["hmtx"].metrics if "hmtx" in font else {}
    widths = Counter(width for width, _ in metrics.values())
    info = {
        "file": os.path.abspath(path),
        "bytes": os.path.getsize(path),
        "flavor": font.flavor,
        "tables": sorted(tag for tag in font.reader.keys() if tag != "GlyphOrder"),
        "names": {
            "family": name_value(font, 1),
            "subfamily": name_value(font, 2),
            "fullname": name_value(font, 4),
            "postscript": name_value(font, 6),
            "version": name_value(font, 5),
            "copyright": name_value(font, 0),
            "license": name_value(font, 13),
            "license_url": name_value(font, 14),
            "typographic_family": name_value(font, 16),
            "typographic_subfamily": name_value(font, 17),
        },
        "head": {
            "unitsPerEm": font["head"].unitsPerEm if "head" in font else None,
            "fontRevision": getattr(font["head"], "fontRevision", None) if "head" in font else None,
        },
        "hhea": {
            "ascent": getattr(font["hhea"], "ascent", None) if "hhea" in font else None,
            "descent": getattr(font["hhea"], "descent", None) if "hhea" in font else None,
            "lineGap": getattr(font["hhea"], "lineGap", None) if "hhea" in font else None,
        },
        "os2": {
            "weightClass": getattr(font["OS/2"], "usWeightClass", None) if "OS/2" in font else None,
            "xAvgCharWidth": getattr(font["OS/2"], "xAvgCharWidth", None) if "OS/2" in font else None,
        },
        "glyphs": {
            "glyphOrder": len(font.getGlyphOrder()),
            "maxpNumGlyphs": font["maxp"].numGlyphs if "maxp" in font else None,
            "cmapCodepoints": len(codes),
            "puaCodepoints": len(pua),
            "nonPuaCodepoints": len(codes) - len(pua),
            "codepointMin": f"U+{codes[0]:04X}" if codes else None,
            "codepointMax": f"U+{codes[-1]:04X}" if codes else None,
            "topAdvanceWidths": widths.most_common(6),
        },
        "features": {
            "GSUB": feature_tags(font, "GSUB"),
            "GPOS": feature_tags(font, "GPOS"),
        },
    }
    if reference_path:
        metadata, entries = load_reference(reference_path)
        reference_codes = set(entries.values())
        font_codes = set(codes)
        missing = sorted(reference_codes - font_codes)
        prefixes = Counter(glyph_name.split("-", 1)[0] for glyph_name, code in entries.items() if code in set(missing))
        info["reference"] = {
            "file": os.path.abspath(reference_path),
            "version": metadata.get("version"),
            "date": metadata.get("date"),
            "glyphNames": len(entries),
            "uniqueCodepoints": len(reference_codes),
            "covered": len(reference_codes) - len(missing),
            "missing": len(missing),
            "missingByPrefix": dict(prefixes.most_common()),
            "missingSample": [f"U+{cp:04X}" for cp in missing[:24]],
            "fontExtraOutsideReference": len(font_codes - reference_codes),
        }
    font.close()
    return info


def print_human(info):
    names = info["names"]
    glyphs = info["glyphs"]
    print(f"Archivo: {info['file']}")
    print(f"Tamaño: {info['bytes']:,} bytes ({info['bytes'] / 1048576:.2f} MiB) | flavor: {info['flavor'] or 'sfnt (TTF/OTF)'}")
    print(f"Tablas: {', '.join(info['tables'])}")
    print(f"Familia: {names['family']} | Estilo: {names['subfamily']}")
    print(f"Full name: {names['fullname']} | PostScript: {names['postscript']}")
    if names["typographic_family"] or names["typographic_subfamily"]:
        print(f"Typographic: {names['typographic_family']} / {names['typographic_subfamily']}")
    print(f"Versión: {names['version']}")
    print(f"Copyright: {names['copyright'][:180]}")
    print(f"Licencia (nameID 13): {names['license'][:180]}")
    print(f"License URL: {names['license_url']}")
    print(f"UPM: {info['head']['unitsPerEm']} | hhea asc/desc/gap: {info['hhea']['ascent']}/{info['hhea']['descent']}/{info['hhea']['lineGap']} | peso OS/2: {info['os2']['weightClass']}")
    print(f"Glifos: {glyphs['glyphOrder']:,} | numGlyphs: {glyphs['maxpNumGlyphs']} | cmap: {glyphs['cmapCodepoints']:,}")
    print(f"PUA: {glyphs['puaCodepoints']:,} | no-PUA: {glyphs['nonPuaCodepoints']:,} | rango: {glyphs['codepointMin']}..{glyphs['codepointMax']}")
    print(f"Anchos más comunes: {glyphs['topAdvanceWidths']}")
    print(f"Features GSUB: {', '.join(info['features']['GSUB']) or '(ninguna)'}")
    print(f"Features GPOS: {', '.join(info['features']['GPOS']) or '(ninguna)'}")
    ref = info.get("reference")
    if ref:
        pct = 100.0 * ref["covered"] / ref["uniqueCodepoints"] if ref["uniqueCodepoints"] else 0.0
        print(f"Referencia Nerd Fonts {ref['version']} ({ref['file']}): {ref['glyphNames']:,} nombres, {ref['uniqueCodepoints']:,} codepoints únicos")
        print(f"Cobertura: {ref['covered']:,}/{ref['uniqueCodepoints']:,} ({pct:.2f}%) | faltan: {ref['missing']:,}")
        if ref["missing"]:
            print(f"Faltan por prefijo: {ref['missingByPrefix']}")
            print(f"Ejemplos: {' '.join(ref['missingSample'])}")
        print(f"Codepoints del font ajenos a la referencia (texto base, etc.): {ref['fontExtraOutsideReference']:,}")


def main():
    parser = argparse.ArgumentParser(description="Inventario de fuentes: nombres, tablas, glifos, cobertura PUA y Nerd Fonts")
    parser.add_argument("font", help="Ruta al archivo .ttf/.otf/.woff2")
    parser.add_argument("--reference", help="glyphnames.json de Nerd Fonts para comparar cobertura")
    parser.add_argument("--no-default-reference", action="store_true", help="No usar la referencia incluida en refs/")
    parser.add_argument("--json", action="store_true", help="Salida JSON")
    args = parser.parse_args()
    reference = args.reference
    if reference is None and not args.no_default_reference and DEFAULT_REFERENCE.is_file():
        reference = str(DEFAULT_REFERENCE)
    try:
        info = analyze(args.font, reference)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(info, indent=2, ensure_ascii=False))
    else:
        print_human(info)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
