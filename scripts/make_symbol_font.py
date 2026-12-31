#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont


def parse_codepoint(value):
    if isinstance(value, int):
        return value
    text = str(value).strip().lower().replace("u+", "")
    return int(text, 16)


def parse_viewbox(value):
    parts = re.split(r"[\s,]+", str(value).strip())
    if len(parts) != 4:
        raise ValueError("viewbox debe tener 4 números: minx miny ancho alto")
    minx, miny, width, height = (float(part) for part in parts)
    if width <= 0 or height <= 0:
        raise ValueError("viewbox con ancho/alto inválido")
    return minx, miny, width, height


def sanitize_ps(value):
    return re.sub(r"[^A-Za-z0-9]", "", value) or "Font"


def check_glyph_name(name):
    if not name or name == ".notdef":
        raise ValueError("glyph name inválido")
    if not re.match(r"^[A-Za-z_.][A-Za-z0-9._-]*$", name):
        raise ValueError(f"glyph name inválido: {name!r}")
    return name


def make_glyph(path_data, viewbox, advance, upem, size=None):
    minx, miny, width, height = parse_viewbox(viewbox)
    if size is not None:
        if size <= 0:
            raise ValueError("size debe ser positivo")
        scale = float(size) / max(width, height)
    else:
        scale = min(advance / width, upem / height)
    dx = (advance - width * scale) / 2.0 - minx * scale
    dy = (upem + height * scale) / 2.0 + miny * scale
    pen = TTGlyphPen(None)
    quad = Cu2QuPen(pen, 1.0, reverse_direction=False)
    parse_path(path_data, TransformPen(quad, (scale, 0, 0, -scale, dx, dy)))
    return pen.glyph()


def build_font(glyphs, output, family="XFont Symbols", style="Regular", upem=2048, advance=1233, copyright_text="Copyright (c) 2026 Xscriptor"):
    names = [check_glyph_name(glyph["name"]) for glyph in glyphs]
    codepoints = [parse_codepoint(glyph["codepoint"]) for glyph in glyphs]
    if len(set(names)) != len(names):
        raise ValueError("glyph names duplicados")
    if len(set(codepoints)) != len(codepoints):
        raise ValueError("codepoints duplicados")

    fb = FontBuilder(upem, isTTF=True)
    empty = TTGlyphPen(None).glyph()
    glyf = {".notdef": empty}
    cmap = {}
    advances = {}
    for glyph, name, cp in zip(glyphs, names, codepoints):
        viewbox = glyph.get("viewbox", "0 0 100 100")
        advance_glyph = int(glyph.get("advance", advance))
        size = glyph.get("size")
        if size is not None:
            size = float(size)
        g = make_glyph(glyph["path"], viewbox, advance_glyph, upem, size=size)
        glyf[name] = g
        advances[name] = advance_glyph
        cmap[cp] = name

    fb.setupGlyphOrder([".notdef"] + names)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyf)
    metrics = {".notdef": (advance, 0)}
    summary = []
    for name, cp in zip(names, codepoints):
        g = glyf[name]
        lsb = getattr(g, "xMin", 0) or 0
        metrics[name] = (advances[name], lsb)
        summary.append((name, cp, getattr(g, "xMin", 0), getattr(g, "yMin", 0), getattr(g, "xMax", 0), getattr(g, "yMax", 0)))
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=round(upem * 1901 / 2048), descent=-round(upem * 483 / 2048), lineGap=0)
    ps_name = f"{sanitize_ps(family)}-{sanitize_ps(style)}"
    fb.setupNameTable({
        "familyName": family,
        "styleName": style,
        "uniqueFontIdentifier": f"1.000;{ps_name}",
        "fullName": f"{family} {style}",
        "version": "Version 1.000",
        "psName": ps_name,
        "copyright": copyright_text,
    })
    fb.setupOS2(
        sTypoAscender=round(upem * 1556 / 2048),
        sTypoDescender=-round(upem * 492 / 2048),
        sTypoLineGap=0,
        usWinAscent=round(upem * 1901 / 2048),
        usWinDescent=round(upem * 483 / 2048),
        usWeightClass=400,
    )
    fb.setupPost()
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fb.save(str(output_path))

    print(f"Fuente de símbolos: {output_path} | familia: {family} {style} | UPM: {upem} | advance: {advance}")
    for name, cp, xmin, ymin, xmax, ymax in summary:
        print(f"  {name}: U+{cp:04X} | bbox ({xmin:.0f}, {ymin:.0f})-({xmax:.0f}, {ymax:.0f})")
    print(f"Glifos: {len(names) + 1} (incluye .notdef)")


def load_spec(path):
    with open(path, encoding="utf-8") as fh:
        spec = json.load(fh)
    return spec


def main():
    parser = argparse.ArgumentParser(description="Genera una fuente de símbolos TTF desde paths SVG para usar con font-patcher --custom")
    parser.add_argument("output", help="TTF de salida")
    parser.add_argument("--spec", help="JSON con familia/upem/advance/glyphs; alternativa a los flags de un solo glifo")
    parser.add_argument("--glyph-name", help="Nombre del glifo (modo un solo glifo)")
    parser.add_argument("--codepoint", help="Codepoint en hexadecimal, p. ej. F1B00")
    parser.add_argument("--path", help="Path SVG (atributo d)")
    parser.add_argument("--viewbox", default="0 0 100 100", help="viewBox del path: 'minx miny ancho alto'")
    parser.add_argument("--size", type=float, help="Tamaño exacto máximo en unidades de la fuente (por defecto: ajustar a la celda)")
    parser.add_argument("--advance", type=int, default=1233, help="Ancho de celda en unidades de la fuente (Hack: 1233)")
    parser.add_argument("--upem", type=int, default=2048, help="Unidades por em (Hack: 2048)")
    parser.add_argument("--family", default="XFont Symbols")
    parser.add_argument("--style", default="Regular")
    parser.add_argument("--copyright", default="Copyright (c) 2026 Xscriptor")
    args = parser.parse_args()

    try:
        if args.spec:
            spec = load_spec(args.spec)
            build_font(
                glyphs=spec["glyphs"],
                output=args.output,
                family=spec.get("family", args.family),
                style=spec.get("style", args.style),
                upem=int(spec.get("upem", args.upem)),
                advance=int(spec.get("advance", args.advance)),
                copyright_text=spec.get("copyright", args.copyright),
            )
        else:
            if not (args.glyph_name and args.codepoint and args.path):
                parser.error("en modo simple se requieren --glyph-name, --codepoint y --path")
            glyph = {"name": args.glyph_name, "codepoint": args.codepoint, "path": args.path, "viewbox": args.viewbox, "advance": args.advance, "size": args.size}
            build_font([glyph], args.output, args.family, args.style, args.upem, args.advance, args.copyright)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
