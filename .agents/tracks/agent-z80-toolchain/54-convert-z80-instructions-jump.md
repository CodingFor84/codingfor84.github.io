# Ticket 54: Convert Z80 Instruction Set — Jump Group (PDF 275–293)

- **Status:** resolved
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 11 instructions in the **Jump Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 275–293, printed pages 261–279: group divider PDF 275 + `JP nn` through `DJNZ, e`) into 11 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 275–293 (printed 261–279). Note: PDF 275 (printed 261) is the `Jump Group` divider page.
- **11 instructions:**
  1. `JP nn` → `jp-nn.md` (printed 262 / PDF 276)
  2. `JP cc, nn` → `jp-cc-nn.md` (printed 263–264 / PDF 277–278)
  3. `JR e` → `jr-e.md` (printed 265–266 / PDF 279–280)
  4. `JR C, e` → `jr-c-e.md` (printed 267–268 / PDF 281–282)
  5. `JR NC, e` → `jr-nc-e.md` (printed 269–270 / PDF 283–284)
  6. `JR Z, e` → `jr-z-e.md` (printed 271–272 / PDF 285–286)
  7. `JR NZ, e` → `jr-nz-e.md` (printed 273–274 / PDF 287–288)
  8. `JP (HL)` → `jp-hl-ind.md` (printed 275 / PDF 289)
  9. `JP (IX)` → `jp-ix-ind.md` (printed 276 / PDF 290)
  10. `JP (IY)` → `jp-iy-ind.md` (printed 277 / PDF 291)
  11. `DJNZ, e` → `djnz-e.md` (printed 278–279 / PDF 292–293)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, progress rows, page-coverage rows including PDF 275 divider, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "Jump Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), arrows, bit-box tables, timing tables (note conditional instructions have two timing sections: condition met vs. not met), and exact source typos. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [x] All 11 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 275–293 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 11 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 11 new files.
- [x] Visual PNG inspection completed on all pages (PDF 275–293) to verify bit-box tables, conditional timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + progress rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Convert all 11 Z80 Jump Group instruction entries (PDF 275–293, printed 261–279) into verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were intentionally left untouched for Overseer consolidation (all required rows are recorded below).
  - Unprefixed instructions follow the 8-column `7..0` table rule (no `Hex` column); PDF printed side hex labels on those unprefixed cards were `C3` (`JP nn`), `18` (`JR e`), `38` (`JR C, e`), `30` (`JR NC, e`), `28` (`JR Z, e`), `20` (`JR NZ, e`), `E9` (`JP (HL)`), and `10` (`DJNZ, e`). Prefixed instructions (`JP (IX)` and `JP (IY)`) retain the 9-column `7..0 | Hex` table with `DD`/`E9` and `FD`/`E9`.
  - Visual PNG inspection of all 19 pages (PDF 275–293) confirmed no active-low overbar signals appear in the Jump Group. `JP nn` (PDF 276) genuinely omits an `Example` section (accounting for the single `check_instruction_cards.py` warning).
  - Temporary PNG renders and `pdftotext -layout` dumps remain in `/tmp/z80-t54/`.

### Change outline

