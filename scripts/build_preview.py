#!/usr/bin/env python3
import json
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "XFont" / "XFont-Regular.ttf"
REF = ROOT / "refs" / "NerdFonts-glyphnames-3.5.1.json"
SYMBOLS = ROOT / "src" / "symbols.json"
OUT = ROOT / "preview-glyphs.js"
PUA_RANGES = ((0xE000, 0xF8FF), (0xF0000, 0xFFFFD), (0x100000, 0x10FFFD))

GROUP_ORDER = [
    ("xfont-brand", "XFont brand (X Linux / Kavrion)", "xfont-xlinux U+F1B05 (X estilizada de X Linux) y xfont-kavrion U+F1B06 (logo de Kavrion)"),
    ("xfont", "XFont micro-x extra (propios)", "5 glifos extra U+F1B00–U+F1B04: x geométrica diminuta en 5 tamaños"),
    ("md", "Material Design Icons", "md-* · 6.9k iconos"),
    ("fa", "Font Awesome", "fa-*"),
    ("dev", "Devicons", "dev-*"),
    ("cod", "Codicons", "cod-*"),
    ("oct", "Octicons", "oct-*"),
    ("weather", "Weather Icons", "weather-*"),
    ("fae", "Font Awesome Extension", "fae-*"),
    ("seti", "Seti-UI + original", "seti-*"),
    ("linux", "Font Logos", "linux-* · upstream 'unlicensed'"),
    ("custom", "Seti / Custom", "custom-*"),
    ("ple", "Powerline Extra", "ple-*"),
    ("pl", "Powerline Symbols", "pl-*"),
    ("extra", "Progress Indicators", "extra-*"),
    ("pom", "Pomicons", "pom-*"),
    ("iec", "IEC Power Symbols", "iec-*"),
    ("indent", "Indent Guides", "indent-*"),
    ("base", "Base Hack (texto y símbolos no-PUA)", "Texto, caja, braille, símbolos; se excluyen controles U+0000 y U+000D"),
]
KNOWN = {key for key, _, _ in GROUP_ORDER}


def is_pua(cp):
    return any(lo <= cp <= hi for lo, hi in PUA_RANGES)


def main():
    if not FONT.is_file():
        print(f"Error: falta {FONT}; construir las fuentes primero", file=sys.stderr)
        return 1

    font = TTFont(FONT, lazy=True)
    cmap = set((font.getBestCmap() or {}).keys())
    font.close()

    with open(REF, encoding="utf-8") as fh:
        raw = json.load(fh)
    meta = raw.pop("METADATA", {})
    by_code = defaultdict(list)
    for glyph_name, value in raw.items():
        by_code[int(value["code"], 16)].append(glyph_name)

    with open(SYMBOLS, encoding="utf-8") as fh:
        symbols = json.load(fh)
    symbol_by_code = {int(str(item["codepoint"]).lower().replace("u+", ""), 16): item for item in symbols["glyphs"]}

    missing_nf = sorted(set(by_code) - cmap)
    if missing_nf:
        print(f"Error: faltan {len(missing_nf)} codepoints Nerd Fonts en {FONT.name}", file=sys.stderr)
        return 1

    entries = []
    group_counts = defaultdict(int)
    seen = set()

    for item in symbols["glyphs"]:
        cp = int(str(item["codepoint"]).lower().replace("u+", ""), 16)
        if cp not in cmap:
            print(f"Error: falta micro-x U+{cp:04X} en {FONT.name}", file=sys.stderr)
            return 1
        is_micro = bool(item.get("skip_watermark") or item.get("kind") == "micro")
        group = "xfont" if is_micro else "xfont-brand"
        entry = {
            "c": chr(cp),
            "h": f"{cp:04X}",
            "n": item["name"],
            "g": group,
        }
        if is_micro:
            entry["m"] = int(item["size"])
        entries.append(entry)
        group_counts[group] += 1
        seen.add(cp)

    for cp in sorted(by_code):
        names = by_code[cp]
        prefix = names[0].split("-", 1)[0]
        group = prefix if prefix in KNOWN else "other"
        entries.append({"c": chr(cp), "h": f"{cp:04X}", "n": " / ".join(names), "g": group})
        group_counts[group] += 1
        seen.add(cp)

    for cp in sorted(cmap - seen):
        if cp < 0x20 or 0x7F <= cp <= 0x9F:
            continue
        if is_pua(cp):
            print(f"Aviso: codepoint PUA sin nombre conocido U+{cp:04X}", file=sys.stderr)
            continue
        try:
            uname = unicodedata.name(chr(cp), "")
        except ValueError:
            uname = ""
        entries.append({"c": chr(cp), "h": f"{cp:04X}", "n": uname or f"U+{cp:04X}", "g": "base"})
        group_counts["base"] += 1

    groups = []
    for key, label, note in GROUP_ORDER:
        count = group_counts.get(key, 0)
        if count:
            groups.append({"k": key, "l": label, "d": note, "n": count})
    for key in sorted(group_counts):
        if key not in KNOWN and group_counts[key]:
            groups.append({"k": key, "l": key, "d": key + "-*", "n": group_counts[key]})

    delta = sorted(cmap)
    payload = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "font": FONT.name,
        "reference": meta.get("version"),
        "total": len(entries),
        "total_mapped": len(cmap),
        "excluded_control": len(cmap) - len(entries),
        "groups": groups,
        "glyphs": entries,
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("window.XFONT_PREVIEW = ")
        json.dump(payload, fh, ensure_ascii=True, separators=(",", ":"))
        fh.write(";\n")

    print(f"Generado {OUT.name}: {len(entries):,} glifos en {len(groups)} grupos | {OUT.stat().st_size:,} bytes")
    for group in groups:
        print(f"  {group['k']}: {group['n']:,} — {group['l']}")
    print(f"Codepoints mapeados en {FONT.name}: {len(cmap):,} | excluidos por control: {payload['excluded_control']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
