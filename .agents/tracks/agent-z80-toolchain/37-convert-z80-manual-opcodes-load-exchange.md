# 37 - Convert Z80 CPU User Manual: Instruction Notation & Load/Exchange Op Codes (PDF 53–61)

Status: ready
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert `Instruction Notation Summary`, `Instruction Op Codes`, and `Load and Exchange` of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 53–61 `until Block Transfer and Search`, printed pages 39–47) into high-quality verbatim Markdown at `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md`.
- **Table Quality Focus (CEO Priority)**: These pages contain complex multi-column and multi-page opcode matrices (**Tables 4–8**, including multi-page Table 6 `8-Bit Load Group LD` and Table 7 `16-Bit Load Group LD, PUSH, and POP`). Visually inspect every page PNG (`pdftoppm -png -r 150`), use `dump_table_grid.py` + `pdftohtml -xml` for cell geometry, merge multi-page `(Continued)` tables seamlessly into single continuous Markdown tables, and use `markdown-it-multimd-table` (`||` spans) where parent headers span sub-columns per `.agents/instructions/pdf-conversion.md`.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full.
  2. Extract PDF 53–61 (`until Block Transfer and Search` on PDF 61) using `pdftotext -layout`, `pdftohtml -xml -i`, `dump_table_grid.py`, and `pdftoppm -png -r 150` renders into `/tmp/z80-t37/`.
  3. Visually inspect every page PNG (`53..61`) to verify every opcode hex byte, column header span, footnote, and active-low `[SIGNAL]{.overline}` overbar.
  4. Crop **Figures 32–37** into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-32.svg` through `fig-37.svg` via `crop_figure.py --bbox` (diagram-only, tight viewBox, white background, zero Zilog logo JPEG). Place Markdown captions directly below each image (`Figure N. Title {.caption}`).
  5. Write `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md` with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "53-61"`, `printedPages: "39-47"`, `section`, `pageCoverage`, `possibleTypos`).
  6. Stop cleanly on PDF 61 right before the `Block Transfer and Search` heading.
  7. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md` and confirm `PASS`.
  8. Do **NOT** edit `settings.md` in this parallel branch (the Overseer will consolidate `settings.md` rows cleanly after merging Tickets 37–40) — instead list any new `Known oddities` in your ticket `## Changes made` log so the Overseer can fold them into `settings.md`.
  9. Remove `/tmp/z80-t37/` temporary files before finishing.

## Acceptance Criteria

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md` covers PDF 53–61 (`until Block Transfer and Search`) verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [ ] Tables 4–8 are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [ ] Cropped vector SVGs `fig-32.svg` through `fig-37.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with tight diagram-only viewBoxes and white backgrounds.
- [ ] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 4–8 accuracy and cross-page merges against rendered PDF pages 53–61, and `[SIGNAL]{.overline}` syntax.
3. Verify `fig-32.svg`..`fig-37.svg` XML, tight viewBoxes, white backgrounds, and zero embedded raster images.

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
