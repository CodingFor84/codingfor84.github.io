# 39 - Convert Z80 CPU User Manual: Rotate/Shift & Bit Manipulation Op Codes (PDF 67–72)

Status: resolved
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

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md` covers PDF 67–72 (`until Jump, Call, and Return`) verbatim with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [x] Table 14 (spanning PDF 69–71) is accurately converted, verified cell-by-cell against rendered PNGs, and merged cleanly into ONE continuous Markdown table with zero dropped rows or repeated continuation headers.
- [x] Cropped vector SVG `fig-39.svg` exists in `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with a tight diagram-only viewBox and white background.
- [x] `check_extract.py` returns `PASS` and `git status --short` has no stray temp files.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md`.
2. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`), Table 14 3-page merge accuracy against rendered PDF pages 69–71, and PDF 72 split point before `Jump, Call, and Return`.
3. Verify `fig-39.svg` XML, tight viewBox, white background, and zero embedded raster images.

## Changes made

- **2026-12-29** — Model: unknown
  - **Why:** Converted `Rotate and Shift` and `Bit Manipulation` (PDF 67–72 `until Jump, Call, and Return`, printed pages 53–58) of `content/public/pdf/z80_cpu_user_manual.pdf` into verbatim Markdown with cropped vector SVG for Figure 39 and a single merged 240-instruction Table 14.
  - **Special things to note:**
    - Preserved every source-PDF OCR typo verbatim (do NOT silently fix) and documented all 13 typo clusters in YAML `possibleTypos`.
    - Did **NOT** edit `settings.md` per Ticket 39 parallel-branch rule — **new `Known oddities` for Overseer consolidation:**
      - PDF 68, Figure 39: header reads `F` (where `H` belongs) and `lY+d` (lowercase `l`); row 1 reads `RCL` (where `RLC` belongs); `RRC` col `E` reads `CB 06` (should be `CB 0B`); `ED 6F`/`ED 67` sit under an unlabelled extension of the `SRL` row; right-side diagram omits `Shift Left Logical`.
      - PDF 69–71, Table 14: column header reads `8` (where `B` belongs); nearly every `CB` prefix is printed as `C8` (plus isolated `CS`, `C6`, `08`); `RES` group label reads `Rest Bit RES`; dozens of hex OCR typos (`48`, `46`, `68`, `78`, `88`, `98`, `90`, `AO`, `AI`, `82`, `89`, `8A`, `B8`, `8C`, `9E`, `C8`, `DO`, `DS`, `09`, `FO`, `FS`, plus `DD` instead of `FD` on `(IY+d)` for BIT 7 and RES 7).
    - Zero active-low overbar signals appear on PDF 67–72.
    - `check_extract.py` ratio `0.64` (`PASS`) is expected because PDF 68's Figure 39 is embedded as vector SVG, PDF 72 is split `until Jump, Call, and Return`, and `<br>`-stacked hex bytes (`C8<br>47`) count as single whitespace-delimited tokens.
  - **Change outline:**
    - Created `source-material/verbatim-extracts/z80_cpu_user_manual/opcodes-rotate-shift-and-bit.md`
    - Created `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-39.svg` (`viewBox="0 0 478 465"`, white background, 0 embedded `<image>` elements)
    - Updated this ticket log (`Status: claimed` kept pending Overseer `/verify-simon` handoff).

## Verification brake

- **PASS [2026-12-29]** — Independent fresh `/verify-simon` subagent (`c_a45f2a4acce90724`, Model: `unknown`) verified `0ef4fe6..49db620`: `check_extract.py` PASS (`931` vs `1447` words, ratio `0.64`), full 240-cell visual audit of 3-page merged Table 14 (`PDF 69–71`) against rendered PNGs (zero repeated continuation headers, exact `||` spans, all 13 OCR typo clusters preserved verbatim and logged in `possibleTypos`), and `fig-39.svg` XML/coordinate bounds (`viewBox="0 0 478 465"`, white bg, 0 `<image>`, no clipping).

## Code improvement opportunities

- `crop_figure.py --bbox` expects `x,y,w,h` (width/height), whereas `--suggest` output on PDF 68 (`34,79,515,569`) clipped the rightmost diagram label `Rotate Digit Left` (`x1=537.3pt`). Consider updating `crop_figure.py --suggest` to account for right-edge text labels outside drawn table rules.
- `check_extract.py` counts `C8<br>47` as 1 word instead of 2; stripping HTML tags (`<br>` → space) before word-counting would improve ratio accuracy on compact opcode tables.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
