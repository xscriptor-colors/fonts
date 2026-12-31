#!/usr/bin/env python3
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from fontTools.ttLib import TTFont

from watermark_x import load_config as load_watermark_config, load_micro_codepoints, watermark_contours

ROOT = Path(__file__).resolve().parent.parent
REF_PATH = ROOT / "refs" / "NerdFonts-glyphnames-3.5.1.json"
SPEC_PATH = ROOT / "src" / "symbols.json"
WATERMARK_PATH = ROOT / "src" / "watermark.json"
WATERMARK_SPLITED_PATH = ROOT / "src" / "watermark-splited.json"
HACK_DIR = ROOT / "tools" / "Hack-v3.003" / "ttf"
PUA_RANGES = ((0xE000, 0xF8FF), (0xF0000, 0xFFFFD), (0x100000, 0x10FFFD))
FORBIDDEN = ("bitstream", "vera")

VARIANTS = [
    {"key": "XFont", "family": "XFont", "mode": "estándar (iconos ~1.5 celdas, avance 1 celda)"},
    {"key": "XFontMono", "family": "XFont Mono", "mode": "Mono (--mono, iconos de 1 celda)"},
    {"key": "XFontPropo", "family": "XFont Propo", "mode": "Propo (--variable-width-glyphs, iconos proporcionales)"},
]
STYLES = [
    {"ps": "Regular", "style": "Regular", "base": "Hack-Regular.ttf", "weight": 400},
    {"ps": "Bold", "style": "Bold", "base": "Hack-Bold.ttf", "weight": 700},
    {"ps": "Italic", "style": "Italic", "base": "Hack-Italic.ttf", "weight": 400},
    {"ps": "BoldItalic", "style": "Bold Italic", "base": "Hack-BoldItalic.ttf", "weight": 700},
]


def is_pua(cp):
    return any(lo <= cp <= hi for lo, hi in PUA_RANGES)


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def get_name(font, name_id):
    for record in font["name"].names:
        if record.nameID == name_id and record.platformID == 3 and record.langID == 0x409:
            try:
                return record.toUnicode()
            except Exception:
                pass
    for record in font["name"].names:
        if record.nameID == name_id:
            try:
                return record.toUnicode()
            except Exception:
                pass
    return ""


def load_reference():
    with open(REF_PATH, encoding="utf-8") as fh:
        data = json.load(fh)
    meta = data.pop("METADATA", {})
    codes = {int(value["code"], 16) for value in data.values() if "code" in value}
    return meta, codes


