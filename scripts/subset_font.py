#!/usr/bin/env python3
import argparse
import os
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

PUA_RANGES = ((0xE000, 0xF8FF), (0xF0000, 0xFFFFD), (0x100000, 0x10FFFD))


def is_pua(cp):
    return any(lo <= cp <= hi for lo, hi in PUA_RANGES)


def parse_unicodes(spec):
    result = set()
    for raw in spec.split(","):
        part = raw.strip().replace("U+", "").replace("u+", "")
        if not part:
            continue
        if "-" in part:
            start, end = part.split("-", 1)
            start = int(start.strip(), 16)
            end = int(end.strip(), 16)
            if end < start:
                raise ValueError(f"Rango inválido: {raw}")
            result.update(range(start, end + 1))
        else:
            result.add(int(part, 16))
    return result


def infer_flavor(path, flavor):
    if flavor != "auto":
        return None if flavor == "ttf" else flavor
    suffix = Path(path).suffix.lower()
    if suffix == ".woff2":
        return "woff2"
    if suffix == ".woff":
        return "woff"
    return None


def main():
    parser = argparse.ArgumentParser(description="Subset de fuentes con fontTools (útil para WOFF2 web)")
    parser.add_argument("input", help="Fuente de entrada")
    parser.add_argument("output", help="Fuente de salida (.woff2, .woff, .ttf)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--full", action="store_true", help="Incluir todos los codepoints del cmap")
    group.add_argument("--only-unicodes", metavar="SPEC", help="Incluir solo estos codepoints/rangos (hex, coma)")
    parser.add_argument("--add-unicodes", metavar="SPEC", help="Añadir codepoints/rangos al subset base (no-PUA)")
    parser.add_argument("--flavor", choices=["auto", "woff2", "woff", "ttf"], default="auto", help="Formato de salida (auto por extensión)")
    parser.add_argument("--layout-features", default="*", help="Features OpenType a conservar (por defecto todas)")
    parser.add_argument("--no-drop-pfed", action="store_true", help="Conservar la tabla privada PfEd de FontForge")
    args = parser.parse_args()

    flavor = infer_flavor(args.output, args.flavor)
    if flavor == "woff2":
        try:
            import brotli
        except ImportError:
            print("Error: WOFF2 requiere el paquete brotli (pip install brotli)", file=sys.stderr)
            return 1

    font = TTFont(args.input)
    cmap = font.getBestCmap() or {}
    available = set(cmap)
    if args.full:
        selected = set(available)
    elif args.only_unicodes:
        try:
            selected = parse_unicodes(args.only_unicodes)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
    else:
        selected = {cp for cp in available if not is_pua(cp)}
        if args.add_unicodes:
            try:
                selected |= parse_unicodes(args.add_unicodes)
            except ValueError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                return 1

    requested = set(selected)
    missing = sorted(requested - available)
    selected &= available
    if not selected:
        print("Error: el subset resultante está vacío", file=sys.stderr)
        return 1

    options = subset.Options()
    options.flavor = flavor
    options.name_IDs = ["*"]
    options.name_languages = ["*"]
    options.notdef_outline = True
    options.recalc_bounds = True
    options.layout_features = [feature.strip() for feature in args.layout_features.split(",")] if args.layout_features else []
    if not args.no_drop_pfed:
        options.drop_tables += ["PfEd"]

    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=sorted(selected))
    subsetter.subset(font)
    if flavor:
        font.flavor = flavor
    output_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(output_dir, exist_ok=True)
    font.save(args.output)
    font.close()

    in_size = os.path.getsize(args.input)
    out_size = os.path.getsize(args.output)
    ratio = 100.0 * out_size / in_size if in_size else 0.0
    print(f"Entrada: {in_size:,} bytes | Salida: {out_size:,} bytes ({ratio:.1f}% del original)")
    print(f"Codepoints solicitados: {len(requested):,} | incluidos: {len(selected):,} | no presentes en el font: {len(missing):,}")
    if missing:
        print("No presentes (muestra): " + " ".join(f"U+{cp:04X}" for cp in missing[:16]))
    print(f"Flavor: {flavor or 'sfnt'}")


if __name__ == "__main__":
    raise SystemExit(main())