Created 11 verbatim instruction cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`:
`jp-nn.md`, `jp-cc-nn.md`, `jr-e.md`, `jr-c-e.md`, `jr-nc-e.md`, `jr-z-e.md`, `jr-nz-e.md`, `jp-hl-ind.md`, `jp-ix-ind.md`, `jp-iy-ind.md`, `djnz-e.md`.

### `instructions/index.md` rows (for Overseer merge)

| Instruction | File | PDF pages | Printed pages |
| --- | --- | --- | --- |
| `JP nn` | [`jp-nn.md`](jp-nn.md) | 276 | 262 |
| `JP cc, nn` | [`jp-cc-nn.md`](jp-cc-nn.md) | 277–278 | 263–264 |
| `JR e` | [`jr-e.md`](jr-e.md) | 279–280 | 265–266 |
| `JR C, e` | [`jr-c-e.md`](jr-c-e.md) | 281–282 | 267–268 |
| `JR NC, e` | [`jr-nc-e.md`](jr-nc-e.md) | 283–284 | 269–270 |
| `JR Z, e` | [`jr-z-e.md`](jr-z-e.md) | 285–286 | 271–272 |
| `JR NZ, e` | [`jr-nz-e.md`](jr-nz-e.md) | 287–288 | 273–274 |
| `JP (HL)` | [`jp-hl-ind.md`](jp-hl-ind.md) | 289 | 275 |
| `JP (IX)` | [`jp-ix-ind.md`](jp-ix-ind.md) | 290 | 276 |
| `JP (IY)` | [`jp-iy-ind.md`](jp-iy-ind.md) | 291 | 277 |
| `DJNZ, e` | [`djnz-e.md`](djnz-e.md) | 292–293 | 278–279 |

### `settings.md` Progress rows (for Overseer merge)

| File | PDF pages | Status |
| --- | --- | --- |
| `instructions/jp-nn.md` | 276 | written |
| `instructions/jp-cc-nn.md` | 277–278 | written |
| `instructions/jr-e.md` | 279–280 | written |
| `instructions/jr-c-e.md` | 281–282 | written |
| `instructions/jr-nc-e.md` | 283–284 | written |
| `instructions/jr-z-e.md` | 285–286 | written |
| `instructions/jr-nz-e.md` | 287–288 | written |
| `instructions/jp-hl-ind.md` | 289 | written |
| `instructions/jp-ix-ind.md` | 290 | written |
| `instructions/jp-iy-ind.md` | 291 | written |
| `instructions/djnz-e.md` | 292–293 | written |

### `settings.md` Page coverage rows (for Overseer merge)

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 275 | group divider (Jump Group) | `instructions/index.md` | written |
| 276 | full | `instructions/jp-nn.md` | written |
| 277 | full | `instructions/jp-cc-nn.md` | written |
| 278 | full | `instructions/jp-cc-nn.md` | written |
| 279 | full | `instructions/jr-e.md` | written |
| 280 | full | `instructions/jr-e.md` | written |
| 281 | full | `instructions/jr-c-e.md` | written |
| 282 | full | `instructions/jr-c-e.md` | written |
| 283 | full | `instructions/jr-nc-e.md` | written |
| 284 | full | `instructions/jr-nc-e.md` | written |
| 285 | full | `instructions/jr-z-e.md` | written |
| 286 | full | `instructions/jr-z-e.md` | written |
| 287 | full | `instructions/jr-nz-e.md` | written |
| 288 | full | `instructions/jr-nz-e.md` | written |
| 289 | full | `instructions/jp-hl-ind.md` | written |
| 290 | full | `instructions/jp-ix-ind.md` | written |
| 291 | full | `instructions/jp-iy-ind.md` | written |
| 292 | full | `instructions/djnz-e.md` | written |
| 293 | full | `instructions/djnz-e.md` | written |

### `possibleTypos` summary (preserved verbatim)

- **PDF 277–278 (`jp-cc-nn.md`):** `the CPD fetches byte 03h` (should be `CPU`).
- **PDF 279–280 (`jr-e.md`):** `The resulting object code and final Program Counter value is shown` (subject-verb mismatch).
- **PDF 281–282 (`jr-c-e.md`):** `PC+ e` (missing space before `+`), `If condition is met` (missing colon), `The resulting object code and final Program Counter value is shown` (subject-verb mismatch).
- **PDF 283–284 (`jr-nc-e.md`):** `If the condition is not met:` prints `M Cycles` as `7` (should be `2`; `T States` is `7 (4, 3)`).
- **PDF 285–286 (`jr-z-e.md`):** `JR Z ,$ + 5` (space before comma, no space after comma).
- **PDF 287–288 (`jr-nz-e.md`):** `PC ← pc + e` (lowercase `pc`), `The resulting object code and final Program Counter value is:` (subject-verb mismatch).
- **PDF 290 (`jp-ix-ind.md`):** `pc ← IX` (lowercase `pc`).
- **PDF 292–293 (`djnz-e.md`):** `if B ≠ 0:` (lowercase `if`), `13 (5,3, 5)` (missing space after comma), Example OCR artifacts `LD 8, 80` (`LD B, 80`), `LID A, (HL)` (`LD A, (HL)`), `CP ODH` (`CP 0DH`).

### Validator results

- `python3 scripts/check_instruction_cards.py` (11 cards): `0 error(s), 1 warning(s)` (`jp-nn.md` absent optional `## Example`, verified against PDF 276).
- `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` (11 cards): `11/11 PASS` (ratios `1.22`–`1.66`).

## Verification brake

- **2026-12-29 (PASS):** Fresh `/verify-simon` subagent `c_bb0f0a8cbc7b2816` audited `f892dea..896a757` and returned **`PASS`** (11/11 `check_instruction_cards.py` 0 errors / 1 expected warning on `jp-nn.md` missing optional Example, 11/11 `check_extract.py` PASS, visual PNG spot-check confirmed).

## Code improvement opportunities

- *(None blocking.)*

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
