# 38 - Convert Z80 CPU User Manual: Block Transfer/Search & Arithmetic/Logical Op Codes (PDF 61–66)

Status: ready
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert `Block Transfer and Search` and `Arithmetic and Logical` of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 61 `from Block Transfer and Search` through PDF 66 full, printed pages 47–52) into high-quality verbatim Markdown at `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md`.
- **Table Quality Focus (CEO Priority)**: These pages contain complex opcode tables (**Tables 9–13**: Block Transfer, Block Search, 8-Bit Arithmetic & Logic, General-Purpose AF Operation, and 16-Bit Arithmetic). Visually inspect every page PNG (`pdftoppm -png -r 150`), use `dump_table_grid.py` + `pdftohtml -xml` for cell geometry, merge any multi-page `(Continued)` tables seamlessly into single continuous Markdown tables, and use `markdown-it-multimd-table` (`||` spans) where parent headers span sub-columns per `.agents/instructions/pdf-conversion.md`.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full.
  2. Extract PDF 61 (`from Block Transfer and Search`) through PDF 66 (full) using `pdftotext -layout`, `pdftohtml -xml -i`, `dump_table_grid.py`, and `pdftoppm -png -r 150` renders into `/tmp/z80-t38/`.
  3. Visually inspect every page PNG (`61..66`) to verify every opcode hex byte, column header span, footnote, and active-low `[SIGNAL]{.overline}` overbar.
  4. Crop **Figure 38** (`Example of an AND Instruction Sequence`, PDF 65) into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-38.svg` via `crop_figure.py --bbox` (diagram-only, tight viewBox, white background, zero Zilog logo JPEG). Place Markdown caption directly below (`Figure 38. ... {.caption}`).
  5. Write `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md` with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "61-66"`, `printedPages: "47-52"`, `section`, `pageCoverage`, `possibleTypos`).
  6. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md` and confirm `PASS`.
  7. Do **NOT** edit `settings.md` in this parallel branch (the Overseer will consolidate `settings.md` rows cleanly after merging Tickets 37–40) — instead list any new `Known oddities` in your ticket `## Changes made` log.
  8. Remove `/tmp/z80-t38/` temporary files before finishing.

## Acceptance Criteria

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md` covers PDF 61 (`from Block Transfer and Search`) – PDF 66 verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [ ] Tables 9–13 are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [ ] Cropped vector SVG `fig-38.svg` exists in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with a tight diagram-only viewBox and white background.
- [ ] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 9–13 accuracy and cross-page merges against rendered PDF pages 61–66, and `[SIGNAL]{.overline}` syntax.
3. Verify `fig-38.svg` XML, tight viewBox, white background, and zero embedded raster images.

## Changes made

- *(to be filled during implementation)*

## Verification brake

- *(to be filled by fresh `/verify-simon` subagent)*

## Code improvement opportunities

- *(to be filled if applicable)*

## Completion checklist (do not skip)

- [ ] All Acceptance Criteria verified and checked off individually
- [ ] Fresh `/verify-simon` subagent returned `PASS`
- [ ] Ticket status updated and committed
