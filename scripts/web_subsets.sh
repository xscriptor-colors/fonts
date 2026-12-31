#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [[ -n "${PYTHON:-}" ]]; then
  PY="$PYTHON"
elif [[ -x "$ROOT/.venv/bin/python" ]]; then
  PY="$ROOT/.venv/bin/python"
else
  PY="python3"
fi

WEB="$ROOT/web"
LOGS="$ROOT/build/logs"
JOBS="${JOBS:-4}"
PUA_RANGES="E000-F8FF,F0000-FFFFD,100000-10FFFD"
mkdir -p "$WEB" "$LOGS"

VARIANTS=(
  "XFont|XFont"
  "XFontMono|XFont Mono"
  "XFontPropo|XFont Propo"
)
STYLES=(
  "Regular|normal|400"
  "Bold|normal|700"
  "Italic|italic|400"
  "BoldItalic|italic|700"
)

subset_one() {
  local target="$1"
  local font="$ROOT/XFont/${target}.ttf"
  if [[ ! -f "$font" ]]; then
    echo "Error: falta $font" >&2
    return 1
  fi
  "$PY" "$ROOT/scripts/subset_font.py" "$font" "$WEB/${target}-base.woff2" >"$LOGS/${target}-web.log" 2>&1
  "$PY" "$ROOT/scripts/subset_font.py" "$font" "$WEB/${target}-icons.woff2" --only-unicodes "$PUA_RANGES" >>"$LOGS/${target}-web.log" 2>&1
  echo "[web] $target"
}

declare -a PIDS=()
wait_group() {
  local pid
  local failed=0
  for pid in "${PIDS[@]}"; do
    if ! wait "$pid"; then
      failed=1
    fi
  done
  PIDS=()
  if (( failed )); then
    echo "Error: un subset web falló" >&2
    exit 1
  fi
}

CSS="$WEB/fonts.css"
: >"$CSS"

for variant in "${VARIANTS[@]}"; do
  IFS='|' read -r family_ps family_name <<<"$variant"
  for style in "${STYLES[@]}"; do
    IFS='|' read -r style_ps css_style css_weight <<<"$style"
    target="${family_ps}-${style_ps}"
    subset_one "$target" &
    PIDS+=("$!")
    if (( ${#PIDS[@]} >= JOBS )); then
      wait_group
    fi
    cat >>"$CSS" <<EOF
@font-face {
  font-family: "$family_name";
  font-style: $css_style;
  font-weight: $css_weight;
  font-display: swap;
  src: url("./${target}-base.woff2") format("woff2");
  unicode-range: U+0000-D7FF, U+F900-EFFFF;
}

@font-face {
  font-family: "$family_name";
  font-style: $css_style;
  font-weight: $css_weight;
  font-display: swap;
  src: url("./${target}-icons.woff2") format("woff2");
  unicode-range: U+E000-F8FF, U+F0000-10FFFD;
}

EOF
  done
done

wait_group
echo "Subsets web generados en $WEB"
