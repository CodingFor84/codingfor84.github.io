# Ticket 56: Convert Z80 Instruction Set — Input and Output Group (PDF 308–330)

- **Status:** resolved
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 12 instructions in the **Input and Output Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 308–330, printed pages 294–316: group divider PDF 308 + `IN A, (n)` through `OTDR`) into 12 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 308–330 (printed 294–316). Note: PDF 308 (printed 294) is the `Input and Output Group` divider page. PDF 330 (printed 316) is the final in-scope body page of the manual!
- **12 instructions:**
  1. `IN A, (n)` → `in-a-n-ind.md` (printed 295 / PDF 309)
  2. `IN r (C)` → `in-r-c-ind.md` (printed 296–297 / PDF 310–311)
  3. `INI` → `ini.md` (printed 298–299 / PDF 312–313)
  4. `INIR` → `inir.md` (printed 300–301 / PDF 314–315)
  5. `IND` → `ind.md` (printed 302–303 / PDF 316–317)
  6. `INDR` → `indr.md` (printed 304–305 / PDF 318–319)
  7. `OUT (n), A` → `out-n-ind-a.md` (printed 306 / PDF 320)
  8. `OUT (C), r` → `out-c-ind-r.md` (printed 307–308 / PDF 321–322)
  9. `OUTI` → `outi.md` (printed 309–310 / PDF 323–324)
  10. `OTIR` → `otir.md` (printed 311–312 / PDF 325–326)
  11. `OUTD` → `outd.md` (printed 313–314 / PDF 327–328)
  12. `OTDR` → `otdr.md` (printed 315–316 / PDF 329–330)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, progress rows, page-coverage rows including PDF 308 divider, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "Input and Output Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) carefully for overbars (`[SIGNAL]{.overline}` — e.g. `[IORQ]{.overline}`, `[RD]{.overline}`, `[WR]{.overline}`), arrows, bit-box tables, repeat-instruction two-part timing tables (`If B ≠ 0` vs `If B = 0`), and exact source typos. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [x] All 12 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 308–330 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 12 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 12 new files.
- [x] Visual PNG inspection completed on all pages (PDF 308–330) to verify bit-box tables, timing tables, flags, and active-low overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + progress rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Convert all 12 instruction entries in the Z80 CPU User Manual Input and Output Group (PDF 308–330, printed 294–316) into verbatim Markdown reference cards.
- **Special things to note:**
  - All 12 instructions carry a side hex label in the PDF (`DB`, `D3`, or `ED`), so every card uses the 9-column bit-pattern table (`| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |`) with `markdown-it-multimd-table` colspans (`|||`, `||||||||`) and zero `^^` rowspans.
  - Visual PNG inspection (`pdftoppm -png -r 150`) of all 23 pages (PDF 308–330) confirmed no active-low signal overbars appear on any of these pages, and confirmed several unusual strings (e.g., `4 MHz LT.`, `B ← 131, HL ← HL1`, `100014`/`5914`, `16 (4, 5, 3. 4)`) are printed verbatim in the Zilog source PDF rather than OCR glitches.
  - `INIR`, `INDR`, `OTIR`, and `OTDR` use two-part timing tables (`If B ≠ 0:` and `If B = 0:`); `INIR`, `OTIR`, and `OTDR` include `::: info Note:` containers matching the PDF's arrow-prefixed note rule.
  - `settings.md` and `instructions/index.md` were left untouched per ticket instructions.
