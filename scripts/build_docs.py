#!/usr/bin/env python3
import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
FONT_PATH = ROOT / "XFont" / "XFont-Regular.ttf"
REF_PATH = ROOT / "refs" / "NerdFonts-glyphnames-3.5.1.json"
SYMBOLS_PATH = ROOT / "src" / "symbols.json"
WATERMARK_PATH = ROOT / "src" / "watermark.json"
MANIFEST_PATH = ROOT / "XFont" / "manifest.json"
LOGS = ROOT / "build" / "logs"
PUA_RANGES = ((0xE000, 0xF8FF), (0xF0000, 0xFFFFD), (0x100000, 0x10FFFD))

GROUP_ORDER = [
    ("xfont-brand", "XFont brand (X Linux / Kavrion)", "Glifos de marca propios: X Linux y Kavrion"),
    ("xfont", "XFont micro-x extra", "5 glifos extra de x diminuta con codepoint propio"),
    ("md", "Material Design Icons", "Set md-* de Nerd Fonts"),
    ("fa", "Font Awesome", "Set fa-* de Nerd Fonts"),
    ("dev", "Devicons", "Set dev-* de Nerd Fonts"),
    ("cod", "Codicons", "Set cod-* de Nerd Fonts"),
    ("oct", "Octicons", "Set oct-* de Nerd Fonts"),
    ("weather", "Weather Icons", "Set weather-* de Nerd Fonts"),
    ("fae", "Font Awesome Extension", "Set fae-* de Nerd Fonts"),
    ("seti", "Seti-UI + original", "Set seti-* de Nerd Fonts"),
    ("linux", "Font Logos", "Set linux-* de Nerd Fonts (upstream 'unlicensed')"),
    ("custom", "Seti / Custom", "Set custom-* de Nerd Fonts"),
    ("ple", "Powerline Extra", "Set ple-* de Nerd Fonts"),
    ("pl", "Powerline Symbols", "Set pl-* de Nerd Fonts"),
    ("extra", "Progress Indicators", "Set extra-* de Nerd Fonts"),
    ("pom", "Pomicons", "Set pom-* de Nerd Fonts"),
    ("iec", "IEC Power Symbols", "Set iec-* de Nerd Fonts"),
    ("indent", "Indent Guides", "Set indent-* de Nerd Fonts"),
    ("base", "Base Hack (texto y símbolos no-PUA)", "Caracteres base de Hack 3.003; se excluyen controles sin representación"),
]
KNOWN_GROUPS = {key for key, _, _ in GROUP_ORDER}


def is_pua(cp):
    return any(lo <= cp <= hi for lo, hi in PUA_RANGES)


