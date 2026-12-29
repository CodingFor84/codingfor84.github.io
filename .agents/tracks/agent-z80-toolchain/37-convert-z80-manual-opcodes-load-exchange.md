# 37 - Convert Z80 CPU User Manual: Instruction Notation & Load/Exchange Op Codes (PDF 53–61)

Status: resolved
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

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md` covers PDF 53–61 (`until Block Transfer and Search`) verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [x] Tables 4–8 are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables.
- [x] Cropped vector SVGs `fig-32.svg` through `fig-37.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with tight diagram-only viewBoxes and white backgrounds.
- [x] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 4–8 accuracy and cross-page merges against rendered PDF pages 53–61, and `[SIGNAL]{.overline}` syntax.
3. Verify `fig-32.svg`..`fig-37.svg` XML, tight viewBoxes, white backgrounds, and zero embedded raster images.

## Changes made 2026-12-29

- `Model: unknown`
- **Why**: Produce a verbatim Markdown extract and cropped vector diagrams for Z80 CPU User Manual PDF 53–61 (`Instruction Notation Summary`, `Instruction Op Codes`, and `Load and Exchange` through `until Block Transfer and Search` on PDF 61, printed pages 39–47).
- **Special things to note**:
  - **Tables 6 and 7 are single-page in this PDF**: Table 6 is wholly on PDF 56 and Table 7 is wholly on PDF 59 (no `(Continued)` splits in PDF 53–61).
  - **Active-low overbars**: Checked all 9 rendered page PNGs (`page-053.png`..`page-061.png`); zero active-low overlined signal names appear in PDF 53–61 prose, tables, or diagrams.
  - **`settings.md` untouched**: Per parallel-branch rule, `settings.md` was not modified. New `Known oddities` discovered on PDF 53–61 are listed below for Overseer consolidation:
    - PDF 54, `Instruction Op Codes`: `Instructions in which the operand is implied contains no operand` (subject-verb mismatch).
    - PDF 56, Table 6 (`8-Bit Load Group LD`): Source `Register` column 6 header reads `F` instead of `H` (opcodes `7C`, `44`, `4C`, `54`, `5C`, `64`, `6C`, `74`, `DD 74 d`, `FD 74 d` are for Register `H`).
    - PDF 56, Table 6 (`8-Bit Load Group LD`): Row `(nn)`, column `F` (`H`) contains a stray period `.`.
    - PDF 57, `Load and Exchange`: `8-, 18-, 24-, or 32-bit instructions` (should be `16-bit`); code examples read `LID E, (IX + 8)` and `LID A, (6F 32h)` (typos for `LD`).
    - PDF 58, Figure 35: Contains stray label `One or Two Bytes` and omits the closing parenthesis after `Two’s Complement`.
    - PDF 59, Table 7 (`16-Bit Load Group LD, PUSH, and POP`): Row `AF`, column `(SP)` reads `P1` instead of `F1`; row `(SP)` PUSH opcodes read `F6`, `C6`, `D6`, `E6`, `DD E6`, `FD E6` instead of `F5`, `C5`, `D5`, `E5`, `DD E5`, `FD E5`; left margin has a stray `.` below `Register Indirect`; note reads `The PUSH and POP instruction adjust the SP after every execution.`
    - PDF 61, Figure 37: Shows `E6 / 07` and caption `Example of a 2-Byte Load Indexed/Immediate Instruction Sequence` instead of the 3-byte `LD DE, 0659h` sequence (`11 / 59 / 06`) introduced on PDF 60.
    - PDF 61, Table 8 (`Exchanges EX and EXX`): `DE` is listed twice under `Implied Addressing` (rows 3 and 5); row 3 holds opcode `D9` (`EXX`).
- **Change outline**:
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md` with YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "53-61"`, `printedPages: "39-47"`, `section`, `pageCoverage`, `possibleTypos`), Tables 4–8 (using `markdown-it-multimd-table` `||` column spans for multi-tier headers in Tables 6–8, verified via VitePress `createMarkdownRenderer`), VitePress `::: info Note:` callouts, and Figure 32–37 links + captions.
  - Added cropped vector SVGs `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-32.svg`..`fig-37.svg` via `crop_figure.py --bbox` (tight diagram-only `viewBox`, white background, zero embedded raster images).

## Steps to verify

1. Run `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-notation-and-load-exchange.md` (expected: `PASS`).
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages: "53-61"`, `printedPages: "39-47"`, `possibleTypos`), Tables 4–8 cell-by-cell against rendered PDF pages 53–61, and multi-tier header colspans (`Table 6`: 18 cols, `Table 7`: 12 cols, `Table 8`: 7 cols).
3. Verify `fig-32.svg`..`fig-37.svg` XML, tight `viewBox`, white background, zero `<image>` elements, and no caption/logo leakage.
4. Confirm extraction stops cleanly on PDF 61 right before `Block Transfer and Search`, and `settings.md` is unmodified.

## Verification brake

- **PASS [2026-12-29]** — Independent fresh `/verify-simon` subagent (`c_407d3ad52ada9f41`, Model: `unknown`) verified `0ef4fe6..ffca8a8`: `check_extract.py` PASS (`2652` vs `2088` words, ratio `1.27`), visual cell-by-cell audit of Tables 4–8 (including 18-col Table 6 and 12-col Table 7) against rendered PDF 53–61 PNGs (all 13 source typos preserved verbatim and logged in `possibleTypos`, zero `^^` rowspans, zero overbars), and `fig-32.svg`..`fig-37.svg` XML/viewBox checks (white bg, 0 `<image>`).

## Code improvement opportunities

- `content/.vitepress/config.ts` enables `multimd_table_plugin` with `{ headerless: true, multiline: true }` (leaving `rowspan: false` and `caption: false` at defaults). If future Z80 manual tables need native `<caption>` rendering from `[Table N. ...]` or `^^` rowspan rendering, consider a ticket to verify VitePress plugin options.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
