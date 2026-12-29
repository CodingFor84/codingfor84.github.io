# 39 - Convert Z80 CPU User Manual: Rotate/Shift & Bit Manipulation Op Codes (PDF 67–72)

Status: ready
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert `Rotate and Shift` and `Bit Manipulation` of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 67 through PDF 72 `until Jump, Call, and Return`, printed pages 53–58) into high-quality verbatim Markdown at `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md`.
- **Table Quality Focus (CEO Priority)**: These pages contain **Figure 39** (`Rotates and Shifts`, PDF 68 — complex combined diagram/opcode chart; verify whether it's best represented as a vector SVG plus any surrounding prose/table!) and **Table 14** (`Bit Manipulation Group`), which spans **3 full pages (PDF 69–71)** with `(Continued)` headers. Visually inspect every page PNG (`pdftoppm -png -r 150`), use `dump_table_grid.py` + `pdftohtml -xml` for cell geometry, merge all 3 pages of Table 14 seamlessly into ONE continuous Markdown table, and use `markdown-it-multimd-table` (`||` spans) where parent headers span sub-columns per `.agents/instructions/pdf-conversion.md`.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full.
  2. Extract PDF 67–72 (`until Jump, Call, and Return` on PDF 72) using `pdftotext -layout`, `pdftohtml -xml -i`, `dump_table_grid.py`, and `pdftoppm -png -r 150` renders into `/tmp/z80-t39/`.
  3. Visually inspect every page PNG (`67..72`) to verify every opcode hex byte (`CB` prefixes, `DD CB d`/`FD CB d` indexed bit opcodes), column header span, footnote, and active-low `[SIGNAL]{.overline}` overbar.
  4. Crop **Figure 39** (`Rotates and Shifts`, PDF 68) into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-39.svg` via `crop_figure.py --bbox` (diagram-only, tight viewBox, white background, zero Zilog logo JPEG). Place Markdown caption directly below (`Figure 39. Rotates and Shifts {.caption}`).
  5. Write `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md` with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "67-72"`, `printedPages: "53-58"`, `section`, `pageCoverage`, `possibleTypos`).
  6. Stop cleanly on PDF 72 right before the `Jump, Call, and Return` heading.
  7. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md` and confirm `PASS`.
  8. Do **NOT** edit `settings.md` in this parallel branch (the Overseer will consolidate `settings.md` rows cleanly after merging Tickets 37–40) — instead list any new `Known oddities` in your ticket `## Changes made` log.
  9. Remove `/tmp/z80-t39/` temporary files before finishing.

## Acceptance Criteria

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md` covers PDF 67–72 (`until Jump, Call, and Return`) verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [ ] Table 14 (spanning PDF 69–71) is accurately converted, verified cell-by-cell against rendered PNGs, and merged cleanly into ONE continuous Markdown table with zero dropped rows or repeated continuation headers.
- [ ] Cropped vector SVG `fig-39.svg` exists in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with a tight diagram-only viewBox and white background.
- [ ] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Table 14 3-page merge accuracy against rendered PDF pages 69–71, and PDF 72 split point before `Jump, Call, and Return`.
3. Verify `fig-39.svg` XML, tight viewBox, white background, and zero embedded raster images.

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