def load_spec():
    with open(SPEC_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def check_font(path, family, style, style_ps, base_path, ref_codes, spec, base_cmaps, watermark_config, micro_codepoints, icon_codepoints=None):
    errors = []
    if not path.is_file():
        return {"errors": [f"falta el archivo {path.name}"]}, None
    font = TTFont(path)
    cmap = font.getBestCmap() or {}
    codes = set(cmap)
    ps_family = family.replace(" ", "")
    expected = {
        1: family,
        2: style,
        4: f"{family} {style}",
        6: f"{ps_family}-{style_ps}",
        16: family,
        17: style,
    }
    actual_names = {name_id: get_name(font, name_id) for name_id in (0, 1, 2, 4, 5, 6, 13, 14, 16, 17)}
    for name_id, value in expected.items():
        if actual_names.get(name_id) != value:
            errors.append(f"nameID {name_id}: esperado {value!r}, obtenido {actual_names.get(name_id)!r}")
    for key in (1, 4, 6, 16):
        lowered = (actual_names.get(key) or "").lower()
        for word in FORBIDDEN:
            if word in lowered:
                errors.append(f"nameID {key} contiene palabra reservada {word!r}: {actual_names.get(key)!r}")
    copyright_text = actual_names.get(0) or ""
    license_text = actual_names.get(13) or ""
    license_url = actual_names.get(14) or ""
    if "Source Foundry" not in copyright_text or "Bitstream" not in copyright_text:
        errors.append("nameID 0 no conserva copyright de Hack/Bitstream")
    if "MIT" not in license_text or "Bitstream" not in license_text:
        errors.append("nameID 13 no conserva la licencia MIT + Bitstream Vera")
    if "LICENSE" not in license_url:
        errors.append("nameID 14 sin URL de licencia")

    missing_ref = sorted(ref_codes - codes)
    if missing_ref:
        errors.append(f"faltan {len(missing_ref)} codepoints de Nerd Fonts 3.5.1 (muestra: {[f'U+{c:04X}' for c in missing_ref[:8]]})")
    base_cmap = base_cmaps.get(base_path.name, set())
    missing_base = sorted(base_cmap - codes)
    if missing_base:
        errors.append(f"faltan {len(missing_base)} codepoints de {base_path.name} (muestra: {[f'U+{c:04X}' for c in missing_base[:8]]})")

    micro = []
    brand = []
    for item in spec["glyphs"]:
        cp = int(str(item["codepoint"]).lower().replace("u+", ""), 16)
        glyph_name = cmap.get(cp)
        if glyph_name is None:
            errors.append(f"falta glifo custom U+{cp:04X} ({item['name']})")
            continue
        if glyph_name != item["name"]:
            errors.append(f"U+{cp:04X}: nombre {glyph_name!r} != {item['name']!r}")
        glyph = font["glyf"][glyph_name]
        is_micro = bool(item.get("skip_watermark") or item.get("kind") == "micro")
        if is_micro:
            width = glyph.xMax - glyph.xMin
            height = glyph.yMax - glyph.yMin
            size = float(item["size"])
            if abs(width - size) > 2 or abs(height - size) > 2:
                errors.append(f"micro-x {glyph_name}: tamaño {width}x{height} != {size}")
            cx = (glyph.xMin + glyph.xMax) / 2.0
            cy = (glyph.yMin + glyph.yMax) / 2.0
            if abs(cx - 1233 / 2.0) > 1 or abs(cy - spec.get("upem", 2048) / 2.0) > 1:
                errors.append(f"micro-x {glyph_name}: centro ({cx}, {cy}) inesperado")
            advance, lsb = font["hmtx"].metrics.get(glyph_name, (None, None))
            if advance != spec.get("advance", 1233) or lsb != glyph.xMin:
                errors.append(f"micro-x {glyph_name}: hmtx ({advance}, {lsb}) inesperado; xMin={glyph.xMin}")
            micro.append({"name": glyph_name, "codepoint": f"U+{cp:04X}", "size": int(size), "bbox": [glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax]})
        else:
            if glyph.numberOfContours <= 0:
                errors.append(f"glifo de marca vacío: {glyph_name} (U+{cp:04X})")
            brand.append({
                "name": glyph_name,
                "codepoint": f"U+{cp:04X}",
                "kind": item.get("kind", "brand"),
                "contours": glyph.numberOfContours,
                "points": len(glyph.coordinates) if glyph.numberOfContours > 0 else 0,
                "bbox": [glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax],
            })

    glyf = font["glyf"]
    micro_names = {cmap[cp] for cp in micro_codepoints if cp in cmap}
    reverse_codes = {}
    for cp, glyph_name in cmap.items():
        reverse_codes.setdefault(glyph_name, set()).add(cp)
    scope = watermark_config.get("scope", "all")
    default_advance = int(watermark_config.get("default_advance") or 1233)
    descent = font["hhea"].descent
    watermarked = 0
    skipped_empty = 0
    skipped_micro = 0
    skipped_non_icon = 0
    watermark_mismatch = []
    watermark_unexpected = []
    for glyph_name in font.getGlyphOrder():
        glyph = glyf[glyph_name]
        if glyph.numberOfContours <= 0:
            skipped_empty += 1
            continue
        if glyph_name in micro_names:
            skipped_micro += 1
            continue
        glyph_codes = reverse_codes.get(glyph_name, set())
        is_icon = scope != "icons" or (icon_codepoints is not None and bool(glyph_codes & icon_codepoints))
        advance = font["hmtx"].metrics.get(glyph_name, (default_advance, 0))[0]
        contours = watermark_contours(watermark_config, advance, descent, default_advance)
        expected = [point for contour in contours for point in contour]
        actual = list(glyph.coordinates)[-len(expected):]
        if is_icon:
            if actual != expected:
                watermark_mismatch.append(glyph_name)
            else:
                watermarked += 1
        else:
            if actual == expected:
                watermark_unexpected.append(glyph_name)
            else:
                skipped_non_icon += 1
    if watermark_mismatch:
        errors.append(f"watermark x ausente o incorrecta en {len(watermark_mismatch)} glifos (muestra: {watermark_mismatch[:6]})")
    if watermark_unexpected:
        errors.append(f"watermark x inesperada en {len(watermark_unexpected)} glifos de texto (muestra: {watermark_unexpected[:6]})")
    sample_contours = watermark_contours(watermark_config, default_advance, descent, default_advance)
    sample_points = [point for contour in sample_contours for point in contour]
    watermark_info = {
        "size": watermark_config["size"],
        "stroke": watermark_config["stroke"],
        "right_margin": watermark_config["right_margin"],
        "bottom_margin": watermark_config["bottom_margin"],
        "scope": scope,
        "eligible": watermarked + len(watermark_mismatch),
        "watermarked": watermarked,
        "skipped_empty": skipped_empty,
        "skipped_micro": skipped_micro,
        "skipped_non_icon": skipped_non_icon,
        "unexpected": len(watermark_unexpected),
        "bbox": [
            min(point[0] for point in sample_points),
            min(point[1] for point in sample_points),
            max(point[0] for point in sample_points),
            max(point[1] for point in sample_points),
        ],
        "ok": not watermark_mismatch and not watermark_unexpected,
    }

    info = {
        "file": path.name,
        "family": actual_names.get(1),
        "style": actual_names.get(2),
        "full_name": actual_names.get(4),
        "postscript": actual_names.get(6),
        "variant_family": family,
        "variant_style": style,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "glyphs": len(font.getGlyphOrder()),
        "cmap": len(codes),
        "pua": sum(1 for cp in codes if is_pua(cp)),
        "non_pua": sum(1 for cp in codes if not is_pua(cp)),
        "nf_reference_total": len(ref_codes),
        "nf_covered": len(ref_codes) - len(missing_ref),
        "nf_missing": len(missing_ref),
        "base_codepoints": len(base_cmap),
        "base_covered": len(base_cmap) - len(missing_base),
        "base_missing": len(missing_base),
        "micro_x": micro,
        "brand_glyphs": brand,
        "watermark": watermark_info,
        "weight_class": getattr(font["OS/2"], "usWeightClass", None) if "OS/2" in font else None,
        "version": actual_names.get(5),
        "errors": errors,
    }
    font.close()
    return info, None


def main():
    parser = argparse.ArgumentParser(description="Verifica las 12 fuentes XFont y genera manifiesto")
    parser.add_argument("--write-manifest", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--splited", action="store_true", help="verifica la variante XFont-Splited (x solo en glifos de icono)")
    args = parser.parse_args()

    ref_meta, ref_codes = load_reference()
    spec = load_spec()
    target_dir = ROOT / ("XFont-Splited" if args.splited else "XFont")
    variants = [
        {"key": variant["key"] + ("Splited" if args.splited else ""), "family": variant["family"] + (" Splited" if args.splited else ""), "mode": variant["mode"]}
        for variant in VARIANTS
    ]
    watermark_config = load_watermark_config(WATERMARK_SPLITED_PATH if args.splited else WATERMARK_PATH)
    micro_codepoints = load_micro_codepoints(SPEC_PATH)
    icon_codepoints = None
    if watermark_config.get("scope") == "icons":
        icon_codepoints = set(ref_codes)
        for item in spec["glyphs"]:
            if not (item.get("skip_watermark") or item.get("kind") == "micro"):
                icon_codepoints.add(int(str(item["codepoint"]).lower().replace("u+", ""), 16))
    base_cmaps = {}
    for style in STYLES:
        base_path = HACK_DIR / style["base"]
        if not base_path.is_file():
            print(f"Error: falta base {base_path}", file=sys.stderr)
            return 1
        base_font = TTFont(base_path, lazy=True)
        base_cmaps[base_path.name] = set(base_font.getBestCmap() or {})
        base_font.close()

    results = []
    failures = []
    for variant in variants:
        for style in STYLES:
            filename = f"{variant['key']}-{style['ps']}.ttf"
            info, _ = check_font(
                target_dir / filename,
                variant["family"],
                style["style"],
                style["ps"],
                HACK_DIR / style["base"],
                ref_codes,
                spec,
                base_cmaps,
                watermark_config,
                micro_codepoints,
                icon_codepoints,
            )
            info["mode"] = variant["mode"]
            results.append(info)
            if info["errors"]:
                failures.append((filename, info["errors"]))

    for info in results:
        if not args.quiet:
            status = "OK" if not info["errors"] else "FAIL"
            micro_count = len(info.get("micro_x", []))
            brand_count = len(info.get("brand_glyphs", []))
            watermark = info.get("watermark", {})
            x_label = "x en iconos" if watermark.get("scope") == "icons" else "x en glifos"
            extra = f" | sin x (texto): {watermark.get('skipped_non_icon', 0):,}" if watermark.get("scope") == "icons" else ""
            print(f"[{status}] {info['file']}: {info.get('bytes', 0):,} bytes | {info.get('glyphs', 0):,} glifos | cmap {info.get('cmap', 0):,} | NF {info.get('nf_covered', 0):,}/{info.get('nf_reference_total', 0):,} | base {info.get('base_covered', 0):,}/{info.get('base_codepoints', 0):,} | micro-x {micro_count}/5 | brand {brand_count}/2 | {x_label} {watermark.get('watermarked', 0):,}/{watermark.get('eligible', 0):,}{extra}")

    total_bytes = sum(info.get("bytes", 0) for info in results)
    if args.write_manifest:
        generated = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest = {
            "generated_at": generated,
            "project": "XFont Splited" if args.splited else "XFont",
            "upstream": {
                "base_font": "Hack 3.003 (source-foundry/Hack)",
                "glyph_source": "Nerd Fonts 3.5.1 (ryanoasis/nerd-fonts)",
                "font_patcher": "FontPatcher v3.5.1",
                "fontforge_appimage": "FontForge 20251009 Linux x86_64",
                "glyphnames_metadata": ref_meta,
            },
            "reference": {"file": "refs/NerdFonts-glyphnames-3.5.1.json", "unique_codepoints": len(ref_codes)},
            "micro_x_spec": {"file": "src/symbols.json", "glyphs": spec["glyphs"]},
            "watermark_spec": {"file": "src/watermark-splited.json" if args.splited else "src/watermark.json", "config": watermark_config},
            "totals": {"fonts": len(results), "bytes": total_bytes, "failures": len(failures)},
            "fonts": results,
        }
        target_dir.mkdir(parents=True, exist_ok=True)
        with open(target_dir / "manifest.json", "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, indent=2, ensure_ascii=False)
        if watermark_config.get("scope") == "icons":
            watermark_bullet = f"- Marca de agua x solo en glifos de icono (Nerd Fonts + brand), sin x en texto/base Hack: {watermark_config['size']:.0f} unidades ({watermark_config['size'] / 2048 * 100:.3f}% del em), trazo {watermark_config['stroke']:.0f}%, esquina inferior derecha de la celda"
        else:
            watermark_bullet = f"- Marca de agua x incrustada en cada glifo no vacío (salvo los 5 micro-x): {watermark_config['size']:.0f} unidades ({watermark_config['size'] / 2048 * 100:.3f}% del em), trazo {watermark_config['stroke']:.0f}%, esquina inferior derecha de la celda"
        lines = [
            "# MANIFEST — XFont Splited" if args.splited else "# MANIFEST — XFont",
            "",
            f"Generado: {generated}",
            "",
            "- Base: Hack 3.003 (Regular, Bold, Italic, Bold Italic)",
            "- Glifos: Nerd Fonts 3.5.1 vía font-patcher v3.5.1 (`--complete`)",
            f"- Cobertura Nerd Fonts: {len(ref_codes):,} codepoints únicos",
            "- Micro-x extra: U+F1B00–U+F1B04 (32, 52, 84, 128 y 208 unidades sobre UPM 2048)",
            "- Glifos de marca: U+F1B05 `xfont-xlinux` (X estilizada de X Linux) y U+F1B06 `xfont-kavrion` (logo de Kavrion)",
            watermark_bullet,
            f"- Total: {len(results)} fuentes, {total_bytes:,} bytes",
            "",
            "| Archivo | Familia | Estilo | Bytes | Glifos | cmap | PUA | NF 3.5.1 | Base Hack | Micro-x | Brand | x incrustada | SHA-256 |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for info in results:
            sha = info.get("sha256", "")
            watermark = info.get("watermark", {})
            lines.append(
                f"| `{info['file']}` | {info.get('family', '')} | {info.get('style', '')} | {info.get('bytes', 0):,} | {info.get('glyphs', 0):,} | {info.get('cmap', 0):,} | {info.get('pua', 0):,} | {info.get('nf_covered', 0):,}/{info.get('nf_reference_total', 0):,} | {info.get('base_covered', 0):,}/{info.get('base_codepoints', 0):,} | {len(info.get('micro_x', []))}/5 | {len(info.get('brand_glyphs', []))}/2 | {watermark.get('watermarked', 0):,}/{watermark.get('eligible', 0):,} | `{sha[:16]}…` |"
            )
        lines.extend(["", "SHA-256 completos en `manifest.json`.", ""])
        with open(target_dir / "MANIFEST.md", "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))

    if failures:
        print("", file=sys.stderr)
        for filename, errors in failures:
            for error in errors:
                print(f"ERROR {filename}: {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(results)}/12 fuentes verificadas, {total_bytes:,} bytes totales")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
