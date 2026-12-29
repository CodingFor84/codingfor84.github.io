# 40 - Convert Z80 CPU User Manual: Jump/Call/Return, Input/Output & CPU Control Op Codes (PDF 72–78)

Status: resolved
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

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md` covers PDF 72 (`from Jump, Call, and Return`) – PDF 78 verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [x] Tables 15–20 are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [x] Cropped vector SVGs `fig-40.svg` and `fig-41.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with tight diagram-only viewBoxes and white backgrounds.
- [x] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 15–20 accuracy and cross-page merges against rendered PDF pages 72–78, and `[SIGNAL]{.overline}` syntax.
3. Verify `fig-40.svg` and `fig-41.svg` XML, tight viewBoxes, white backgrounds, and zero embedded raster images.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Convert Z80 CPU User Manual PDF 72 (`from Jump, Call, and Return`) through PDF 78 (full, printed 58–64) into verbatim Markdown with verified Tables 15–20 and cropped vector Figures 40–41.
- **Special things to note:**
  - `settings.md` was intentionally **not** edited per parallel-branch instruction; Overseer should consolidate progress/page-coverage and the `Known oddities` below after merging Tickets 37–40.
  - No active-low signal overbars appear on PDF 72–78 (verified visually across all 7 rendered PNGs).
  - `content/.vitepress/config.ts` enables `multimd_table_plugin` with `headerless: true, multiline: true` (no `rowspan: true`), so spanning parent headers use `||` colspan syntax and continuation cells for rowspans are left blank rather than using unsupported `^^`.
  - **New `Known oddities` for `settings.md` consolidation (PDF 72–78, all preserved verbatim):**
    - PDF 73 (Table 15): Column header `Reg B¹0` (superscript `1` artifact for `B≠0`); `JUMP JP IMMED. EXT. Carry` opcode printed as `D8` (should be `DA`); `JUMP JP Register INDIR. (HL) Un-Cond.` opcode printed as `EB` (should be `E9`); `Return` mnemonic printed as `RE` (missing `T`).
    - PDF 74: Prose `Two special return instruction are included` (missing `s`) and `nested interrupt.` (singular); Table 16 inconsistent spacing (`N+10,N+11`, `N + 12`, `DJNZ – 8`).
    - PDF 75: Prose `In the IN A and OUT n, A instructions` (missing `, (n)`).
    - PDF 76 (Table 18): Column header `Register Indirect) (c)` (stray `)`, lowercase `c`); `IN A, (C)` opcode printed as `ED 7B` (should be `ED 78`); `INIR: INP, Inc HL, Dec B, repeat if B≠0` (`INP` typo); `IND: input & Inc Dec HL, Dec B` (stray `Inc`).
    - PDF 77 (Table 19): **Printed caption is literally `Table 19. 8-Bit Arithmetic and Logic`** (Zilog copy-paste error for Output Group); all five left-column labels have stray `11` prefixes (`11OUT`, `11OUT: output inc HL, dec B`, `11OUT: output dec B, repeat if B≠0`, `11OUT: output dec HL and B`, `11OUTDR: output, dec HL and B, repeat if B≠0`); right-side label `Block Output Command` (singular).
    - PDF 77: Prose `Table 20 shows the six general-purpose CPU control instructions.` (Table 20 lists 7 rows).
    - PDF 78 (Table 20): `Disable INT (EI)` (should be `DI`; opcode `F3` is correct); `Indirect call using Register I and B bits from INTER device as a pointer` (`B bits` for `8 bits`, `INTER` for interrupting).
- **Change outline:**
  - Created `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-jump-io-and-control.md` (PDF 72–78, Tables 15–20, 18 `possibleTypos` in YAML frontmatter, VitePress `::: info Note:` containers, `asm` fence).
  - Created `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-40.svg` (`viewBox="0 0 196 76"`, white background, 0 `<image>` tags) and `fig-41.svg` (`viewBox="0 0 296 88"`, white background, 0 `<image>` tags).
  - Updated `.agents/tracks/agent-z80-toolchain/40-convert-z80-manual-opcodes-jump-io-control.md` (`Status: claimed`).

## Verification brake

- **PASS [2026-12-29]** — Independent fresh `/verify-simon` subagent (`c_819f4baa348078a1`, Model: `unknown`) verified `0ef4fe6..a450f04`: `check_extract.py` PASS (`2119` vs `1720` words, ratio `1.23`), visual cell-by-cell audit of Tables 15–20 against rendered PDF 72–78 PNGs (all 18 source errata including Table 19's `8-Bit Arithmetic and Logic` heading preserved verbatim and logged in `possibleTypos`), and `fig-40.svg`/`fig-41.svg` XML/viewBox checks (white bg, 0 `<image>`).

## Code improvement opportunities

- `check_extract.py` emits `note: frontmatter section 'Jump, Call, and Return; Input/Output; CPU Control Group' does not appear in the body` when a multi-section extract joins subsection names with `; `; consider splitting `section` validation on `;`.
- `markdown-it-multimd-table` in `content/.vitepress/config.ts` does not enable `rowspan: true` — document this in `.agents/instructions/pdf-conversion.md` so future table conversions don't use unsupported `^^` syntax.
- `content/public/pdf/z80_cpu_user_manual.pdf` has several errata inside Tables 15, 18, 19, and 20 (see `possibleTypos`); consider adding a curated errata note when publishing these pages to `content/`.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
