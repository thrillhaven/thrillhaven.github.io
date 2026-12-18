#!/bin/sh
# Copy the approved release-art kit into this repo and make the web images.
# Local tool only. Needs: sips (macOS), cwebp, ffmpeg with libsvtav1. No network.
#
#   sh scripts/import-kit.sh [path-to-kit]
#
# Default kit path: ~/dev/.evidence/tpw-port/release-assets-v2-2026-12-18
# Writes:
#   kit/          our own copy of the kit deliverables we use, plus NOTES and licences (not published)
#   docs/assets/  web images, fonts and their licences (published)
set -eu

KIT="${1:-$HOME/dev/.evidence/tpw-port/release-assets-v2-2026-12-18}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
IMG="$ROOT/docs/assets/img"
FONTS="$ROOT/docs/assets/fonts"
OWN="$ROOT/kit"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

[ -d "$KIT/source/plates" ] || { echo "kit not found: $KIT" >&2; exit 1; }
mkdir -p "$IMG" "$FONTS" "$OWN/plates" "$OWN/cards" "$OWN/source"

# 1. Our own copy of the kit (masters as high-quality JPEG to keep the repo small)
cp "$KIT/NOTES.md" "$OWN/NOTES.md"
cp "$KIT/social-1280x640.jpg" "$KIT/social-1280x640.png" "$KIT/header-1600x800.png" "$OWN/"
cp "$KIT"/cards/*.png "$OWN/cards/"
mkdir -p "$OWN/buttons" "$OWN/dividers"
cp "$KIT"/buttons/*.png "$OWN/buttons/"; cp "$KIT"/dividers/*.png "$OWN/dividers/"
cp -R "$KIT/source/simple-icons" "$OWN/source/"
cp "$KIT/source/fonts/"OFL-*.txt "$OWN/source/"
for p in hero strip dusk lift plaza wheel; do
  sips -s format jpeg -s formatOptions 92 "$KIT/source/plates/$p.png" --out "$OWN/plates/$p.jpg" >/dev/null
done

# helpers: $1 source, $2 output base, $3 width, $4 extra ffmpeg filter (optional)
avif() { ffmpeg -loglevel error -y -i "$1" -vf "scale=$3:-2${4:+,$4},format=yuv420p" -c:v libsvtav1 -crf "${AVIF_CRF:-34}" -preset 6 -frames:v 1 "$2.avif"; }
jpgw() { # JPEG + WebP at width $3, via a filtered PNG so all three formats match
  ffmpeg -loglevel error -y -i "$1" -vf "scale=$3:-2${4:+,$4}" -frames:v 1 "$TMP/w.png"
  sips -s format jpeg -s formatOptions "${JPG_Q:-78}" "$TMP/w.png" --out "$2.jpg" >/dev/null
  cwebp -quiet -q "${WEBP_Q:-76}" "$TMP/w.png" -o "$2.webp"
}
plate() { avif "$@"; jpgw "$@"; }

P="$KIT/source/plates"
# Hero: full bleed, three widths
for w in 960 1600 2560; do plate "$P/hero.png" "$IMG/hero-$w" $w; done
# Bands behind live text: pre-blurred so the browser does no filter work
plate "$P/strip.png" "$IMG/band-strip" 1600 "gblur=sigma=5"
plate "$P/dusk.png"  "$IMG/band-dusk"  1600 "gblur=sigma=4"
# Page headers
for p in lift plaza wheel; do for w in 960 1600; do plate "$P/$p.png" "$IMG/$p-$w" $w; done; done

# Cards keep their transparent rounded corners: WebP (alpha) at 800 and 1600 wide, plus an 800 PNG fallback.
# Touch, frame rate and controller use the Steam Deck drawing from kit/source/devices.py via kit/source/card-deck.html (rendered at 2x into
# DECK_CARDS); the renderer card comes from the kit's own @2x render.
DECK_CARDS="${DECK_CARDS:-$HOME/dev/.evidence/tpw-port/site-devices-2026-12-18/device-cards}"
for c in touch framerate controller renderer; do
  src="$DECK_CARDS/card-$c-1600x800.png"
  [ -f "$src" ] || src="$KIT/cards/card-$c-1600x800@2x.png"
  cwebp -quiet -q 82 -alpha_q 90 -m 6 "$src" -o "$IMG/card-$c-1600.webp"
  cwebp -quiet -q 80 -alpha_q 90 -m 6 -resize 800 400 "$src" -o "$IMG/card-$c.webp"
  sips -Z 800 "$src" --out "$IMG/card-$c.png" >/dev/null
done

# Social preview (1280x640, opaque)
cp "$KIT/social-1280x640.jpg" "$IMG/social-1280x640.jpg"

# Fonts (OFL 1.1; the licence travels with them)
cp "$KIT/source/fonts/bricolage-grotesque-latin-opsz-normal.woff2" "$FONTS/bricolage-grotesque-var.woff2"
for w in 400 500 600; do cp "$KIT/source/fonts/inter-latin-$w-normal.woff2" "$FONTS/inter-$w.woff2"; done
cp "$KIT/source/fonts/OFL-BricolageGrotesque.txt" "$KIT/source/fonts/OFL-Inter.txt" "$FONTS/"

echo "kit imported from $KIT"
du -sh "$IMG" "$OWN"
