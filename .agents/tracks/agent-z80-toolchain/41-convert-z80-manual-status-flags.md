# 41 - Convert Z80 CPU User Manual: Assembly Language & Status Indicator Flags (PDF 79–84)

Status: resolved
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert `Z80 Assembly Language`, `Z80 Status Indicator Flags`, and the `Z80 Instruction Description` intro of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 79–84, printed pages 65–70) into high-quality verbatim Markdown at `source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md`.
- **Table Quality Focus (CEO Priority)**: These pages contain **Tables 21–23** (Flag Register / Status Indicator Flags summary and related tables). Visually inspect every page PNG (`pdftoppm -png -r 150`), use `dump_table_grid.py` + `pdftohtml -xml` for cell geometry, merge any multi-page `(Continued)` tables seamlessly into single continuous Markdown tables, and use `markdown-it-multimd-table` (`||` column-span syntax — do NOT use `^^` rowspan syntax because `content/.vitepress/config.ts` does not enable `rowspan: true`) per `.agents/instructions/pdf-conversion.md`.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full.
  2. Extract PDF 79–84 into `/tmp/z80-t41/` using `pdftotext -layout`, `pdftohtml -xml -i`, `dump_table_grid.py`, and `pdftoppm -png -r 150`.
  3. Visually inspect every page PNG (`79..84`) via `view_file` to verify every table cell, flag symbol, footnote, active-low `[SIGNAL]{.overline}` overbar, and any figure(s).
  4. If any vector figure appears on PDF 79–84, crop it via `crop_figure.py --bbox` into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-<N>.svg` (tight diagram-only viewBox, white background, zero `<image>` / Zilog logo JPEG), with Markdown caption directly below (`Figure N. Title {.caption}`).
  5. Write `source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md` with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "79-84"`, `printedPages: "65-70"`, `section`, `pageCoverage`, `possibleTypos`). Preserve all source PDF typos verbatim and log them in `possibleTypos`.
  6. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md` and confirm `PASS`.
  7. Do **NOT** edit `settings.md` in this parallel branch (the Overseer will consolidate `settings.md` rows cleanly after merging) — instead list any new `Known oddities` in Ticket 41 `## Changes made`.
  8. Keep `/tmp/z80-t41/` outside the git repo (do NOT run `rm -rf`, which triggers a UI confirmation card).

## Acceptance Criteria

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md` covers PDF 79–84 verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [x] Tables 21–23 (and any other tables on PDF 79–84) are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [x] Any vector figures on PDF 79–84 are cropped cleanly into `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with tight diagram-only viewBoxes and white backgrounds. *(Verified absence: `pdfimages -list` shows only header logo JPEG object 1025 on PDF 79–84, and rendered PNGs confirm zero vector diagrams.)*
- [x] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Convert Z80 CPU User Manual PDF 79–84 (printed pages 65–70) into a verbatim Markdown extract with verified table precision for Tables 21–23.
- **Special things to note:**
  - Zero active-low overlined hardware signals appear on PDF 79–84 (verified visually on all 6 rendered PNGs), so no `[SIGNAL]{.overline}` spans were needed.
  - Zero vector figures or diagram bitmaps appear on PDF 79–84 (`pdfimages -list` shows only object `1025` Zilog header logo JPEG on each page).
  - `dump_table_grid.py` collapsed Tables 21–23 into single columns because FrameMaker omits interior vertical rules; exact column boundaries were verified from rendered PNGs and `pdftohtml -xml` coordinates.
  - `settings.md` was **not** edited on this branch (left for Overseer consolidation).
- **Change outline:**
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md` covering `# Z80 Instruction Set`, `## Z80 Assembly Language`, `## Z80 Status Indicator Flags` (Tables 21–23 + flag subsections + PDF 81 binary arithmetic examples), `## Z80 Instruction Description` (with unnumbered timing table), and `## 8-Bit Load Group` (PDF 84 index links).
- **New `Known oddities` to consolidate into `settings.md`:**
  - PDF 79, `Z80 Status Indicator Flags`: lead-in sentence ends abruptly (`listed in Table 21 and defined in`) with missing `Table 22.`.
  - PDF 80, Table 22: `N | Add/Subtract` omits `Flag` unlike all other flag rows.
  - PDF 80, `Carry Flag`: `RLS, and RRS instructions` (Z80 has no `RLS`/`RRS`; likely meant `RL` and `RR`), and `Compliment Carry Flag (CCF)` (misspelled `Compliment`).
  - PDF 81, `Decimal Adjust Accumulator Flag`: repeats `Add/Subtract Flag` (`N`) text under an inaccurate heading.
  - PDF 81, `Parity/Overflow Flag`: addition example has a stray horizontal divider rule only above `SUM`; subtraction example states `Operands of alike signs never cause overflow, as shown in the following example.` followed immediately by `+127` and `–64` (unlike signs).
  - PDF 82, `Parity/Overflow Flag`: missing space in `set to1.`.
  - PDF 82, `Zero Flag`: `Bit b, r` styled italic/mixed case instead of `BIT b, r`.
  - PDF 83, `Sign Flag`: inconsistent `twos-complement` vs `twos complement`.
  - PDF 83, `Z80 Instruction Description`: unmatched closing parenthesis in `4 clock periods/T states).` and missing verb `is` in `the most-significant bit to the left and the least-significant bit to the right.`.
  - PDF 84, `8-Bit Load Group`: omits space after comma in `LD r,n` and `LD I,A`.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md` and confirm `PASS` with ratio ~1.04.
2. Visually compare Tables 21, 22, 23, and the PDF 83 timing example against rendered PDF pages 79, 80, 82, and 83.
3. Confirm YAML frontmatter parses cleanly and contains all 13 `possibleTypos` items with wording preserved verbatim in the body.
4. Confirm `git status --short` shows only `status-flags.md` and this ticket file (no `settings.md` edits or temp files).

## Verification brake

- **PASS [2026-12-29]** — Independent fresh `/verify-simon` subagent (`c_99030821bb369e86`, Model: `unknown`) verified `26a02ce..4b192e4`: `check_extract.py` PASS (`1982` vs `1913` words, ratio `1.04`), cell-by-cell visual audit of Tables 21–23, unnumbered timing table, binary arithmetic examples, and PDF 84 8-Bit Load Group list against rendered PDF 79–84 PNGs (all 13 source typos preserved verbatim and logged in `possibleTypos`, zero vector figures, zero overbars).

## Code improvement opportunities

- `dump_table_grid.py`: FrameMaker tables that use only horizontal rules (no interior vertical dividers) get collapsed into 1-column rows; adding an optional XML X-coordinate column clustering fallback (or emitting a warning when horizontal rules exist with `cols=1` and wide x-gaps) would prevent accidental column collapse in future extracts.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
