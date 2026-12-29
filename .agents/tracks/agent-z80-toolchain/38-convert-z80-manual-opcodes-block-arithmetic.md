# 38 - Convert Z80 CPU User Manual: Block Transfer/Search & Arithmetic/Logical Op Codes (PDF 61–66)

Status: resolved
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

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md` covers PDF 61 (`from Block Transfer and Search`) – PDF 66 verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [x] Tables 9–13 are accurately converted, verified cell-by-cell against rendered PNGs, and any `(Continued)` tables split across pages are merged cleanly into single continuous Markdown tables. (None of Tables 9–13 cross a page break.)
- [x] Cropped vector SVG `fig-38.svg` exists in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with a tight diagram-only viewBox and white background.
- [x] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Tables 9–13 accuracy and cross-page merges against rendered PDF pages 61–66, and `[SIGNAL]{.overline}` syntax (zero overbars appear on PDF 61–66).
3. Verify `fig-38.svg` XML, tight viewBox (`0 0 134 51`), white background, and zero embedded raster images.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Produce a verbatim, table-accurate Markdown extract and cropped vector Figure 38 for Z80 CPU User Manual PDF 61 (`from Block Transfer and Search`) through PDF 66 (printed pages 47–52), preserving all source PDF typos verbatim.
- **Special things to note:**
  - `settings.md` was **not** edited per parallel-branch instruction; consolidate the new `Known oddities` below into `settings.md` after merging Tickets 37–40.
  - Zero active-low overbar signals appear on PDF 61–66 (verified visually on all 6 rendered PNGs).
  - None of Tables 9–13 span a page break; `markdown-it-multimd-table` `||` column-span syntax is used for spanning headers (`Source`, `Register Addressing`, `Indexed`, `Immediate`, `INC`/`DEC` two-column span) and Table 9 notes.
  - New `Known oddities` (source PDF typos preserved verbatim in extract and listed in `possibleTypos` frontmatter):
    - Table 9 (PDF 62): All four transfer descriptions write `(DE) → (HL)` (reversed arrow; should be `(HL) → (DE)`).
    - Table 9 (PDF 62): `LDIR, –` has a stray comma after `LDIR`.
    - Table 9 (PDF 62): `LDD` writes `Inc HL and DE, Dec BC` (should be `Dec HL and DE, Dec BC`).
    - PDF 62 prose: `(1KB = 1024 bits)` (should be `1024 bytes`).
    - Table 10 (PDF 63): `CPRI. Inc HL, Dec BC` / `Repeat until) BC = 0 or find match` (typo for `CPIR`, stray period, stray closing parenthesis).
    - Table 10 (PDF 63): `WD Dec HL and BC` (OCR artifact for `CPD`).
    - PDF 63 prose: `CPl` (lowercase `l` instead of capital `I` in `CPI`).
    - Table 11 (PDF 64): Column header `F` (should be `H`); column header `(lY+d)` (lowercase `l` instead of `I` in `IY`); `ADD (HL)` opcode is printed as `88` (should be `86`).
    - PDF 64 prose: `All of these operations effect the Flag Register` (should be `affect`).
    - Table 12 (PDF 65): `(two’s complement` is missing its closing parenthesis.
    - PDF 66 prose: `Table 12 lists all of the 16-bit arithmetic operations` (should be `Table 13`; PDF hyperlink also targets Table 12 on PDF 65).
    - Table 13 (PDF 66): `DEC BC` opcode is printed as `DB` (should be `0B`).
- **Change outline:**
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-block-and-arithmetic.md` (PDF 61–66, Tables 9–13, Figure 38 link & caption, VitePress `::: info Note:` / `Notes:` containers).
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-38.svg` (tight vector crop `bbox=239,206,134,51`, `viewBox="0 0 134 51"`, white background, 0 `<image>` elements).
  - Updated `.agents/tracks/agent-z80-toolchain/38-convert-z80-manual-opcodes-block-arithmetic.md` (status `claimed`, living audit log).

## Verification brake

- **PASS [2026-12-29]** — Independent fresh `/verify-simon` subagent (`c_0f14bc453ec70629`, Model: `unknown`) verified `0ef4fe6..077fde7`: `check_extract.py` PASS (`1769` vs `1678` words, ratio `1.05`), visual cell-by-cell audit of Tables 9–13 against rendered PDF 61–66 PNGs (zero column-span mismatches, all 14 source typos preserved verbatim and logged in `possibleTypos`), and `fig-38.svg` XML/viewBox (`0 0 134 51`, white bg, 0 `<image>`).

## Code improvement opportunities

- `dump_table_grid.py` returned `tables found: 0` on PDF 64 (Table 11, 16 horizontal and 14 vertical drawn rules), forcing fallback to `pdftohtml -xml` + PNG visual inspection. Tuning its interior-rule clustering heuristic would help dense multi-level opcode tables.
- Consider adding a `markdown-it-multimd-table` pipe/column-span consistency check directly into `check_extract.py` to catch off-by-one `||` spans automatically.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed

