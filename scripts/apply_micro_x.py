#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

from make_symbol_font import make_glyph, parse_codepoint

DEFAULT_SPEC = Path(__file__).resolve().parent.parent / "src" / "symbols.json"


def main():
    parser = argparse.ArgumentParser(description="Fija los glifos custom (micro-x) con su tamaño exacto tras font-patcher --custom")
    parser.add_argument("font", help="TTF parcheado que ya contiene los glifos custom")
    parser.add_argument("--spec", default=str(DEFAULT_SPEC), help="JSON de símbolos (por defecto src/symbols.json)")
    parser.add_argument("--output", help="TTF de salida (por defecto sobrescribe la entrada)")
    args = parser.parse_args()

    with open(args.spec, encoding="utf-8") as fh:
        spec = json.load(fh)
    upem = int(spec.get("upem", 2048))
    default_advance = int(spec.get("advance", 1233))

    font = TTFont(args.font)
    if "glyf" not in font:
        print("Error: el font no tiene tabla glyf (se espera TTF)", file=sys.stderr)
        return 1
    cmap = font.getBestCmap() or {}
    glyf = font["glyf"]
    hmtx = font["hmtx"]
    changed = []
    for item in spec["glyphs"]:
        cp = parse_codepoint(item["codepoint"])
        actual = cmap.get(cp)
        if actual is None:
            print(f"Error: falta U+{cp:04X} ({item['name']}) en el font", file=sys.stderr)
            return 1
        advance = int(item.get("advance", default_advance))
        size = item.get("size")
        if size is not None:
            size = float(size)
        glyph = make_glyph(item["path"], item.get("viewbox", "0 0 100 100"), advance, upem, size=size)
        glyf[actual] = glyph
        glyph.recalcBounds(glyf)
        hmtx.metrics[actual] = (advance, getattr(glyph, "xMin", 0) or 0)
        changed.append((actual, cp, getattr(glyph, "xMin", 0), getattr(glyph, "yMin", 0), getattr(glyph, "xMax", 0), getattr(glyph, "yMax", 0), advance))

    output = args.output or args.font
    font.save(output)
    font.close()

    print(f"Glifos custom corregidos en {output}: {len(changed)}")
    for name, cp, xmin, ymin, xmax, ymax, advance in changed:
        print(f"  {name} U+{cp:04X}: bbox ({xmin:.0f}, {ymin:.0f})-({xmax:.0f}, {ymax:.0f}) | {xmax - xmin:.0f}x{ymax - ymin:.0f} | avance {advance}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