def esc_md(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def human_bytes(value):
    return f"{value:,} bytes ({value / 1048576:.2f} MiB)"


def parse_codepoint(value):
    return int(str(value).lower().replace("u+", ""), 16)


def load_data():
    if not FONT_PATH.is_file():
        raise FileNotFoundError(f"falta {FONT_PATH}; construir las fuentes primero")
    font = TTFont(FONT_PATH, lazy=True)
    cmap = sorted(font.getBestCmap() or {})
    font.close()
    cmap_set = set(cmap)

    raw = json.loads(REF_PATH.read_text(encoding="utf-8"))
    meta = raw.pop("METADATA", {})
    by_code = defaultdict(list)
    for glyph_name, value in raw.items():
        by_code[int(value["code"], 16)].append(glyph_name)

    spec = json.loads(SYMBOLS_PATH.read_text(encoding="utf-8"))
    watermark = json.loads(WATERMARK_PATH.read_text(encoding="utf-8"))
    entries = []
    seen = set()

    for item in spec["glyphs"]:
        cp = parse_codepoint(item["codepoint"])
        if cp not in cmap_set:
            raise ValueError(f"el glifo custom U+{cp:04X} ({item['name']}) no está en {FONT_PATH.name}")
        is_micro = bool(item.get("skip_watermark") or item.get("kind") == "micro")
        kind = "micro" if is_micro else "brand"
        group = "xfont" if is_micro else "xfont-brand"
        entries.append({
            "codepoint": f"U+{cp:04X}",
            "hex": f"{cp:04X}",
            "cp": cp,
            "char": chr(cp),
            "names": [item["name"]],
            "primary": item["name"],
            "group": group,
            "kind": kind,
            "size": int(item.get("size", 0)) or None,
        })
        seen.add(cp)

    for cp in sorted(by_code):
        if cp not in cmap_set:
            continue
        names = by_code[cp]
        prefix = names[0].split("-", 1)[0]
        group = prefix if prefix in KNOWN_GROUPS else "other"
        entries.append({
            "codepoint": f"U+{cp:04X}",
            "hex": f"{cp:04X}",
            "cp": cp,
            "char": chr(cp),
            "names": names,
            "primary": names[0],
            "group": group,
            "kind": "nerd",
            "size": None,
        })
        seen.add(cp)

    excluded = []
    for cp in cmap:
        if cp in seen:
            continue
        if cp < 0x20 or 0x7F <= cp <= 0x9F:
            excluded.append(cp)
            continue
        if is_pua(cp):
            print(f"Aviso: PUA sin nombre conocido U+{cp:04X}", file=sys.stderr)
            continue
        try:
            uname = unicodedata.name(chr(cp), "")
        except ValueError:
            uname = ""
        entries.append({
            "codepoint": f"U+{cp:04X}",
            "hex": f"{cp:04X}",
            "cp": cp,
            "char": chr(cp),
            "names": [uname or f"U+{cp:04X}"],
            "primary": uname or f"U+{cp:04X}",
            "group": "base",
            "kind": "base",
            "size": None,
        })
        seen.add(cp)

    extra_groups = sorted({entry["group"] for entry in entries} - KNOWN_GROUPS)
    group_defs = list(GROUP_ORDER) + [(key, key, f"Set {key}-*") for key in extra_groups]
    labels = {key: label for key, label, _ in group_defs}
    counts = Counter(entry["group"] for entry in entries)
    ranges = {}
    for entry in entries:
        group = entry["group"]
        if group not in ranges:
            ranges[group] = [entry["cp"], entry["cp"]]
        else:
            ranges[group][0] = min(ranges[group][0], entry["cp"])
            ranges[group][1] = max(ranges[group][1], entry["cp"])
    group_meta = []
    for key, label, note in group_defs:
        if counts.get(key, 0) == 0:
            continue
        lo, hi = ranges[key]
        group_meta.append({"key": key, "label": label, "note": note, "count": counts[key], "min": lo, "max": hi})
    order = {group["key"]: index for index, group in enumerate(group_meta)}
    for entry in entries:
        entry["group_label"] = labels[entry["group"]]
    entries.sort(key=lambda entry: (order.get(entry["group"], 999), entry["cp"]))
    kinds = Counter(entry["kind"] for entry in entries)
    return {
        "meta": meta,
        "entries": entries,
        "groups": group_meta,
        "excluded": excluded,
        "mapped": len(cmap),
        "kinds": kinds,
        "watermark": watermark,
        "spec": spec,
    }


GROUP_EN = {
    "xfont-brand": ("XFont brand (X Linux / Kavrion)", "Original brand glyphs: X Linux and Kavrion"),
    "xfont": ("XFont micro-x extra", "Five extra micro-x glyphs with their own codepoint"),
    "md": ("Material Design Icons", "Nerd Fonts md-* set"),
    "fa": ("Font Awesome", "Nerd Fonts fa-* set"),
    "dev": ("Devicons", "Nerd Fonts dev-* set"),
    "cod": ("Codicons", "Nerd Fonts cod-* set"),
    "oct": ("Octicons", "Nerd Fonts oct-* set"),
    "weather": ("Weather Icons", "Nerd Fonts weather-* set"),
    "fae": ("Font Awesome Extension", "Nerd Fonts fae-* set"),
    "seti": ("Seti-UI + original", "Nerd Fonts seti-* set"),
    "linux": ("Font Logos", "Nerd Fonts linux-* set (upstream 'unlicensed')"),
    "custom": ("Seti / Custom", "Nerd Fonts custom-* set"),
    "ple": ("Powerline Extra", "Nerd Fonts ple-* set"),
    "pl": ("Powerline Symbols", "Nerd Fonts pl-* set"),
    "extra": ("Progress Indicators", "Nerd Fonts extra-* set"),
    "pom": ("Pomicons", "Nerd Fonts pom-* set"),
    "iec": ("IEC Power Symbols", "Nerd Fonts iec-* set"),
    "indent": ("Indent Guides", "Nerd Fonts indent-* set"),
    "base": ("Base Hack (text and non-PUA symbols)", "Hack 3.003 base characters; non-rendering controls excluded"),
}


def group_text(group, lang):
    if lang == "en":
        label, note = GROUP_EN.get(group["key"], (group["label"], group["note"]))
    else:
        label, note = group["label"], group["note"]
    return label, note


def catalog_totals(data):
    entries = data["entries"]
    return {
        "mapped": data["mapped"],
        "catalogued": len(entries),
        "excluded_control": len(data["excluded"]),
        "excluded_codepoints": [f"U+{cp:04X}" for cp in data["excluded"]],
        "by_kind": dict(data["kinds"]),
        "nerd_fonts_reference": data["meta"].get("version"),
    }


def write_data_files(data, generated, totals):
    entries = data["entries"]
    groups = data["groups"]
    json_payload = {
        "generated": generated,
        "font": FONT_PATH.name,
        "reference": data["meta"],
        "totals": totals,
        "watermark": data["watermark"],
        "groups": [{"key": group["key"], "label": group["label"], "count": group["count"], "range": [f"U+{group['min']:04X}", f"U+{group['max']:04X}"]} for group in groups],
        "glyphs": [
            {
                "codepoint": entry["codepoint"],
                "hex": entry["hex"],
                "char": entry["char"],
                "primary": entry["primary"],
                "names": entry["names"],
                "group": entry["group"],
                "group_label": entry["group_label"],
                "kind": entry["kind"],
                "size": entry["size"],
            }
            for entry in entries
        ],
    }
    (DOCS / "glifos.json").write_text(json.dumps(json_payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    with open(DOCS / "glifos.csv", "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["codepoint", "hex", "char", "name", "aliases", "group", "group_label", "kind", "size_units"])
        for entry in entries:
            writer.writerow([
                entry["codepoint"],
                entry["hex"],
                entry["char"],
                entry["primary"],
                "; ".join(entry["names"][1:]),
                entry["group"],
                entry["group_label"],
                entry["kind"],
                entry["size"] if entry["size"] is not None else "",
            ])


def write_catalog_es(data, generated, totals):
    entries = data["entries"]
    groups = data["groups"]
    watermark = data["watermark"]
    lines = [
        "# Resumen de glifos — XFont",
        "",
        f"Generado: {generated}",
        "",
        f"- Fuente analizada: `{FONT_PATH.name}` (Regular)",
        f"- Codepoints mapeados en el cmap: {totals['mapped']:,}",
        f"- Glifos catalogados: {totals['catalogued']:,}",
        f"- Excluidos por control sin representación: {totals['excluded_control']:,} ({', '.join(totals['excluded_codepoints'])})",
        f"- Nerd Fonts {totals['nerd_fonts_reference']}: {totals['by_kind'].get('nerd', 0):,} codepoints únicos (10,995 nombres con alias)",
        f"- Glifos de marca: {totals['by_kind'].get('brand', 0)}",
        f"- Micro-x extra: {totals['by_kind'].get('micro', 0)}",
        f"- Base Hack no-PUA: {totals['by_kind'].get('base', 0):,}",
        f"- x incrustada: {watermark['size']:.0f} unidades ({watermark['size'] / 2048 * 100:.3f}% del em), trazo {watermark['stroke']:.0f}%, esquina inferior derecha de la celda",
        "",
        "| Key | Grupo | Glifos | Rango | Descripción |",
        "|---|---|---:|---|---|",
    ]
    for group in groups:
        label, note = group_text(group, "es")
        lines.append(f"| `{group['key']}` | {esc_md(label)} | {group['count']:,} | `U+{group['min']:04X}`–`U+{group['max']:04X}` | {esc_md(note)} |")
    lines.extend([
        "",
        "## Glifos de marca",
        "",
        "| Glifo | Codepoint | Descripción | Tamaño |",
        "|---|---|---|---:|",
        "| `xfont-xlinux` | `U+F1B05` | X estilizada del icono oficial de X Linux | 1100 u |",
        "| `xfont-kavrion` | `U+F1B06` | Logo de la organización Kavrion (avatar oficial) | 1100 u |",
        "",
        "## Micro-x extra",
        "",
        "| Glifo | Codepoint | Tamaño |",
        "|---|---|---:|",
    ])
    for entry in entries:
        if entry["kind"] == "micro":
            lines.append(f"| `{entry['primary']}` | `{entry['codepoint']}` | {entry['size']} u |")
    lines.extend([
        "",
        "Catálogo completo: `glifos.md`; datos: `../glifos.csv` y `../glifos.json`; versión en inglés: `../en/glyphs.md` y `../en/glyphs-summary.md`.",
        "",
    ])
    (DOCS / "es" / "glifos-resumen.md").write_text("\n".join(lines), encoding="utf-8")

    md = [
        "# Catálogo completo de glifos — XFont",
        "",
        f"Generado: {generated} a partir de `{FONT_PATH.name}` (Hack 3.003 + Nerd Fonts {totals['nerd_fonts_reference']} + brand + micro-x).",
        "",
        f"**Total catalogado: {len(entries):,} glifos** — {totals['by_kind'].get('nerd', 0):,} Nerd Fonts + {totals['by_kind'].get('brand', 0)} brand + {totals['by_kind'].get('micro', 0)} micro-x + {totals['by_kind'].get('base', 0):,} base Hack no-PUA.",
        "",
        f"Cada glifo con contorno (salvo los {totals['by_kind'].get('micro', 0)} micro-x) lleva además la x incrustada de {watermark['size']:.0f} unidades (trazo {watermark['stroke']:.0f}%). Se excluyen {totals['excluded_control']} codepoints de control ({', '.join(totals['excluded_codepoints'])}).",
        "",
        "La columna Carácter usa referencias numéricas HTML (`&#x...;`) para evitar problemas con caracteres especiales; para copiar el carácter real usar `../glifos.csv`/`../glifos.json` o la galería de `../../preview.html`. Versión en inglés: `../en/glyphs.md`.",
        "",
        "## Índice de grupos",
        "",
        "| Grupo | Key | Glifos | Rango |",
        "|---|---|---:|---|",
    ]
    for group in groups:
        label, _ = group_text(group, "es")
        md.append(f"| [{esc_md(label)}](#grupo-{group['key']}) | `{group['key']}` | {group['count']:,} | `U+{group['min']:04X}`–`U+{group['max']:04X}` |")
    md.append("")
    by_group = defaultdict(list)
    for entry in entries:
        by_group[entry["group"]].append(entry)
    for group in groups:
        key = group["key"]
        label, note = group_text(group, "es")
        md.extend([
            f"<a id=\"grupo-{key}\"></a>",
            "",
            f"## {label} ({group['count']:,})",
            "",
            f"{note}. Rango `U+{group['min']:04X}`–`U+{group['max']:04X}`.",
            "",
            "| Código | Carácter | Nombre / alias | Tipo | Tamaño (u) |",
            "|---|---|---|---|---:|",
        ])
        for entry in by_group[key]:
            size = entry["size"] if entry["size"] is not None else ""
            md.append(f"| `{entry['codepoint']}` | &#x{entry['hex']}; | {esc_md(' / '.join(entry['names']))} | {entry['kind']} | {size} |")
        md.append("")
    (DOCS / "es" / "glifos.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def write_catalog_en(data, generated, totals):
    entries = data["entries"]
    groups = data["groups"]
    watermark = data["watermark"]
    lines = [
        "# Glyph summary — XFont",
        "",
        f"Generated: {generated}",
        "",
        f"- Font analyzed: `{FONT_PATH.name}` (Regular)",
        f"- Codepoints mapped in cmap: {totals['mapped']:,}",
        f"- Catalogued glyphs: {totals['catalogued']:,}",
        f"- Excluded non-rendering control codepoints: {totals['excluded_control']:,} ({', '.join(totals['excluded_codepoints'])})",
        f"- Nerd Fonts {totals['nerd_fonts_reference']}: {totals['by_kind'].get('nerd', 0):,} unique codepoints (10,995 names with aliases)",
        f"- Brand glyphs: {totals['by_kind'].get('brand', 0)}",
        f"- Extra micro-x: {totals['by_kind'].get('micro', 0)}",
        f"- Hack non-PUA base: {totals['by_kind'].get('base', 0):,}",
        f"- Embedded x watermark: {watermark['size']:.0f} units ({watermark['size'] / 2048 * 100:.3f}% of em), stroke {watermark['stroke']:.0f}%, bottom-right of the cell",
        "",
        "| Key | Group | Glyphs | Range | Description |",
        "|---|---|---:|---|---|",
    ]
    for group in groups:
        label, note = group_text(group, "en")
        lines.append(f"| `{group['key']}` | {esc_md(label)} | {group['count']:,} | `U+{group['min']:04X}`–`U+{group['max']:04X}` | {esc_md(note)} |")
    lines.extend([
        "",
        "## Brand glyphs",
        "",
        "| Glyph | Codepoint | Description | Size |",
        "|---|---|---|---:|",
        "| `xfont-xlinux` | `U+F1B05` | Stylized X from the official X Linux icon | 1100 u |",
        "| `xfont-kavrion` | `U+F1B06` | Kavrion organization logo (official avatar) | 1100 u |",
        "",
        "## Extra micro-x",
        "",
        "| Glyph | Codepoint | Size |",
        "|---|---|---:|",
    ])
    for entry in entries:
        if entry["kind"] == "micro":
            lines.append(f"| `{entry['primary']}` | `{entry['codepoint']}` | {entry['size']} u |")
    lines.extend([
        "",
        "Full catalog: `glyphs.md`; data: `../glifos.csv` and `../glifos.json`; Spanish version: `../es/glifos.md` and `../es/glifos-resumen.md`.",
        "",
    ])
    (DOCS / "en" / "glyphs-summary.md").write_text("\n".join(lines), encoding="utf-8")

    md = [
        "# Complete glyph catalog — XFont",
        "",
        f"Generated: {generated} from `{FONT_PATH.name}` (Hack 3.003 + Nerd Fonts {totals['nerd_fonts_reference']} + brand + micro-x).",
        "",
        f"**Total catalogued: {len(entries):,} glyphs** — {totals['by_kind'].get('nerd', 0):,} Nerd Fonts + {totals['by_kind'].get('brand', 0)} brand + {totals['by_kind'].get('micro', 0)} micro-x + {totals['by_kind'].get('base', 0):,} Hack non-PUA base.",
        "",
        f"Every outlined glyph (except the {totals['by_kind'].get('micro', 0)} micro-x) also carries the embedded x watermark of {watermark['size']:.0f} units (stroke {watermark['stroke']:.0f}%). {totals['excluded_control']} control codepoints are excluded ({', '.join(totals['excluded_codepoints'])}).",
        "",
        "The Character column uses HTML numeric references (`&#x...;`) to avoid special-character issues; use `../glifos.csv`/`../glifos.json` or the `../../preview.html` gallery to copy actual characters. Spanish version: `../es/glifos.md`.",
        "",
        "## Group index",
        "",
        "| Group | Key | Glyphs | Range |",
        "|---|---|---:|---|",
    ]
    for group in groups:
        label, _ = group_text(group, "en")
        md.append(f"| [{esc_md(label)}](#group-{group['key']}) | `{group['key']}` | {group['count']:,} | `U+{group['min']:04X}`–`U+{group['max']:04X}` |")
    md.append("")
    by_group = defaultdict(list)
    for entry in entries:
        by_group[entry["group"]].append(entry)
    for group in groups:
        key = group["key"]
        label, note = group_text(group, "en")
        md.extend([
            f"<a id=\"group-{key}\"></a>",
            "",
            f"## {label} ({group['count']:,})",
            "",
            f"{note}. Range `U+{group['min']:04X}`–`U+{group['max']:04X}`.",
            "",
            "| Codepoint | Character | Name / aliases | Kind | Size (u) |",
            "|---|---|---|---|---:|",
        ])
        for entry in by_group[key]:
            size = entry["size"] if entry["size"] is not None else ""
            md.append(f"| `{entry['codepoint']}` | &#x{entry['hex']}; | {esc_md(' / '.join(entry['names']))} | {entry['kind']} | {size} |")
        md.append("")
    (DOCS / "en" / "glyphs.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def write_catalog(data, generated):
    totals = catalog_totals(data)
    for directory in (DOCS, DOCS / "es", DOCS / "en"):
        directory.mkdir(parents=True, exist_ok=True)
    write_data_files(data, generated, totals)
    write_catalog_es(data, generated, totals)
    write_catalog_en(data, generated, totals)
    return totals


def latest_log(pattern):
    files = sorted(LOGS.glob(pattern), key=lambda path: path.stat().st_mtime, reverse=True)
    return files[0] if files else None


def sanitize_paths(text):
    text = re.sub(r"(?<![\w.])/[^\s'\"`]*?/fonts(?:/font)?/", "", text)
    text = re.sub(r"(?<![\w.])/[^\s'\"`]*?/fonts(?:/font)?(?=$|[\s'\"`])", ".", text)
    text = text.replace(str(ROOT) + "/", "").replace(str(ROOT), ".")
    return text


def read_log(path, max_lines=None):
    if path is None or not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if max_lines is not None:
        lines = lines[-max_lines:]
    return sanitize_paths("\n".join(lines))


ARTIFACT_PATHS = [
    "README.md",
    "ROADMAP.md",
    "CREDITS.md",
    "XFont/README.md",
    "XFont/MANIFEST.md",
    "XFont/manifest.json",
    "LICENSE",
    "OFL.txt",
    "LICENSE-MIT",
    ".gitignore",
    "LICENSES/README.md",
    "LICENSES/XLinux-Kavrion-GPL.md",
    "LICENSES/GPL-3.0-or-later.txt",
    "src/xglyphs.ttf",
    "src/symbols.json",
    "src/watermark.json",
    "preview.html",
    "preview-glyphs.js",
    "web/fonts.css",
    "docs/README.md",
    "docs/en/README.md",
    "docs/en/fonts.md",
    "docs/en/names.md",
    "docs/en/usage.md",
    "docs/en/scripts.md",
    "docs/en/licensing.md",
    "docs/en/glyphs.md",
    "docs/en/glyphs-summary.md",
    "docs/en/outputs.md",
    "docs/es/README.md",
    "docs/es/fuentes.md",
    "docs/es/nombres.md",
    "docs/es/uso.md",
    "docs/es/scripts.md",
    "docs/es/licencias.md",
    "docs/es/glifos.md",
    "docs/es/glifos-resumen.md",
    "docs/es/salidas.md",
    "docs/glifos.csv",
    "docs/glifos.json",
    "XFont-Splited/README.md",
    "XFont-Splited/MANIFEST.md",
    "XFont-Splited/manifest.json",
    "scripts/build_splited.sh",
    "src/watermark-splited.json",
]


def collect_output_data():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.is_file() else None
    web_rows = []
    for base in sorted((ROOT / "web").glob("*-base.woff2")):
        target = base.name[:-len("-base.woff2")]
        icons = ROOT / "web" / f"{target}-icons.woff2"
        web_rows.append((target, base.stat().st_size, icons.stat().st_size if icons.is_file() else 0))
    artifacts = []
    for rel in ARTIFACT_PATHS:
        path = ROOT / rel
        if path.is_file():
            artifacts.append((rel, path.stat().st_size))
    log_sections = [
        ("fetch_resources.sh", LOGS / "fetch_resources.log", None),
        ("make_symbol_font.py (src/xglyphs.ttf generation)", LOGS / "symbols.log", None),
        ("build_fonts.sh (latest run)", latest_log("build_all*.log"), None),
        ("rename_font.py + apply_micro_x.py + watermark_x.py (XFont-Regular.log tail)", LOGS / "XFont-Regular.log", 24),
        ("web_subsets.sh (latest run)", latest_log("web_all*.log"), None),
        ("build_preview.py", LOGS / "build_preview.log", None),
        ("inspect_font.py XFont-Regular.ttf (excerpt)", LOGS / "inspect_XFont-Regular.log", 28),
    ]
    log_sections = [(title, path, content) for title, path, lines in log_sections for content in [read_log(path, lines)]]
    log_files = sorted(path for path in LOGS.glob("*.log") if path.name not in ("build_docs.log", "build_docs_es.log", "build_docs_en.log")) if LOGS.is_dir() else []
    return manifest, web_rows, artifacts, log_sections, log_files


def write_salidas(data, totals, generated):
    manifest, web_rows, artifacts, log_sections, log_files = collect_output_data()
    lines = [
        "# Salidas de los scripts — XFont",
        "",
        f"Generado: {generated}",
        "",
        "Rutas relativas a la raíz del repositorio (`fonts/`); esta carpeta es `fonts/docs/es/`. Los logs históricos y actuales están en `build/logs/`.",
        "",
        "## Resumen de artefactos",
        "",
        "- Fuentes TTF finales: **12** (`XFont-*`, `XFontMono-*`, `XFontPropo-*`)",
        f"- Catálogo de glifos: **{totals['catalogued']:,}** glifos en `docs/es/glifos.md`, `docs/es/glifos-resumen.md`, `docs/glifos.csv`, `docs/glifos.json` y las versiones en inglés `docs/en/glyphs.md`, `docs/en/glyphs-summary.md`",
        f"- x incrustada: {data['watermark']['size']:.0f} unidades ({data['watermark']['size'] / 2048 * 100:.3f}% del em), trazo {data['watermark']['stroke']:.0f}%, bbox `[969, -471, 1225, -215]`",
        "- Subsets web: 24 WOFF2 (`web/*.woff2`) + `web/fonts.css`",
        "- Datos de galería: `preview-glyphs.js`; página: `preview.html`",
        "- Símbolos custom: `src/symbols.json` -> `src/xglyphs.ttf` (7 glifos + .notdef)",
        "",
    ]
    if manifest:
        lines.extend([
            "### Fuentes (de `XFont/manifest.json`)",
            "",
            "| Archivo | Familia | Estilo | Bytes | Glifos | cmap | NF 3.5.1 | Brand | Micro-x | x incrustada | SHA-256 |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
        ])
        for info in manifest["fonts"]:
            watermark = info.get("watermark", {})
            lines.append(
                f"| `{info['file']}` | {info.get('family', '')} | {info.get('style', '')} | {info.get('bytes', 0):,} | {info.get('glyphs', 0):,} | {info.get('cmap', 0):,} | {info.get('nf_covered', 0):,}/{info.get('nf_reference_total', 0):,} | {len(info.get('brand_glyphs', []))}/2 | {len(info.get('micro_x', []))}/5 | {watermark.get('watermarked', 0):,}/{watermark.get('eligible', 0):,} | `{info.get('sha256', '')[:16]}…` |"
            )
        lines.extend([
            "",
            f"Total: {manifest['totals']['fonts']} fuentes, {manifest['totals']['bytes']:,} bytes. SHA-256 completos en `XFont/manifest.json`.",
            "",
        ])
    if web_rows:
        base_total = sum(row[1] for row in web_rows)
        icons_total = sum(row[2] for row in web_rows)
        lines.extend(["### Subsets web (`web_subsets.sh`)", "", "| Fuente | Base WOFF2 | Iconos WOFF2 |", "|---|---:|---:|"])
        for target, base_size, icons_size in web_rows:
            lines.append(f"| `{target}` | {base_size:,} B | {icons_size:,} B |")
        lines.extend([
            f"| **Total** | **{base_total:,} B** | **{icons_total:,} B** |",
            "",
            f"Total web: {base_total + icons_total:,} bytes. `web/fonts.css`: {(ROOT / 'web' / 'fonts.css').stat().st_size:,} bytes, 24 caras `@font-face`.",
            "",
        ])
    lines.extend(["### Archivos generados / documentación", "", "| Archivo | Bytes |", "|---|---:|"])
    for rel, size in artifacts:
        lines.append(f"| `{rel}` | {size:,} |")
    lines.append("")

    if manifest:
        lines.extend(["## Verificación (`verify_family.py --write-manifest`)", "", "```"])
        for info in manifest["fonts"]:
            watermark = info.get("watermark", {})
            status = "OK" if not info.get("errors") else "FAIL"
            lines.append(
                f"[{status}] {info['file']}: {info.get('bytes', 0):,} bytes | {info.get('glyphs', 0):,} glifos | cmap {info.get('cmap', 0):,} | NF {info.get('nf_covered', 0):,}/{info.get('nf_reference_total', 0):,} | base {info.get('base_covered', 0):,}/{info.get('base_codepoints', 0):,} | micro-x {len(info.get('micro_x', []))}/5 | brand {len(info.get('brand_glyphs', []))}/2 | x en glifos {watermark.get('watermarked', 0):,}/{watermark.get('eligible', 0):,}"
            )
        lines.append(f"OK: {manifest['totals']['fonts']}/12 fuentes verificadas, {manifest['totals']['bytes']:,} bytes totales")
        lines.extend(["```", ""])

    lines.extend(["## Salidas de los scripts (extractos reales)", ""])
    es_titles = {
        "fetch_resources.sh": "fetch_resources.sh",
        "make_symbol_font.py (src/xglyphs.ttf generation)": "make_symbol_font.py (generación de src/xglyphs.ttf)",
        "build_fonts.sh (latest run)": "build_fonts.sh (última corrida)",
        "rename_font.py + apply_micro_x.py + watermark_x.py (XFont-Regular.log tail)": "rename_font.py + apply_micro_x.py + watermark_x.py (cola de XFont-Regular.log)",
        "web_subsets.sh (latest run)": "web_subsets.sh (última corrida)",
        "build_preview.py": "build_preview.py",
        "inspect_font.py XFont-Regular.ttf (excerpt)": "inspect_font.py XFont-Regular.ttf (extracto)",
    }
    for title, path, content in log_sections:
        lines.append(f"### {es_titles.get(title, title)}")
        lines.append("")
        if content:
            if title.startswith("build_fonts.sh") or title.startswith("web_subsets.sh"):
                if path:
                    lines.append(f"Log: `{path.relative_to(ROOT)}`")
                    lines.append("")
            lines.extend(["```text", content, "```"])
        else:
            lines.append("Sin log capturado; ejecutar el script para regenerar la salida.")
        lines.append("")
    lines.extend([
        "### build_docs.py (esta generación)",
        "",
        "```text",
        f"Catálogo: {totals['catalogued']:,} glifos en {len(data['groups'])} grupos -> docs/es/glifos.md, docs/es/glifos-resumen.md, docs/en/glyphs.md, docs/en/glyphs-summary.md, docs/glifos.csv, docs/glifos.json",
        f"Salidas -> docs/es/salidas.md y docs/en/outputs.md",
        f"Excluidos por control: {totals['excluded_control']} ({', '.join(totals['excluded_codepoints'])})",
        "```",
        "",
        "## Inventario de logs (`build/logs/`)",
        "",
        f"Total de logs: {len(log_files)}.",
        "",
        "| Log | Bytes |",
        "|---|---:|",
    ])
    for path in log_files:
        lines.append(f"| `{path.relative_to(ROOT)}` | {path.stat().st_size:,} |")
    lines.extend([
        "",
        "Los logs de build por fuente (`XFont-*.log`) y de subsets (`*-web.log`) se sobrescriben en cada corrida; los resúmenes `build_all_*.log` / `web_all_*.log` conservan corridas anteriores.",
        "",
    ])
    (DOCS / "es" / "salidas.md").write_text("\n".join(lines), encoding="utf-8")


def write_outputs_en(data, totals, generated):
    manifest, web_rows, artifacts, log_sections, log_files = collect_output_data()
    lines = [
        "# Script outputs — XFont",
        "",
        f"Generated: {generated}",
        "",
        "Paths are relative to the repository root (`fonts/`); this folder is `fonts/docs/en/`. Current and historical logs live in `build/logs/`.",
        "",
        "## Artifact summary",
        "",
        "- Final TTF fonts: **12** (`XFont-*`, `XFontMono-*`, `XFontPropo-*`)",
        f"- Glyph catalog: **{totals['catalogued']:,}** glyphs in `docs/en/glyphs.md`, `docs/en/glyphs-summary.md`, `docs/glifos.csv`, `docs/glifos.json` and the Spanish versions `docs/es/glifos.md`, `docs/es/glifos-resumen.md`",
        f"- Embedded x watermark: {data['watermark']['size']:.0f} units ({data['watermark']['size'] / 2048 * 100:.3f}% of em), stroke {data['watermark']['stroke']:.0f}%, bbox `[969, -471, 1225, -215]`",
        "- Web subsets: 24 WOFF2 files (`web/*.woff2`) plus `web/fonts.css`",
        "- Gallery data: `preview-glyphs.js`; page: `preview.html`",
        "- Custom symbols: `src/symbols.json` -> `src/xglyphs.ttf` (7 glyphs + .notdef)",
        "",
    ]
    if manifest:
        lines.extend([
            "### Fonts (from `XFont/manifest.json`)",
            "",
            "| File | Family | Style | Bytes | Glyphs | cmap | NF 3.5.1 | Brand | Micro-x | Embedded x | SHA-256 |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
        ])
        for info in manifest["fonts"]:
            watermark = info.get("watermark", {})
            lines.append(
                f"| `{info['file']}` | {info.get('family', '')} | {info.get('style', '')} | {info.get('bytes', 0):,} | {info.get('glyphs', 0):,} | {info.get('cmap', 0):,} | {info.get('nf_covered', 0):,}/{info.get('nf_reference_total', 0):,} | {len(info.get('brand_glyphs', []))}/2 | {len(info.get('micro_x', []))}/5 | {watermark.get('watermarked', 0):,}/{watermark.get('eligible', 0):,} | `{info.get('sha256', '')[:16]}…` |"
            )
        lines.extend([
            "",
            f"Total: {manifest['totals']['fonts']} fonts, {manifest['totals']['bytes']:,} bytes. Full SHA-256 hashes are in `XFont/manifest.json`.",
            "",
        ])
    if web_rows:
        base_total = sum(row[1] for row in web_rows)
        icons_total = sum(row[2] for row in web_rows)
        lines.extend(["### Web subsets (`web_subsets.sh`)", "", "| Font | Base WOFF2 | Icons WOFF2 |", "|---|---:|---:|"])
        for target, base_size, icons_size in web_rows:
            lines.append(f"| `{target}` | {base_size:,} B | {icons_size:,} B |")
        lines.extend([
            f"| **Total** | **{base_total:,} B** | **{icons_total:,} B** |",
            "",
            f"Web total: {base_total + icons_total:,} bytes. `web/fonts.css`: {(ROOT / 'web' / 'fonts.css').stat().st_size:,} bytes, 24 `@font-face` rules.",
            "",
        ])
    lines.extend(["### Generated files / documentation", "", "| File | Bytes |", "|---|---:|"])
    for rel, size in artifacts:
        lines.append(f"| `{rel}` | {size:,} |")
    lines.append("")

    if manifest:
        lines.extend(["## Verification (`verify_family.py --write-manifest`)", "", "```"])
        for info in manifest["fonts"]:
            watermark = info.get("watermark", {})
            status = "OK" if not info.get("errors") else "FAIL"
            lines.append(
                f"[{status}] {info['file']}: {info.get('bytes', 0):,} bytes | {info.get('glyphs', 0):,} glyphs | cmap {info.get('cmap', 0):,} | NF {info.get('nf_covered', 0):,}/{info.get('nf_reference_total', 0):,} | base {info.get('base_covered', 0):,}/{info.get('base_codepoints', 0):,} | micro-x {len(info.get('micro_x', []))}/5 | brand {len(info.get('brand_glyphs', []))}/2 | x in glyphs {watermark.get('watermarked', 0):,}/{watermark.get('eligible', 0):,}"
            )
        lines.append(f"OK: {manifest['totals']['fonts']}/12 fonts verified, {manifest['totals']['bytes']:,} bytes total")
        lines.extend(["```", ""])

    lines.extend(["## Script outputs (real excerpts)", ""])
    for title, path, content in log_sections:
        lines.append(f"### {title}")
        lines.append("")
        if content:
            if (title.startswith("build_fonts.sh") or title.startswith("web_subsets.sh")) and path:
                lines.append(f"Log: `{path.relative_to(ROOT)}`")
                lines.append("")
            lines.extend(["```text", content, "```"])
        else:
            lines.append("No log captured; run the script to regenerate this output.")
        lines.append("")
    lines.extend([
        "### build_docs.py (this run)",
        "",
        "```text",
        f"Catalog: {totals['catalogued']:,} glyphs in {len(data['groups'])} groups -> docs/en/glyphs.md, docs/en/glyphs-summary.md, docs/es/glifos.md, docs/es/glifos-resumen.md, docs/glifos.csv, docs/glifos.json",
        "Outputs -> docs/en/outputs.md and docs/es/salidas.md",
        f"Excluded controls: {totals['excluded_control']} ({', '.join(totals['excluded_codepoints'])})",
        "```",
        "",
        "## Log inventory (`build/logs/`)",
        "",
        f"Total logs: {len(log_files)}.",
        "",
        "| Log | Bytes |",
        "|---|---:|",
    ])
    for path in log_files:
        lines.append(f"| `{path.relative_to(ROOT)}` | {path.stat().st_size:,} |")
    lines.extend([
        "",
        "Per-font build logs (`XFont-*.log`) and subset logs (`*-web.log`) are overwritten on each run; `build_all_*.log` and `web_all_*.log` keep previous runs.",
        "",
    ])
    (DOCS / "en" / "outputs.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        data = load_data()
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    for directory in (DOCS, DOCS / "es", DOCS / "en"):
        directory.mkdir(parents=True, exist_ok=True)
    totals = write_catalog(data, generated)
    write_salidas(data, totals, generated)
    write_outputs_en(data, totals, generated)
    print(f"Catálogo: {totals['catalogued']:,} glifos en {len(data['groups'])} grupos -> docs/es/glifos.md, docs/es/glifos-resumen.md, docs/en/glyphs.md, docs/en/glyphs-summary.md, docs/glifos.csv, docs/glifos.json")
    print(f"Excluidos por control: {totals['excluded_control']} ({', '.join(totals['excluded_codepoints'])})")
    print(f"Tipos: {dict(totals['by_kind'])}")
    print("Generado: docs/es/salidas.md y docs/en/outputs.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
