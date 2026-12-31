#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLS="$ROOT/tools"
REFS="$ROOT/refs"
LICENSES="$ROOT/LICENSES/icons"

HACK_ZIP="$TOOLS/Hack-v3.003-ttf.zip"
PATCHER_ZIP="$TOOLS/FontPatcher-v3.5.1.zip"
FONTFORGE_APPIMAGE="$TOOLS/FontForge-2025-10-09-Linux-x86_64.AppImage"
GLYPHNAMES="$REFS/NerdFonts-glyphnames-3.5.1.json"

HACK_URL="https://github.com/source-foundry/Hack/releases/download/v3.003/Hack-v3.003-ttf.zip"
PATCHER_URL="https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/FontPatcher.zip"
FONTFORGE_URL="https://github.com/fontforge/fontforge/releases/download/20251009/FontForge-2025-10-09-Linux-x86_64.AppImage"
GLYPHNAMES_URL="https://raw.githubusercontent.com/ryanoasis/nerd-fonts/v3.5.1/glyphnames.json"

HACK_SHA="0c2604631b1f055041c68a0e09ae4801acab6c5072ba2db6a822f53c3f8290ac"
PATCHER_SHA="42bcb32145499a35732274c7fc48deb434ad0d2e0e118f98527c1479c6fa251a"
FONTFORGE_SHA="bf72ec45305c663da7d2288822b7d2cfc37846716322bdca4075273c0cef8294"
GLYPHNAMES_SHA="d2fa6615a38eb527462cb71ff17aa44b1d6453d437ed263ab8d5b458393669e8"

mkdir -p "$TOOLS" "$REFS" "$LICENSES" "$ROOT/build/logs" "$ROOT/build/raw"

sha_check() {
  local file="$1"
  local expected="$2"
  local actual
  actual="$(sha256sum "$file" | awk '{print $1}')"
  if [[ "$actual" != "$expected" ]]; then
    echo "Checksum inválido: $file" >&2
    echo "  esperado: $expected" >&2
    echo "  actual:   $actual" >&2
    return 1
  fi
}

ensure_file() {
  local file="$1"
  local url="$2"
  local sha="$3"
  if [[ ! -f "$file" ]]; then
    echo "Descargando $(basename "$file")..."
    curl -fL --retry 3 --retry-delay 2 -o "$file" "$url"
  fi
  sha_check "$file" "$sha"
}

ensure_file "$HACK_ZIP" "$HACK_URL" "$HACK_SHA"
ensure_file "$PATCHER_ZIP" "$PATCHER_URL" "$PATCHER_SHA"
ensure_file "$GLYPHNAMES" "$GLYPHNAMES_URL" "$GLYPHNAMES_SHA"

if [[ ! -f "$TOOLS/Hack-v3.003/ttf/Hack-Regular.ttf" ]]; then
  echo "Extrayendo Hack 3.003..."
  rm -rf "$TOOLS/Hack-v3.003"
  mkdir -p "$TOOLS/Hack-v3.003"
  unzip -q -o "$HACK_ZIP" -d "$TOOLS/Hack-v3.003"
fi

if [[ ! -f "$TOOLS/FontPatcher-v3.5.1/font-patcher" ]]; then
  echo "Extrayendo FontPatcher 3.5.1..."
  rm -rf "$TOOLS/FontPatcher-v3.5.1"
  mkdir -p "$TOOLS/FontPatcher-v3.5.1"
  unzip -q -o "$PATCHER_ZIP" -d "$TOOLS/FontPatcher-v3.5.1"
fi

if [[ ! -x "$FONTFORGE_APPIMAGE" ]]; then
  ensure_file "$FONTFORGE_APPIMAGE" "$FONTFORGE_URL" "$FONTFORGE_SHA"
  chmod +x "$FONTFORGE_APPIMAGE"
fi
sha_check "$FONTFORGE_APPIMAGE" "$FONTFORGE_SHA"

while IFS= read -r -d '' license_file; do
  set_name="$(basename "$(dirname "$license_file")")"
  cp "$license_file" "$LICENSES/${set_name}-$(basename "$license_file")"
done < <(find "$TOOLS/FontPatcher-v3.5.1/src/glyphs" -type f \( -iname 'LICENSE*' -o -iname 'OFL*' \) -print0)

echo "Recursos listos:"
echo "  $TOOLS/Hack-v3.003/ttf"
echo "  $TOOLS/FontPatcher-v3.5.1"
echo "  $FONTFORGE_APPIMAGE"
echo "  $GLYPHNAMES"
