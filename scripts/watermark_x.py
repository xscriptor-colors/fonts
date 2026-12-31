#!/usr/bin/env python3
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = ROOT / "src" / "watermark.json"
DEFAULT_SYMBOLS = ROOT / "src" / "symbols.json"
DEFAULT_REFERENCE = ROOT / "refs" / "NerdFonts-glyphnames-3.5.1.json"


def parse_codepoint(value):
    if isinstance(value, int):
        return value
    return int(str(value).strip().lower().replace("u+", ""), 16)


def load_config(path=DEFAULT_CONFIG):
    with open(path, encoding="utf-8") as fh:
        config = json.load(fh)
    config.setdefault("size", 64)
    config.setdefault("stroke", 12)
    config.setdefault("right_margin", 8)
    config.setdefault("bottom_margin", 12)
    config.setdefault("default_advance", 1233)
    config.setdefault("skip_empty", True)
    config.setdefault("skip_micro", True)
    config.setdefault("scope", "all")
    if config["scope"] not in ("all", "icons"):
        raise ValueError("scope debe ser 'all' o 'icons'")
    for key in ("size", "stroke", "right_margin", "bottom_margin"):
        config[key] = float(config[key])
    if config["size"] <= 0 or config["stroke"] <= 0:
        raise ValueError("size y stroke deben ser positivos")
    if config["stroke"] >= 50:
        raise ValueError("stroke debe ser menor que 50 (porcentaje del viewbox)")
    return config


def load_micro_codepoints(path=DEFAULT_SYMBOLS):
    with open(path, encoding="utf-8") as fh:
        spec = json.load(fh)
    return {
        parse_codepoint(item["codepoint"])
        for item in spec.get("glyphs", [])
        if item.get("skip_watermark") or item.get("kind") == "micro"
    }


def watermark_contours(config, advance, descent, default_advance=None):
    size = config["size"]
    stroke = config["stroke"]
    right_margin = config["right_margin"]
    bottom_margin = config["bottom_margin"]
    cell_advance = advance if advance > 0 else (default_advance or config["default_advance"])
    x0 = cell_advance - right_margin - size
    y0 = descent + bottom_margin
    scale = size / 100.0
    shapes = (
        ((0, stroke), (stroke, 0), (100, 100 - stroke), (100 - stroke, 100)),
        ((100 - stroke, 0), (100, stroke), (stroke, 100), (0, 100 - stroke)),
    )
    return [
        [(int(round(x0 + px * scale)), int(round(y0 + size - py * scale))) for px, py in shape]
        for shape in shapes
    ]


def load_icon_codepoints(reference_path=DEFAULT_REFERENCE, symbols_path=DEFAULT_SYMBOLS):
    with open(reference_path, encoding="utf-8") as fh:
        raw = json.load(fh)
    raw.pop("METADATA", None)
    codes = {int(value["code"], 16) for value in raw.values() if "code" in value}
    with open(symbols_path, encoding="utf-8") as fh:
        spec = json.load(fh)
    for item in spec.get("glyphs", []):
        if not (item.get("skip_watermark") or item.get("kind") == "micro"):
            codes.add(parse_codepoint(item["codepoint"]))
    return codes


def apply_to_font(font, config, micro_codepoints, icon_codepoints=None):
    glyf = font["glyf"]
    hmtx = font["hmtx"].metrics
    cmap = font.getBestCmap() or {}
    reverse = {}
    for cp, glyph_name in cmap.items():
        reverse.setdefault(glyph_name, set()).add(cp)
    descent = font["hhea"].descent
    advances = Counter(advance for advance, _ in hmtx.values())
    default_advance = int(config.get("default_advance") or advances.most_common(1)[0][0])
    scope = config.get("scope", "all")

    stats = {
        "watermarked": 0,
        "skipped_empty": 0,
        "skipped_micro": 0,
        "skipped_non_icon": 0,
        "scope": scope,
        "contours_added": 0,
        "points_added": 0,
    }
    sample_box = None
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.numberOfContours <= 0 and config["skip_empty"]:
            stats["skipped_empty"] += 1
            continue
        if config["skip_micro"] and (reverse.get(name, set()) & micro_codepoints):
            stats["skipped_micro"] += 1
            continue
        if scope == "icons" and icon_codepoints is not None and not (reverse.get(name, set()) & icon_codepoints):
            stats["skipped_non_icon"] += 1
            continue
        advance = hmtx.get(name, (default_advance, 0))[0]
        contours = watermark_contours(config, advance, descent, default_advance)
        flat = [point for contour in contours for point in contour]
        old_length = len(glyph.coordinates)
        if hasattr(glyph.coordinates, "extend"):
            glyph.coordinates.extend(flat)
        else:
            glyph.coordinates = GlyphCoordinates(list(glyph.coordinates) + flat)
        glyph.flags.extend([1] * len(flat))
        index = old_length
        for contour in contours:
            index += len(contour)
            glyph.endPtsOfContours.append(index - 1)
        glyph.numberOfContours += len(contours)
        glyph.recalcBounds(glyf)
        hmtx[name] = (advance, getattr(glyph, "xMin", 0) or 0)
        stats["watermarked"] += 1
        stats["contours_added"] += len(contours)
        stats["points_added"] += len(flat)
        if sample_box is None:
            sample_box = [p for contour in contours for p in contour]

    if stats["watermarked"]:
        xs_min = []
        ys_min = []
        xs_max = []
        ys_max = []
        for name in font.getGlyphOrder():
            glyph = glyf[name]
            if glyph.numberOfContours > 0:
                xs_min.append(glyph.xMin)
                ys_min.append(glyph.yMin)
                xs_max.append(glyph.xMax)
                ys_max.append(glyph.yMax)
        font["head"].xMin = min(xs_min)
        font["head"].yMin = min(ys_min)
        font["head"].xMax = max(xs_max)
        font["head"].yMax = max(ys_max)

    xs = [point[0] for point in sample_box]
    ys = [point[1] for point in sample_box]
    stats["watermark_bbox"] = [min(xs), min(ys), max(xs), max(ys)]
    stats["size"] = config["size"]
    stats["stroke"] = config["stroke"]
    return stats


def main():
    parser = argparse.ArgumentParser(description="Incrusta una x diminuta en cada glifo no vacío de una fuente TTF")
    parser.add_argument("font")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--symbols", default=str(DEFAULT_SYMBOLS), help="JSON con codepoints micro-x a excluir")
    parser.add_argument("--reference", default=str(DEFAULT_REFERENCE), help="glyphnames.json de Nerd Fonts para scope=icons")
    parser.add_argument("--output", help="TTF de salida (por defecto sobrescribe la entrada)")
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        micro = load_micro_codepoints(args.symbols)
        icons = load_icon_codepoints(args.reference, args.symbols) if config.get("scope") == "icons" else None
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    font = TTFont(args.font)
    if "glyf" not in font:
        print("Error: el font no tiene tabla glyf (se espera TTF)", file=sys.stderr)
        return 1
    stats = apply_to_font(font, config, micro, icons)
    output = args.output or args.font
    font.save(output)
    font.close()
    extra = f" | scope: {stats['scope']} | omitidos no-icono: {stats['skipped_non_icon']}" if stats["scope"] == "icons" else ""
    print(
        f"Watermark x en {output}: {stats['watermarked']:,} glifos | omitidos vacíos: {stats['skipped_empty']} | omitidos micro-x: {stats['skipped_micro']}{extra} | "
        f"x de {stats['size']:.0f}u (stroke {stats['stroke']:.0f}%) bbox {stats['watermark_bbox']} | +{stats['contours_added']:,} contornos"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
