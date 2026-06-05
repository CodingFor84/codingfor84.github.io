#!/bin/zsh
#
# pdf-find.sh
#
# Purpose:
#   Search for a string (or regex) inside the PDF and report exactly which
#   page(s) it appears on, plus a little context. This was done repeatedly with
#   manual loops or full-text greps during conversion.
#
#   Much more convenient and less error-prone than:
#     pdftotext -layout sdk83pguide.pdf - | grep -n "foo"
#   (which loses page boundaries) or writing ad-hoc python loops.
#
# Features:
#   - Searches page-by-page (accurate page reporting).
#   - Shows matching page number (1-based, PDF reader convention).
#   - Optional context lines.
#   - Case-insensitive by default (easy to make sensitive with -s).
#   - Can limit to page range.
#   - Works on the default project PDF or any other.
#
# Usage examples:
#   # Find all occurrences of a phrase, with 1 line of context
#   ./scripts/pdf-find.sh "Applications should never use this area" -C 1
#
#   # Case sensitive, pages 10-30 only
#   ./scripts/pdf-find.sh -s "Free RAM" -f 10 -l 30
#
#   # Just list the pages (no context) - useful for "where is Table 2.8?"
#   ./scripts/pdf-find.sh --pages-only "Table 2.8"
#
#   # Regex example (find figure references)
#   ./scripts/pdf-find.sh 'Fig\. 2\.[0-9]'
#
# Output format:
#   Page 17: ... surrounding text with match highlighted if terminal supports ...
#
# Notes:
#   - Uses pdftotext -layout per page for good context.
#   - For very large PDFs this is still fast (188 pages is tiny).
#   - If you need to search the *Markdown* version instead, use md-search.sh.
#
# See AGENTS.md for documentation of all conversion helper scripts.
#

set -euo pipefail

SCRIPT_NAME=$(basename "$0")
DEFAULT_PDF="source-material/others/sdk83pguide.pdf"
PDF="$DEFAULT_PDF"
PATTERN=""
START_PAGE=1
END_PAGE=""          # will be set to total pages if empty
CONTEXT=2
PAGES_ONLY=false
CASE_SENSITIVE=false

usage() {
  cat <<EOF
Usage: $SCRIPT_NAME [options] <pattern>

Search a PDF for a string/regex and report the page(s) it appears on.

Options:
  -f, --from PAGE     Start searching at this page (default 1)
  -l, --to PAGE       Stop searching at this page (default = last page)
  -C, --context N     Show N lines of context around each match (default 2)
  -p, --pdf FILE      PDF to search (default: $DEFAULT_PDF)
  --pages-only        Only output the page numbers (one per line)
  -s, --case-sensitive
                      Make search case-sensitive (default: insensitive)
  -h, --help          Show this help

Examples:
  $SCRIPT_NAME "Free RAM"
  $SCRIPT_NAME -C 3 "asm_Flag1_0"
  $SCRIPT_NAME --pages-only 'Fig\. 2\.'
  $SCRIPT_NAME -f 13 -l 20 "Hardware layer"
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -f|--from) START_PAGE="$2"; shift 2 ;;
    -l|--to)   END_PAGE="$2"; shift 2 ;;
    -C|--context) CONTEXT="$2"; shift 2 ;;
    -p|--pdf)  PDF="$2"; shift 2 ;;
    --pages-only) PAGES_ONLY=true; shift ;;
    -s|--case-sensitive) CASE_SENSITIVE=true; shift ;;
    -h|--help) usage; exit 0 ;;
    --) shift; break ;;
    -*)
      echo "Unknown option: $1" >&2; usage; exit 1 ;;
    *)
      if [[ -z "$PATTERN" ]]; then
        PATTERN="$1"
      else
        echo "Unexpected argument: $1" >&2; usage; exit 1
      fi
      shift
      ;;
  esac
done

if [[ -z "$PATTERN" ]]; then
  echo "Error: search pattern is required" >&2
  usage; exit 1
fi

if [[ ! -f "$PDF" ]]; then
  echo "Error: PDF not found: $PDF" >&2
  exit 1
fi

# Get total pages if end not specified
if [[ -z "$END_PAGE" ]]; then
  END_PAGE=$(pdfinfo "$PDF" | awk '/^Pages:/ {print $2}')
fi

GREP_OPTS=(-i)
if $CASE_SENSITIVE; then
  GREP_OPTS=()
fi

if ! $PAGES_ONLY; then
  echo "Searching '$PDF' (pages $START_PAGE-$END_PAGE) for: $PATTERN"
  echo "----------------------------------------"
fi

MATCHED_PAGES=()

for (( p=START_PAGE; p<=END_PAGE; p++ )); do
  # Extract just this page with layout (good for context + seeing structure)
  page_text=$(pdftotext -layout -f "$p" -l "$p" "$PDF" - 2>/dev/null || true)

  if echo "$page_text" | grep -q "${GREP_OPTS[@]}" "$PATTERN"; then
    MATCHED_PAGES+=("$p")

    if $PAGES_ONLY; then
      echo "$p"
      continue
    fi

    echo "=== Page $p ==="

    if (( CONTEXT > 0 )); then
      # Show context using grep -n -C (line numbers help see location on page)
      echo "$page_text" | grep -n -C "$CONTEXT" "${GREP_OPTS[@]}" --color=always "$PATTERN" || true
    else
      # Just the matching lines
      echo "$page_text" | grep -n "${GREP_OPTS[@]}" --color=always "$PATTERN" || true
    fi
    echo
  fi
done

if ! $PAGES_ONLY; then
  echo "----------------------------------------"
  if (( ${#MATCHED_PAGES[@]} > 0 )); then
    echo "Found on page(s): ${MATCHED_PAGES[*]}"
  else
    echo "No matches found."
  fi
fi
