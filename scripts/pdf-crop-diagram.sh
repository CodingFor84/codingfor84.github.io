#!/bin/zsh
#
# pdf-crop-diagram.sh
#
# Purpose:
#   Helper to crop a full-page PDF render (PNG) down to just the diagram/figure
#   area. Encapsulates the sips commands + sensible defaults that were tuned
#   during the first diagram extraction pass (Fig 2.1 and 2.5).
#
#   This removes the repetitive "remember the magic numbers for header/footer"
#   problem and makes the workflow:
#     1. ./scripts/pdf-render.sh 18
#     2. ./scripts/pdf-crop-diagram.sh .../page-018.png images/fig-2-5.png
#     3. Use the clean image in Markdown.
#
#   The defaults (OFFSET_TOP=160, OFFSET_LEFT=80, HEIGHT=1750, WIDTH=1520)
#   were chosen for 200 DPI renders of this particular PDF (1700x2200).
#   They work well for the central diagrams on those pages.
#
#   You can override any value on the command line for other figures.
#
# Usage:
#   ./scripts/pdf-crop-diagram.sh <input-png> <output-png>
#
#   # With custom crop (e.g. a different page or tighter crop)
#   ./scripts/pdf-crop-diagram.sh input.png output.png \
#       --top 140 --left 70 --height 1600 --width 1480
#
#   # Just use the defaults for "typical Ch2 diagram page"
#   ./scripts/pdf-crop-diagram.sh full-pages/fig-2-5-flash-rom-hires-018.png \
#       images/fig-2-5-flash-rom-structure.png
#
# Dependencies: macOS `sips` (built-in).
#
# After cropping you may want to downscale for web:
#   sips -Z 1400 output.png --out output.png
#
# See: images/README.md and AGENTS.md for the full recommended diagram workflow.
#

set -euo pipefail

SCRIPT_NAME=$(basename "$0")

if [[ $# -lt 2 ]]; then
  echo "Usage: $SCRIPT_NAME <input-png> <output-png> [options]"
  echo ""
  echo "Options (override the tuned defaults):"
  echo "  --top N       Top crop offset (default 160)"
  echo "  --left N      Left crop offset (default 80)"
  echo "  --height N    Target height (default 1750)"
  echo "  --width N     Target width  (default 1520)"
  exit 1
fi

INPUT="$1"
OUTPUT="$2"
shift 2

# Tuned defaults for 200dpi renders of sdk83pguide.pdf central diagrams
TOP=160
LEFT=80
HEIGHT=1750
WIDTH=1520

while [[ $# -gt 0 ]]; do
  case "$1" in
    --top)    TOP="$2"; shift 2 ;;
    --left)   LEFT="$2"; shift 2 ;;
    --height) HEIGHT="$2"; shift 2 ;;
    --width)  WIDTH="$2"; shift 2 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

if [[ ! -f "$INPUT" ]]; then
  echo "Input not found: $INPUT" >&2
  exit 1
fi

mkdir -p "$(dirname "$OUTPUT")"

echo "Cropping $INPUT -> $OUTPUT"
echo "  cropOffset $TOP $LEFT , target ${HEIGHT}x${WIDTH}"

sips --cropOffset "$TOP" "$LEFT" \
     --cropToHeightWidth "$HEIGHT" "$WIDTH" \
     "$INPUT" \
     --out "$OUTPUT"

echo "Done. New size:"
sips -g pixelWidth -g pixelHeight "$OUTPUT"
