# 40 - Convert Z80 CPU User Manual: Jump/Call/Return, Input/Output & CPU Control Op Codes (PDF 72–78)

Status: ready
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert `Jump, Call, and Return`, `Input/Output`, and `CPU Control Group` of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 72 `from Jump, Call, and Return` through PDF 78 full, printed pages 58–64) into high-quality verbatim Markdown at `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md`.
- **Table Quality Focus (CEO Priority)**: These pages contain **Tables 15–20** (Jump/Call/Return Group, DJNZ Example, Restart Group, Input Group, Output Group [note: verify actual Table 19 caption in PDF 77 — List of Tables mislabeled it], and Miscellaneous CPU Control). Visually inspect every page PNG (`pdftoppm -png -r 150`), use `dump_table_grid.py` + `pdftohtml -xml` for cell geometry, merge any multi-page `(Continued)` tables seamlessly into single continuous Markdown tables, and use `markdown-it-multimd-table` (`||` spans) where parent headers span sub-columns per `.agents/instructions/pdf-conversion.md`.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full.
  2. Extract PDF 72 (`from Jump, Call, and Return`) through PDF 78 (full) using `pdftotext -layout`, `pdftohtml -xml -i`, `dump_table_grid.py`, and `pdftoppm -png -r 150` renders into `/tmp/z80-t40/`.
  3. Visually inspect every page PNG (`72..78`) to verify every opcode hex byte, column header span, footnote, and active-low `[SIGNAL]{.overline}` overbar.
  4. Crop **Figures 40–41** into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-40.svg` and `fig-41.svg` via `crop_figure.py --bbox` (diagram-only, tight viewBox, white background, zero Zilog logo JPEG). Place Markdown captions directly below each image (`Figure N. Title {.caption}`).
  5. Write `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md` with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "72-78"`, `printedPages: "58-64"`, `section`, `pageCoverage`, `possibleTypos`).
  6. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md` and confirm `PASS`.
  7. Do **NOT** edit `settings.md` in this parallel branch (the Overseer will consolidate `settings.md` rows cleanly after merging Tickets 37–40) — instead list any new `Known oddities` in your ticket `## Changes made` log.
  8. Remove `/tmp/z80-t40/` temporary files before finishing.

## Acceptance Criteria

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md` covers PDF 72 (`from Jump, Call, and Return`) – PDF 78 verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [ ] Tables 15–20 are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [ ] Cropped vector SVGs `fig-40.svg` and `fig-41.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with tight diagram-only viewBoxes and white backgrounds.
- [ ] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 15–20 accuracy and cross-page merges against rendered PDF pages 72–78, and `[SIGNAL]{.overline}` syntax.
3. Verify `fig-40.svg` and `fig-41.svg` XML, tight viewBoxes, white backgrounds, and zero embedded raster images.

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
