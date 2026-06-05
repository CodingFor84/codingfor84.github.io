#!/bin/zsh
#
# md-search.sh
#
# Purpose:
#   Fast, nice search across the generated Markdown files (especially the
#   dev-guide conversion work). Replaces typing long `rg` or `grep -r` commands
#   every time you want to find something you previously converted or a phrase
#   that needs fixing.
#
#   Defaults to the most relevant tree for this project (the SDK83P dev-guide
#   content) but can search anywhere.
#
# Why a wrapper?
#   - Sensible defaults (dev-guide dir, good context, type filters, color).
#   - Consistent with the PDF search script (pdf-find.sh).
#   - Easy to extend (e.g. --devguide, --all, ignore certain frontmatter, etc.).
#   - Can be called from other scripts later.
#
# Usage examples:
#   # Basic search in the dev-guide area (default)
#   ./scripts/md-search.sh "Free RAM"
#
#   # With context, in a specific file or subtree
#   ./scripts/md-search.sh -C 3 "Table 2.1" content/ti-84-asm/dev-guide/ti-83-plus-specific-information/
#
#   # Case sensitive, only in .md files under content/
#   ./scripts/md-search.sh -s "architecture" content/
#
#   # Search the whole repo but exclude node_modules, etc. (rg is smart)
#   ./scripts/md-search.sh --root . "TODO"
#
#   # List only the files that contain the string (like git grep -l)
#   ./scripts/md-search.sh -l "Fig\. 2\."
#
# Notes:
#   - Uses ripgrep (rg) which is already installed and fast + has great defaults.
#   - Respects .gitignore by default.
#   - For searching the original PDF instead, use pdf-find.sh.
#
# See AGENTS.md "Terminal Tools / Scripts for PDF-to-MD Conversion"
#

set -euo pipefail

SCRIPT_NAME=$(basename "$0")
DEFAULT_ROOT="content/ti-84-asm/dev-guide"
ROOT="$DEFAULT_ROOT"
PATTERN=""
CONTEXT=2
CASE_SENSITIVE=false
FILES_WITH_MATCHES=false   # -l / --files-with-matches

usage() {
  cat <<EOF
Usage: $SCRIPT_NAME [options] <pattern>

Search Markdown (and nearby) files for a string/regex.

Options:
  -C, --context N     Lines of context (default 2)
  -r, --root DIR      Root directory to search (default: $DEFAULT_ROOT)
  -s, --case-sensitive
                      Case sensitive search (default: insensitive)
  -l, --files-with-matches
                      Only list filenames that contain matches (no content)
  -h, --help          Show this help

Examples:
  $SCRIPT_NAME "System RAM"
  $SCRIPT_NAME -C 4 "asm_Flag1"
  $SCRIPT_NAME -l "Table 2.8"
  $SCRIPT_NAME -r content/ "User RAM and Variable Structures"
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -C|--context) CONTEXT="$2"; shift 2 ;;
    -r|--root)    ROOT="$2"; shift 2 ;;
    -s|--case-sensitive) CASE_SENSITIVE=true; shift ;;
    -l|--files-with-matches) FILES_WITH_MATCHES=true; shift ;;
    -h|--help) usage; exit 0 ;;
    --) shift; break ;;
    -*)
      echo "Unknown option: $1" >&2; usage; exit 1 ;;
    *)
      if [[ -z "$PATTERN" ]]; then
        PATTERN="$1"
      else
        echo "Too many patterns" >&2; usage; exit 1
      fi
      shift
      ;;
  esac
done

if [[ -z "$PATTERN" ]]; then
  echo "Error: search pattern required" >&2
  usage; exit 1
fi

if [[ ! -d "$ROOT" && "$ROOT" != "." ]]; then
  echo "Warning: root '$ROOT' does not exist, searching from current dir instead" >&2
  ROOT="."
fi

RG_OPTS=(--color=always --heading --line-number)

if (( CONTEXT > 0 )); then
  RG_OPTS+=(--context "$CONTEXT")
fi

if $CASE_SENSITIVE; then
  RG_OPTS+=(--case-sensitive)
else
  RG_OPTS+=(--ignore-case)
fi

if $FILES_WITH_MATCHES; then
  RG_OPTS+=(--files-with-matches)
fi

# Only search markdown by default, but still allow other text files if user
# searches a broader root. rg is smart about binary etc.
RG_OPTS+=(--type-add 'md:*.md' --type md)

echo "Searching in: $ROOT"
echo "Pattern: $PATTERN"
echo "----------------------------------------"

rg "${RG_OPTS[@]}" "$PATTERN" "$ROOT" || true

echo "----------------------------------------"
