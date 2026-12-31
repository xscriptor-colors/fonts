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

if ! "$PY" -c "import fontTools" >/dev/null 2>&1; then
  echo "Error: falta fontTools para $PY. Crear venv: python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt" >&2
  exit 1
fi

"$ROOT/scripts/fetch_resources.sh"

PATCHER_DIR="$ROOT/tools/FontPatcher-v3.5.1"
PATCHER="$PATCHER_DIR/font-patcher"
HACK_DIR="$ROOT/tools/Hack-v3.003/ttf"
FONTFORGE_APPIMAGE="${FONTFORGE_APPIMAGE:-$ROOT/tools/FontForge-2025-10-09-Linux-x86_64.AppImage}"
SYMBOLS_JSON="$ROOT/src/symbols.json"
XGLYPHS="$ROOT/src/xglyphs.ttf"
OUT_DIR="$ROOT/XFont-Splited"
WATERMARK_CONFIG="$ROOT/src/watermark-splited.json"
JOBS="${JOBS:-4}"
PATTERN="${1:-}"

FF_CMD=()
if [[ -x "$FONTFORGE_APPIMAGE" ]]; then
  FF_CMD=("$FONTFORGE_APPIMAGE" -script "$PATCHER")
elif command -v fontforge >/dev/null 2>&1; then
  FF_CMD=(fontforge -script "$PATCHER")
else
  echo "Error: no hay FontForge AppImage ejecutable ni fontforge en PATH" >&2
  exit 1
fi

mkdir -p "$ROOT/build/logs" "$ROOT/build/raw-splited" "$OUT_DIR"
"$PY" "$ROOT/scripts/make_symbol_font.py" "$XGLYPHS" --spec "$SYMBOLS_JSON" >"$ROOT/build/logs/symbols.log"

build_one() {
  local family_ps="$1"
  local family_name="$2"
  local width_flag="$3"
  local style_ps="$4"
  local style_name="$5"
  local base_file="$6"
  local target="${family_ps}-${style_ps}.ttf"
  local log="$ROOT/build/logs/splited-${family_ps}-${style_ps}.log"
  local rawdir="$ROOT/build/raw-splited/${family_ps}-${style_ps}"
  local flag_args=()
  if [[ -n "$width_flag" ]]; then
    flag_args=("$width_flag")
  fi
  rm -rf "$rawdir"
  mkdir -p "$rawdir"
  echo "[build] $target"
  "${FF_CMD[@]}" "$HACK_DIR/$base_file" \
    --complete \
    --custom "$XGLYPHS" \
    --name "${family_ps}-${style_ps}" \
    "${flag_args[@]}" \
    -out "$rawdir" \
    --no-progressbars --quiet >"$log" 2>&1
  local raw
  raw="$(find "$rawdir" -maxdepth 1 -type f -name '*.ttf' -print -quit)"
  if [[ -z "$raw" ]]; then
    echo "[error] $target: font-patcher no generó TTF (ver $log)" >&2
    tail -n 20 "$log" >&2 || true
    return 1
  fi
  "$PY" "$ROOT/scripts/rename_font.py" "$raw" "$OUT_DIR/$target" \
    --family "$family_name" --style "$style_name" >>"$log" 2>&1
  "$PY" "$ROOT/scripts/apply_micro_x.py" "$OUT_DIR/$target" \
    --spec "$SYMBOLS_JSON" >>"$log" 2>&1
  "$PY" "$ROOT/scripts/watermark_x.py" "$OUT_DIR/$target" \
    --config "$WATERMARK_CONFIG" --symbols "$SYMBOLS_JSON" --reference "$ROOT/refs/NerdFonts-glyphnames-3.5.1.json" >>"$log" 2>&1
  echo "[ok] $target"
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
    echo "Error: un job de build falló" >&2
    exit 1
  fi
}

run_job() {
  build_one "$@" &
  PIDS+=("$!")
  if (( ${#PIDS[@]} >= JOBS )); then
    wait_group
  fi
}

VARIANTS=(
  "XFontSplited|XFont Splited|"
  "XFontMonoSplited|XFont Mono Splited|--mono"
  "XFontPropoSplited|XFont Propo Splited|--variable-width-glyphs"
)
STYLES=(
  "Regular|Regular|Hack-Regular.ttf"
  "Bold|Bold|Hack-Bold.ttf"
  "Italic|Italic|Hack-Italic.ttf"
  "BoldItalic|Bold Italic|Hack-BoldItalic.ttf"
)

for variant in "${VARIANTS[@]}"; do
  IFS='|' read -r family_ps family_name width_flag <<<"$variant"
  for style in "${STYLES[@]}"; do
    IFS='|' read -r style_ps style_name base_file <<<"$style"
    target="${family_ps}-${style_ps}"
    if [[ -n "$PATTERN" && "$target" != *"$PATTERN"* ]]; then
      continue
    fi
    run_job "$family_ps" "$family_name" "$width_flag" "$style_ps" "$style_name" "$base_file"
  done
done

wait_group
echo "Build completo: $(ls -1 "$OUT_DIR"/XFont*Splited-*.ttf 2>/dev/null | wc -l) fuentes en $OUT_DIR"
