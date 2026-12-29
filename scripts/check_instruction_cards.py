#!/usr/bin/env python3
"""Validate Z80 instruction reference card Markdown files.

Checks YAML frontmatter, PDF/printed page offset (printed = pdf - 14),
required section headings, 8-bit opcode bit-pattern table column counts
(supporting markdown-it-multimd-table colspans like `|||` and `||||||||`),
prohibited `^^` rowspan syntax, double blank lines between consecutive
Markdown tables, and optional index.md link parity.

Usage:
  python3 scripts/check_instruction_cards.py source-material/verbatim-extracts/z80_cpu_user_manual/instructions/
  python3 scripts/check_instruction_cards.py --check-index source-material/verbatim-extracts/z80_cpu_user_manual/instructions/
  python3 scripts/check_instruction_cards.py path/to/ld-r-n.md path/to/ld-r-ix-d.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

REQUIRED_FRONTMATTER = (
    "source",
    "pdfPages",
    "printedPages",
    "section",
    "group",
    "pageCoverage",
)

EXPECTED_SOURCE = "z80_cpu_user_manual.pdf"
PAGE_OFFSET = 14


def parse_frontmatter(text: str) -> tuple[dict | None, str, list[str]]:
    errors: list[str] = []
    if not text.startswith("---\n"):
        return None, text, ["Missing YAML frontmatter opening '---'"]
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        return None, text, ["Missing YAML frontmatter closing '---'"]
    raw_yaml = text[4:end_idx]
    body = text[end_idx + 5 :]

    if yaml is not None:
        try:
            data = yaml.safe_load(raw_yaml)
            if not isinstance(data, dict):
                return None, body, ["Frontmatter did not parse to a YAML mapping"]
            return data, body, errors
        except Exception as exc:
            return None, body, [f"Invalid YAML frontmatter: {exc}"]

    # Fallback lightweight parser if PyYAML is unavailable
    data = {}
    for line in raw_yaml.splitlines():
        if not line.strip() or line.lstrip().startswith("-") or line.lstrip().startswith("#"):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data, body, errors


def parse_page_range(val: object) -> tuple[int, int] | None:
    s = str(val).strip()
    m = re.fullmatch(r"(\d+)(?:\s*[-–]\s*(\d+))?", s)
    if not m:
        return None
    start = int(m.group(1))
    end = int(m.group(2)) if m.group(2) else start
    return start, end


def count_multimd_columns(row_line: str) -> int:
    """Count total columns in a markdown-it-multimd-table row, honoring || colspans."""
    s = row_line.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return -1
    # Strip outer leading/trailing pipe. Trailing consecutive pipes (e.g., `| *d* |||||||| |`
    # or `| *r* |||`) represent colspan merges: k consecutive pipes between cells (or before
    # the final cell boundary) add (k - 1) extra spanned columns.
    inner = s[1:-1]
    # Split on runs of one or more '|' while keeping the runs
    parts = re.split(r"(\|+)", inner)
    # Count cells: each content slot is 1 column, plus (len(pipe_run) - 1) for each run
    # Example: `0 | 1 | *r* ||| *r′* |||` -> inner ends with `||` (outer `|` stripped!)
    # Let's count directly from the full line with outer pipes intact instead.
    runs = re.findall(r"\|+", s)
    if len(runs) < 2:
        return -1
    # In a normal row `| a | b | c |`, there are N+1 single-pipe runs -> N columns.
    # For multimd-table colspans:
    # `| 0 | 1 | *r* ||| *r′* |||` -> runs are `|`, `|`, `|`, `|||`, `|||`
    #   Normal cells = len(runs) - 1 = 4 cells (`0`, `1`, `*r*`, `*r′*`)
    #   Extra spanned columns from internal/trailing runs = sum(len(r) - 1 for r in runs[1:])
    #   Total = 4 + (3-1) + (3-1) = 4 + 2 + 2 = 8!
    # Check `| *d* |||||||| |` (9-col table with empty Hex col):
    #   runs are `|`, `||||||||`, `|`
    #   Normal cells = 3 - 1 = 2 (`*d*`, empty Hex cell)
    #   Extra spanned columns = (8-1) + (1-1) = 7
    #   Total = 2 + 7 = 9!
    # Check `| 0 | 1 | *r* ||| 1 | 1 | 0 | |` (9-col table):
    #   runs are `|`, `|`, `|`, `|||`, `|`, `|`, `|`, `|` (8 runs)
    #   Normal cells = 7; extra = 2; Total = 9!
    normal_cells = len(runs) - 1
    extra_spans = sum(len(r) - 1 for r in runs[1:])
    return normal_cells + extra_spans


def check_file(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    text = path.read_text(encoding="utf-8")
    fm, body, fm_errors = parse_frontmatter(text)
    errors.extend(fm_errors)

    if fm is not None:
        for key in REQUIRED_FRONTMATTER:
            if key not in fm or fm[key] is None or str(fm[key]).strip() == "":
                errors.append(f"Missing or empty frontmatter key: '{key}'")
        if fm.get("source") != EXPECTED_SOURCE:
            errors.append(f"Frontmatter 'source' is {fm.get('source')!r}, expected {EXPECTED_SOURCE!r}")

        pdf_range = parse_page_range(fm.get("pdfPages", ""))
        printed_range = parse_page_range(fm.get("printedPages", ""))
        if pdf_range is None:
            errors.append(f"Unparseable pdfPages: {fm.get('pdfPages')!r}")
        if printed_range is None:
            errors.append(f"Unparseable printedPages: {fm.get('printedPages')!r}")
        if pdf_range and printed_range:
            if (pdf_range[0] - PAGE_OFFSET, pdf_range[1] - PAGE_OFFSET) != printed_range:
                errors.append(
                    f"Page offset mismatch: pdfPages={fm.get('pdfPages')} vs printedPages={fm.get('printedPages')} (expected printed = pdf - {PAGE_OFFSET})"
                )

    lines = body.splitlines()

    # Check headings
    h1s = [l[2:].strip() for l in lines if l.startswith("# ") and not l.startswith("## ")]
    h2s = [l[3:].strip() for l in lines if l.startswith("## ") and not l.startswith("### ")]
    if len(h1s) != 1:
        errors.append(f"Expected exactly 1 H1 heading, found {len(h1s)}: {h1s}")
    elif fm and fm.get("section") and h1s[0] != str(fm["section"]).strip():
        warnings.append(f"H1 {h1s[0]!r} differs from frontmatter section {fm['section']!r}")

    for req_h2 in ("Operation", "Op Code", "Description", "Condition Bits Affected"):
        if req_h2 not in h2s:
            errors.append(f"Missing required H2 heading: '## {req_h2}'")
    if "Operands" not in h2s and "Operand" not in h2s:
        warnings.append("Optional H2 heading absent (verify against PDF): '## Operands' / '## Operand'")
    if "Example" not in h2s:
        warnings.append("Optional H2 heading absent (verify against PDF): '## Example'")

    # Check prohibited ^^ rowspan syntax
    for idx, line in enumerate(lines, start=1):
        if "^^" in line and "|" in line:
            errors.append(f"Body line {idx}: prohibited '^^' rowspan syntax (rowspan is disabled in VitePress)")

    # Check consecutive Markdown tables spacing (need 2 blank lines between tables)
    in_table = False
    blank_since_table = 0
    saw_table_before = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        is_table_row = stripped.startswith("|") and stripped.endswith("|")
        if is_table_row:
            if not in_table and saw_table_before and blank_since_table == 1:
                errors.append(
                    f"Body line {idx}: only 1 blank line between consecutive Markdown tables (need 2 blank lines so VitePress doesn't merge them)"
                )
            in_table = True
            saw_table_before = True
            blank_since_table = 0
        elif stripped == "":
            if in_table:
                in_table = False
                blank_since_table = 1
            elif saw_table_before and blank_since_table > 0:
                blank_since_table += 1
        else:
            in_table = False
            saw_table_before = False
            blank_since_table = 0

    # Validate 8-bit opcode bit-pattern tables
    bit_table_count = 0
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if re.fullmatch(r"\|\s*7\s*\|\s*6\s*\|\s*5\s*\|\s*4\s*\|\s*3\s*\|\s*2\s*\|\s*1\s*\|\s*0\s*\|(?:\s*Hex\s*\|)?", stripped):
            bit_table_count += 1
            expected_cols = 9 if "Hex" in stripped else 8
            # Expect separator row next
            if i + 1 >= len(lines) or not lines[i + 1].strip().startswith("|"):
                errors.append(f"Body line {i+1}: bit-pattern table missing separator row")
                i += 1
                continue
            sep_cols = count_multimd_columns(lines[i + 1])
            if sep_cols != expected_cols:
                errors.append(
                    f"Body line {i+2}: bit-pattern separator has {sep_cols} columns, expected {expected_cols}"
                )
            j = i + 2
            row_count = 0
            while j < len(lines) and lines[j].strip().startswith("|") and lines[j].strip().endswith("|"):
                cols = count_multimd_columns(lines[j])
                if cols != expected_cols:
                    errors.append(
                        f"Body line {j+1}: bit-pattern row has {cols} columns, expected {expected_cols}: {lines[j].strip()}"
                    )
                row_count += 1
                j += 1
            if row_count == 0:
                errors.append(f"Body line {i+1}: bit-pattern table has no data rows")
            i = j
        else:
            i += 1

    if bit_table_count == 0:
        warnings.append("No 8-bit opcode bit-pattern table found (verify against PDF)")

    return errors, warnings


def check_index(dir_path: Path) -> list[str]:
    errors: list[str] = []
    index_path = dir_path / "index.md"
    if not index_path.exists():
        return [f"Missing index file: {index_path}"]
    text = index_path.read_text(encoding="utf-8")
    linked = set(re.findall(r"\[[^\]]+\]\(([a-z0-9][a-z0-9._-]*\.md)\)", text))
    on_disk = {p.name for p in dir_path.glob("*.md") if p.name != "index.md"}

    for missing in sorted(linked - on_disk):
        errors.append(f"index.md links to missing file: {missing}")
    for unlinked in sorted(on_disk - linked):
        errors.append(f"Instruction file on disk is not linked in index.md: {unlinked}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Z80 instruction reference card Markdown files.")
    parser.add_argument("paths", nargs="+", help="Markdown file(s) or instructions/ directory to check")
    parser.add_argument("--check-index", action="store_true", help="Also verify instructions/index.md link parity")
    args = parser.parse_args()

    files: list[Path] = []
    dirs: list[Path] = []
    for raw in args.paths:
        p = Path(raw)
        if p.is_dir():
            dirs.append(p)
            files.extend(sorted(f for f in p.glob("*.md") if f.name != "index.md"))
        elif p.is_file():
            files.append(p)
        else:
            print(f"ERROR: path not found: {p}", file=sys.stderr)
            return 2

    total_errors = 0
    total_warnings = 0
    for f in files:
        errs, warns = check_file(f)
        status = "FAIL" if errs else ("WARN" if warns else "PASS")
        print(f"[{status}] {f}")
        for e in errs:
            print(f"  ERROR: {e}")
        for w in warns:
            print(f"  WARN:  {w}")
        total_errors += len(errs)
        total_warnings += len(warns)

    if args.check_index:
        for d in dirs:
            idx_errs = check_index(d)
            if idx_errs:
                print(f"[FAIL] {d / 'index.md'}")
                for e in idx_errs:
                    print(f"  ERROR: {e}")
                total_errors += len(idx_errs)
            else:
                print(f"[PASS] {d / 'index.md'} ({len(list(d.glob('*.md'))) - 1} cards linked)")

    print(f"\nChecked {len(files)} card(s): {total_errors} error(s), {total_warnings} warning(s).")
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
