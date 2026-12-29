# 41 - Convert Z80 CPU User Manual: Assembly Language & Status Indicator Flags (PDF 79–84)

Status: ready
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

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md` covers PDF 79–84 verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [ ] Tables 21–23 (and any other tables on PDF 79–84) are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [ ] Any vector figures on PDF 79–84 are cropped cleanly into `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with tight diagram-only viewBoxes and white backgrounds.
- [ ] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/status-flags.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 21–23 accuracy against rendered PDF pages 79–84, and `[SIGNAL]{.overline}` syntax.
3. Verify any cropped SVGs (valid XML, tight viewBox, white background, zero embedded raster images).

## Completion checklist (do not skip)

- [ ] All Acceptance Criteria verified and checked off individually
- [ ] Fresh `/verify-simon` subagent returned `PASS`
- [ ] Ticket status updated and committed