- **Change outline:** Added 12 instruction cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`: `in-a-n-ind.md`, `in-r-c-ind.md`, `ini.md`, `inir.md`, `ind.md`, `indr.md`, `out-n-ind-a.md`, `out-c-ind-r.md`, `outi.md`, `otir.md`, `outd.md`, `otdr.md`.

### Rows to merge into `instructions/index.md`

| Instruction | File | PDF pages | Printed pages |
| --- | --- | --- | --- |
| `IN A, (n)` | [`in-a-n-ind.md`](in-a-n-ind.md) | 309 | 295 |
| `IN r (C)` | [`in-r-c-ind.md`](in-r-c-ind.md) | 310–311 | 296–297 |
| `INI` | [`ini.md`](ini.md) | 312–313 | 298–299 |
| `INIR` | [`inir.md`](inir.md) | 314–315 | 300–301 |
| `IND` | [`ind.md`](ind.md) | 316–317 | 302–303 |
| `INDR` | [`indr.md`](indr.md) | 318–319 | 304–305 |
| `OUT (n), A` | [`out-n-ind-a.md`](out-n-ind-a.md) | 320 | 306 |
| `OUT (C), r` | [`out-c-ind-r.md`](out-c-ind-r.md) | 321–322 | 307–308 |
| `OUTI` | [`outi.md`](outi.md) | 323–324 | 309–310 |
| `OTIR` | [`otir.md`](otir.md) | 325–326 | 311–312 |
| `OUTD` | [`outd.md`](outd.md) | 327–328 | 313–314 |
| `OTDR` | [`otdr.md`](otdr.md) | 329–330 | 315–316 |

### Progress rows to merge into `settings.md`

| File | PDF pages | Status |
| --- | --- | --- |
| `instructions/in-a-n-ind.md` | 309 | written |
| `instructions/in-r-c-ind.md` | 310–311 | written |
| `instructions/ini.md` | 312–313 | written |
| `instructions/inir.md` | 314–315 | written |
| `instructions/ind.md` | 316–317 | written |
| `instructions/indr.md` | 318–319 | written |
| `instructions/out-n-ind-a.md` | 320 | written |
| `instructions/out-c-ind-r.md` | 321–322 | written |
| `instructions/outi.md` | 323–324 | written |
| `instructions/otir.md` | 325–326 | written |
| `instructions/outd.md` | 327–328 | written |
| `instructions/otdr.md` | 329–330 | written |

### Page-coverage rows to merge into `settings.md`

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 308 | group divider (Input and Output Group) | `instructions/index.md` | written |
| 309 | full | `instructions/in-a-n-ind.md` | written |
| 310 | full | `instructions/in-r-c-ind.md` | written |
| 311 | full | `instructions/in-r-c-ind.md` | written |
| 312 | full | `instructions/ini.md` | written |
| 313 | full | `instructions/ini.md` | written |
| 314 | full | `instructions/inir.md` | written |
| 315 | full | `instructions/inir.md` | written |
| 316 | full | `instructions/ind.md` | written |
| 317 | full | `instructions/ind.md` | written |
| 318 | full | `instructions/indr.md` | written |
| 319 | full | `instructions/indr.md` | written |
| 320 | full | `instructions/out-n-ind-a.md` | written |
| 321 | full | `instructions/out-c-ind-r.md` | written |
| 322 | full | `instructions/out-c-ind-r.md` | written |
| 323 | full | `instructions/outi.md` | written |
| 324 | full | `instructions/outi.md` | written |
| 325 | full | `instructions/otir.md` | written |
| 326 | full | `instructions/otir.md` | written |
| 327 | full | `instructions/outd.md` | written |
| 328 | full | `instructions/outd.md` | written |
| 329 | full | `instructions/otdr.md` | written |
| 330 | full | `instructions/otdr.md` | written |

### `possibleTypos` summary (for `settings.md` Known oddities)

- PDF 309 (`IN A, (n)`): `4 MHz LT.` (should be `4 MHz E.T.`).
- PDF 310 (`IN r (C)`): Heading omits comma (`IN r (C)` vs Operands `r, (C)`).
- PDF 312 (`INI`): `otherwise it is reset.` (missing comma after `otherwise`).
- PDF 314 (`INIR`): `HL ← HL +1` (missing space), stray gap between `4` and `MHz E.T.` in `If B = 0` table, `I/O port of address 07h.` (extra `of`, period instead of colon).
- PDF 318 (`INDR`): Garbled Operation `(HL) ← (C), B ← 131, HL ← HL1` (should be `B ← B – 1, HL ← HL – 1`), stray gap between `4` and `MHz E.T.` in `If B ≠ 0` table.
- PDF 320 (`OUT (n), A`): Example prints `OUT (01h)` (missing `, A`).
- PDF 324 (`OUTI`): Example prints `100014` (missing comma before `and`) and `5914` instead of `1000h` and `59h`.
- PDF 326 (`OTIR`): `and memory locations contain the following data.` (period instead of colon).
- PDF 327 (`OUTD`): T States prints `16 (4, 5, 3. 4)` (period instead of comma).
- PDF 330 (`OTDR`): `and memory locations contain the following data.` (period instead of colon); `the HL register pair contain 0FFDh` (missing `s` on `contains`).

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py` on all 12 new `.md` files (expect `0 error(s), 0 warning(s)`).
2. Run `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on all 12 new `.md` files (expect `PASS` on all 12).
3. Spot-check the rendered PDF PNGs in `/tmp/z80-t56/` against the verbatim cards — especially `in-a-n-ind.md` (`4 MHz LT.`), `indr.md` (`B ← 131, HL ← HL1`), `outi.md` (`100014`/`5914`), and `outd.md` (`3. 4`).
4. Confirm `settings.md` and `instructions/index.md` are unmodified in `git diff`.

## Verification brake

- **2026-12-29 (PASS):** Fresh `/verify-simon` subagent `c_696a5b27b9cf95e0` audited `f892dea..3572132` and returned **`PASS`** (12/12 `check_instruction_cards.py` 0 errors/0 warnings, 12/12 `check_extract.py` PASS, visual PNG spot-check across PDF 308–330 confirmed).

## Code improvement opportunities

- None blocking; note that `INDR` (PDF 318) prints `When B is set to 0 prior to instruction execution, 256 bytes of data are input.` as a plain paragraph rather than a `Note:` box like `INIR`/`OTIR`/`OTDR` — kept faithful to the PDF.

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
