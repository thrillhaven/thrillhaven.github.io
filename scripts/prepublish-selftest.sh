#!/bin/sh
# Positive and negative controls for prepublish-check.sh. Works on temporary copies only.
#   A. a copy with one planted problem per check: every check must FAIL
#   B. a copy with every placeholder filled by a stand-in value: the check must PASS
#      (shows a clean site can pass, so a FAIL on the real tree means something)
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHECK="$ROOT/scripts/prepublish-check.sh"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
STATUS=0

echo "== A. planted problems (expect FAIL on all five checks)"
mkdir -p "$T/a"; cp -R "$ROOT/docs" "$ROOT/README.md" "$T/a/"
EMDASH="$(printf '\342\200\224')"
printf '<p>The remastered park%s now in HD. See https://example.com/x</p>\n' "$EMDASH" >> "$T/a/docs/faq.html"
: > "$T/a/docs/assets/disc.iso"
out="$(sh "$CHECK" --root "$T/a")"; echo "$out"
for name in "placeholders" "banned words" "em dashes" "external URLs" "game data"; do
  if echo "$out" | grep -q "^FAIL  $name"; then echo "ok    caught: $name"; else echo "MISS  not caught: $name"; STATUS=1; fi
done
echo "$out" | grep -q 'remastered' || { echo "MISS  planted word not listed"; STATUS=1; }

echo
echo "== B. placeholders filled with stand-ins (expect PASS)"
mkdir -p "$T/b"; cp -R "$ROOT/docs" "$ROOT/README.md" "$T/b/"
find "$T/b/docs" -name '*.html' | while IFS= read -r f; do
  sed -E -e 's#\[SITE-URL\]#https://thrillhaven.github.io#g' \
         -e 's#\[SOURCE-REPO-URL\]#https://github.com/thrillhaven/thrillhaven#g' \
         -e 's#\[ISSUES-URL\]#https://github.com/thrillhaven/thrillhaven/issues#g' \
         -e 's#\#download-pending#https://github.com/thrillhaven/thrillhaven/releases/latest#g' \
         -e 's#\[CONTACT-ADDRESS\]#rights at stand-in#g' \
         -e 's#\[VERSION\]#v0.0.0#g' -e 's#\[APPIMAGE-FILENAME\]#Thrillhaven.AppImage#g' \
         -e 's#<span class="pending">\[[^]]*\]</span>##g' \
         -e 's#\[(PLAYSTATION|PS2|SIMCOASTER)[^]]*\]#stand-in#g' \
         "$f" > "$f.tmp" && mv "$f.tmp" "$f"
done
out="$(sh "$CHECK" --root "$T/b")"; echo "$out"
echo "$out" | grep -q '^PREPUBLISH: PASS' && echo "ok    clean copy passes" || { echo "MISS  clean copy did not pass"; STATUS=1; }

echo
[ "$STATUS" -eq 0 ] && echo "SELFTEST: PASS" || echo "SELFTEST: FAIL"
exit "$STATUS"
