#!/bin/sh
# Thrillhaven site: pre-publish gate. Portable POSIX sh, no network.
# Exits 1 (FAIL) while anything below is found in the published folder (docs/) or the README:
#   1. placeholders: [ANY-CAPS-TOKEN], [TO CONFIRM...], #download-pending
#   2. banned words and phrases (legal review section 8 plus the owner's list)
#   3. em dashes
#   4. external URLs other than github.com/thrillhaven, github.com/ThemeParkWorldDecomp and the site's own origin
#   5. anything that looks like game data, a binary, or an oversized file
#
#   sh scripts/prepublish-check.sh [--root <repo-copy>]
#   SITE_ORIGIN=https://example.org sh scripts/prepublish-check.sh   # the site's own address, once decided
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ "${1:-}" = "--root" ] && [ -n "${2:-}" ]; then ROOT="$(cd "$2" && pwd)"; fi
SITE="$ROOT/docs"
SITE_ORIGIN="${SITE_ORIGIN:-https://thrillhaven.github.io}"
MAX_BYTES=2000000
FAILS=0
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

[ -d "$SITE" ] || { echo "FAIL: no docs/ folder under $ROOT"; exit 1; }

# Text files that get published, plus the README. OFL licence texts are scanned for words and dashes
# but not for URLs: the licence must ship unaltered and it names its own website.
find "$SITE" -type f \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.txt' -o -name '*.svg' -o -name '*.xml' -o -name '*.json' -o -name '*.md' -o -name '*.webmanifest' \) > "$TMP/text"
[ -f "$ROOT/README.md" ] && echo "$ROOT/README.md" >> "$TMP/text"
grep -v '/OFL-[^/]*\.txt$' "$TMP/text" | grep -v "^$ROOT/README.md$" > "$TMP/web"

report() { # $1 name, $2 hits file
  if [ -s "$2" ]; then
    echo "FAIL  $1"; sed "s#^$ROOT/##" "$2" | head -40 | sed 's/^/      /'
    n=$(wc -l < "$2" | tr -d ' '); [ "$n" -gt 40 ] && echo "      ... $n hits in all"
    FAILS=$((FAILS + 1))
  else
    echo "PASS  $1"
  fi
}

# 1. Placeholders (published files only; the README documents them by name)
: > "$TMP/hits"
while IFS= read -r f; do
  grep -nE '\[[A-Z][A-Z0-9_ -]*(:[^]]*)?\]|#download-pending' "$f" | sed "s#^#$f:#" >> "$TMP/hits"
done < "$TMP/web"
report "placeholders ([TOKEN], [TO CONFIRM...], #download-pending)" "$TMP/hits"

# 2. Banned words and phrases (case-insensitive), plus "HD" as a whole word (case-sensitive)
BANNED='remaster|definitive|abandonware|abandoned|bypasses no drm|copy protection circumvented|the cd check is not drm|no-cd|nocd|nothing is cracked|nothing here is cracked|100% legal|completely legal|legal gr[ae]y area|open[ -]source|clean-room|clean room|written from scratch|contains no ea (code|content)|no ea content|remake|only works with genuine|genuine discs|verifies ownership|does not read copy-protection|ea doesn.t care|ea allows this|no longer sold|donat(e|ion)|patreon|ko-fi|buymeacoffee|buy me a coffee|paypal|sponsor|tip jar|pixeltools|search for the iso|\.iso\b|torrent|two point|sega|frontier developments'
: > "$TMP/hits"
while IFS= read -r f; do
  grep -niE "$BANNED" "$f" | sed "s#^#$f:#" >> "$TMP/hits"
  grep -nE '(^|[^A-Za-z0-9])HD([^A-Za-z0-9]|$)' "$f" | sed "s#^#$f:#" >> "$TMP/hits"
done < "$TMP/text"
report "banned words and phrases" "$TMP/hits"

# 3. Em dashes (the character and the HTML entities)
EMDASH="$(printf '\342\200\224')"
: > "$TMP/hits"
while IFS= read -r f; do
  grep -nE "$EMDASH|&mdash;|&#8212;|&#x2014;" "$f" | sed "s#^#$f:#" >> "$TMP/hits"
done < "$TMP/text"
report "em dashes" "$TMP/hits"

# 4. External URLs. SVG/XML namespace declarations are not links and are ignored.
: > "$TMP/hits"
while IFS= read -r f; do
  sed -E 's#xmlns(:[A-Za-z]+)?="[^"]*"##g' "$f" \
    | grep -noE '(https?:)?//[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+[^"'"'"' <>)]*' \
    | grep -vE ":https://github\.com/(thrillhaven|ThemeParkWorldDecomp)(/|$|[?#])" \
    | grep -vF ":$SITE_ORIGIN" \
    | sed "s#^#$f:#" >> "$TMP/hits"
done < "$TMP/web"
report "external URLs (allowed: github.com/thrillhaven, github.com/ThemeParkWorldDecomp, $SITE_ORIGIN)" "$TMP/hits"

# 5. Game data, binaries and oversized files anywhere under docs/
find "$SITE" -type f \( -iname '*.iso' -o -iname '*.bin' -o -iname '*.cue' -o -iname '*.img' -o -iname '*.mdf' -o -iname '*.mds' \
  -o -iname '*.nrg' -o -iname '*.ccd' -o -iname '*.sub' -o -iname '*.chd' -o -iname '*.pbp' -o -iname '*.ecm' -o -iname '*.exe' -o -iname '*.dll' \
  -o -iname '*.msi' -o -iname '*.cab' -o -iname '*.wad' -o -iname '*.sam' -o -iname '*.sdt' -o -iname '*.bfmu' -o -iname '*.box' \
  -o -iname '*.appimage' -o -iname '*.dmg' -o -iname '*.zip' -o -iname '*.7z' -o -iname '*.rar' -o -iname 'launcher.ini' \) > "$TMP/hits"
find "$SITE" -type d \( -iname 'Theme Park Data' -o -iname 'tpw-gamedata' -o -iname 'packs' -o -iname 'saves' \) >> "$TMP/hits"
find "$SITE" -type f -size +"$((MAX_BYTES / 512))" >> "$TMP/hits"
report "game data, binaries, archives or files over $MAX_BYTES bytes" "$TMP/hits"

echo
if [ "$FAILS" -gt 0 ]; then echo "PREPUBLISH: FAIL ($FAILS check(s) failed). Do not publish."; exit 1; fi
echo "PREPUBLISH: PASS"
