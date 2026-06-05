#!/bin/zsh
#
# pdf-render.sh
#
# Purpose:
#   Convenient wrapper around pdftoppm to render specific PDF page(s) as
#   high-resolution PNG(s). This was run constantly while debugging layout,
#   finding figures, and especially when extracting clean diagram images.
#
#   Saves you from remembering the exact flags (-png -r 200, output naming, etc.)
#   and provides good defaults for this project (output goes into the images/
#   area used by the dev-guide).
#
# Typical use during conversion:
#   1. Render the page that contains a diagram you want to embed.
#   2. Then use sips (or the future crop helper) to trim it to just the figure.
#   3. Or use the full-page render as a reference while writing MD.
#
# Usage examples:
#   # Render page 13 (architecture pyramid) at 200 DPI
#   ./scripts/pdf-render.sh 13
#
#   # Render a range, custom output dir
#   ./scripts/pdf-render.sh 16 18 -o /tmp/pdf-pages
#
#   # Higher quality for a tricky diagram
#   ./scripts/pdf-render.sh 18 --dpi 300
#
#   # Custom PDF
#   ./scripts/pdf-render.sh 5 -p source-material/others/other.pdf
#
# Output naming (from pdftoppm):
#   <prefix>-<padded-page>.png   e.g. fig-2-1-architecture-hires-013.png
#
# Notes:
#   - Pages are PDF reader 1-based numbers.
#   - Creates the output directory if needed.
#   - After rendering, you will often want to crop (see images/README.md and
#     the cropping notes in AGENTS.md).
#
# See also: pdf-extract.sh, pdf-find.sh, and the images/ README.
#

set -euo pipefail

SCRIPT_NAME=$(basename "$0")
DEFAULT_PDF="source-material/others/sdk83pguide.pdf"
DEFAULT_OUTDIR="content/ti-84-asm/dev-guide/images/full-pages"
PDF="$DEFAULT_PDF"
OUTDIR="$DEFAULT_OUTDIR"
DPI=200
PREFIX="page"
START=""
END=""

usage() {
  cat <<EOF
Usage: $SCRIPT_NAME [options] <start-page> [<end-page>]

Render PDF page(s) to PNG using pdftoppm.

Options:
  -f, --from PAGE     Start page
  -l, --to PAGE       End page (default = start)
  -p, --pdf FILE      PDF file (default: $DEFAULT_PDF)
  -o, --outdir DIR    Output directory (default: $DEFAULT_OUTDIR)
  -d, --dpi DPI       Resolution (default: 200)
  -x, --prefix STR    Filename prefix (default: "page")
  -h, --help          This help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -f|--from) START="$2"; shift 2 ;;
    -l|--to)   END="$2"; shift 2 ;;
    -p|--pdf)  PDF="$2"; shift 2 ;;
    -o|--outdir) OUTDIR="$2"; shift 2 ;;
    -d|--dpi)  DPI="$2"; shift 2 ;;
    -x|--prefix) PREFIX="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    --) shift; break ;;
    -* ) echo "Unknown option $1"; usage; exit 1 ;;
    *)
      if [[ -z "$START" ]]; then
        START="$1"
      elif [[ -z "$END" ]]; then
        END="$1"
      else
        echo "Too many args"; usage; exit 1
      fi
      shift ;;
  esac
done

if [[ -z "$START" ]]; then
  echo "start page required" >&2; usage; exit 1
fi
if [[ -z "$END" ]]; then END="$START"; fi

if [[ ! -f "$PDF" ]]; then
  echo "PDF not found: $PDF" >&2; exit 1
fi

mkdir -p "$OUTDIR"

echo "Rendering pages $START-$END from $PDF @ ${DPI}dpi -> $OUTDIR/"

pdftoppm -png -f "$START" -l "$END" -r "$DPI" \
  "$PDF" \
  "$OUTDIR/$PREFIX"

echo "Done. Files:"
ls -1 "$OUTDIR"/${PREFIX}*.png 2>/dev/null | tail -5 || true
