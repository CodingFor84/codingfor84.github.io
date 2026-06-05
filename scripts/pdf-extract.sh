#!/bin/zsh
#
# pdf-extract.sh
#
# Purpose:
#   Extract text (or structured/formatted content) from specific page ranges of
#   the SDK83P guide PDF (or any PDF). This replaces repetitive pdftotext/pdftothtml
#   one-liners used during conversion work.
#
#   Two main modes (as requested):
#   - "Text only" with good layout/indent preservation (for prose, lists, code).
#   - "Formatted" output that captures available styling info (bold/italic via
#     font names or tags, monospace, positioning/indenting, structure).
#
# Dependencies (assumed present via poppler-utils / brew install poppler):
#   pdftotext, pdftohtml, pdftocairo, pdfinfo
#
# Usage examples:
#   # Text with layout (recommended for most MD conversion work), pages 13-13
#   ./scripts/pdf-extract.sh 13
#
#   # Range, layout mode (default)
#   ./scripts/pdf-extract.sh -f 16 -l 18
#
#   # Formatted/structured (XML with font + position info - good for detecting
#   # bold/italic/monospace and exact layout)
#   ./scripts/pdf-extract.sh --mode xml 13 13 > page-13-structured.xml
#
#   # SVG (vector accurate visual formatting - excellent for seeing exact
#   # diagram + text styling when you need the rendered look without full page PNG)
#   ./scripts/pdf-extract.sh --mode svg 18 > fig-2-5.svg
#
#   # Custom PDF + output file
#   ./scripts/pdf-extract.sh -p /path/to/other.pdf -o out.txt 5 7
#
#   # Help
#   ./scripts/pdf-extract.sh --help
#
# Notes / quirks ironed out:
#   - Pages are 1-based (PDF reader page numbers, matching what `pdftotext -f/-l` uses).
#   - Default PDF is the project one; override with -p.
#   - For "sections", just use page ranges (or enhance later with TOC lookup).
#   - Output to stdout by default so you can pipe | less, > file, etc.
#   - Layout mode uses -layout (preserves columns, indents, spacing better than raw).
#   - Formatted modes use poppler's structured exporters.
#
# See also: AGENTS.md "Terminal Tools / Scripts for PDF-to-MD Conversion"
#

set -euo pipefail

SCRIPT_NAME=$(basename "$0")
DEFAULT_PDF="source-material/others/sdk83pguide.pdf"
PDF="$DEFAULT_PDF"
MODE="layout"   # layout | raw | xml | svg | html
START_PAGE=""
END_PAGE=""
OUTPUT=""       # if empty -> stdout

usage() {
  cat <<EOF
Usage: $SCRIPT_NAME [options] <start-page> [<end-page>]

Extract content from specific PDF page(s).

Options:
  -f, --from PAGE     Starting page (1-based)
  -l, --to PAGE       Ending page (defaults to --from)
  -m, --mode MODE     Extraction mode:
                        layout  (default) - text + layout/indent (pdftotext -layout)
                        raw     - raw text order (pdftotext -raw)
                        xml     - structured XML with fonts/positions (pdftohtml -xml)
                        svg     - vector SVG (pdftocairo -svg) - best visual formatting
                        html    - HTML (pdftohtml -c -stdout)
  -p, --pdf FILE      Path to PDF (default: $DEFAULT_PDF)
  -o, --output FILE   Write to FILE instead of stdout
  -h, --help          Show this help

Examples:
  $SCRIPT_NAME 13
  $SCRIPT_NAME -f 16 -l 18 --mode xml
  $SCRIPT_NAME --mode svg 18 18 -o images/fig-2-5.svg
EOF
}

# Parse args
while [[ $# -gt 0 ]]; do
  case "$1" in
    -f|--from) START_PAGE="$2"; shift 2 ;;
    -l|--to)   END_PAGE="$2"; shift 2 ;;
    -m|--mode) MODE="$2"; shift 2 ;;
    -p|--pdf)  PDF="$2"; shift 2 ;;
    -o|--output) OUTPUT="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    --) shift; break ;;
    -*)
      echo "Unknown option: $1" >&2
      usage; exit 1
      ;;
    *)
      # Positional: first is start, optional second is end
      if [[ -z "$START_PAGE" ]]; then
        START_PAGE="$1"
      elif [[ -z "$END_PAGE" ]]; then
        END_PAGE="$1"
      else
        echo "Too many positional arguments" >&2
        usage; exit 1
      fi
      shift
      ;;
  esac
done

if [[ -z "$START_PAGE" ]]; then
  echo "Error: start page is required" >&2
  usage; exit 1
fi

if [[ -z "$END_PAGE" ]]; then
  END_PAGE="$START_PAGE"
fi

if [[ ! -f "$PDF" ]]; then
  echo "Error: PDF not found: $PDF" >&2
  exit 1
fi

# Build the extraction command
CMD=()
case "$MODE" in
  layout)
    CMD=(pdftotext -layout -f "$START_PAGE" -l "$END_PAGE" "$PDF" -)
    ;;
  raw)
    CMD=(pdftotext -raw -f "$START_PAGE" -l "$END_PAGE" "$PDF" -)
    ;;
  xml)
    # pdftohtml -xml gives structured output with <page>, <text font=...>, positions, etc.
    # Useful to detect bold/italic (via font name), monospace, exact indents/columns.
    CMD=(pdftohtml -xml -f "$START_PAGE" -l "$END_PAGE" "$PDF" -)
    ;;
  svg)
    # Vector-accurate representation. Best for "what it actually looks like"
    # (formatting, spacing, diagrams). Can be viewed in browser or edited.
    CMD=(pdftocairo -svg -f "$START_PAGE" -l "$END_PAGE" "$PDF" -)
    ;;
  html)
    CMD=(pdftohtml -c -stdout -f "$START_PAGE" -l "$END_PAGE" "$PDF")
    ;;
  *)
    echo "Error: unknown mode '$MODE'" >&2
    usage; exit 1
    ;;
esac

# Execute, optionally redirecting
if [[ -n "$OUTPUT" ]]; then
  # Ensure parent dir exists
  mkdir -p "$(dirname "$OUTPUT")"
  "${CMD[@]}" > "$OUTPUT"
  echo "Wrote $OUTPUT (pages $START_PAGE-$END_PAGE, mode=$MODE)" >&2
else
  "${CMD[@]}"
fi
