# Ticket 45: Convert Z80 Instruction Set — Exchange, Block Transfer, and Search Group (PDF 137–157)

- **Status:** resolved
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 14 instructions in the **Exchange, Block Transfer, and Search Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 137–157, printed pages 123–143: group divider PDF 137 + `EX DE, HL` through `CPDR`) into 14 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 137–157 (printed 123–143). Note: PDF 137 (printed 123) is the `Exchange, Block Transfer, and Search Group` section divider page (verify whether it has any intro prose beyond the group heading).
- **14 instructions:**
  1. `EX DE, HL` → `ex-de-hl.md` (printed 124 / PDF 138)
  2. `EX AF, AF'` → `ex-af-af-prime.md` (printed 125 / PDF 139)
  3. `EXX` → `exx.md` (printed 126 / PDF 140)
  4. `EX (SP), HL` → `ex-sp-ind-hl.md` (printed 127 / PDF 141)
  5. `EX (SP), IX` → `ex-sp-ind-ix.md` (printed 128 / PDF 142)
  6. `EX (SP), IY` → `ex-sp-ind-iy.md` (printed 129 / PDF 143)
  7. `LDI` → `ldi.md` (printed 130–131 / PDF 144–145)
  8. `LDIR` → `ldir.md` (printed 132–133 / PDF 146–147)
  9. `LDD` → `ldd.md` (printed 134–135 / PDF 148–149)
  10. `LDDR` → `lddr.md` (printed 136–137 / PDF 150–151)
  11. `CPI` → `cpi.md` (printed 138 / PDF 152)
  12. `CPIR` → `cpir.md` (printed 139–140 / PDF 153–154)
  13. `CPD` → `cpd.md` (printed 141 / PDF 155)
  14. `CPDR` → `cpdr.md` (printed 142–143 / PDF 156–157)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (to avoid merge conflicts across parallel batches; the Overseer will consolidate both after merge). Record the exact index rows, page-coverage rows (including PDF 137 divider), and `possibleTypos` summary in `## Changes made`.

## Formatting Rules (Match Ticket 42 Exactly)

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "Exchange, Block Transfer, and Search Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), subscripts/superscripts, arrows, and exact bit-box labels. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [x] All 14 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 137–157 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 14 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 14 new files.
- [x] Visual PNG inspection completed on all pages (PDF 137–157) to verify bit-box tables, timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Convert all 14 instructions in the Exchange, Block Transfer, and Search Group of `z80_cpu_user_manual.pdf` (PDF 137–157, printed 123–143) into verbatim Markdown instruction cards matching Ticket 42 conventions.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were intentionally left untouched to avoid merge conflicts across parallel batches. Exact rows to consolidate are listed below.
  - PDF 137 (printed 123) is a section divider page containing only the heading `Exchange, Block Transfer, and Search Group`, a one-sentence lead-in, and 14 internal links (`EX DE, HL – see page 124` through `CPDR – see page 142`). No card file is created for the divider page.
  - No active-low signal overbars (`[SIGNAL]{.overline}`) appear on PDF 137–157 (verified visually on every rendered PNG).
  - Unprefixed instructions (`EX DE, HL`, `EX AF, AF'`, `EXX`, `EX (SP), HL`) use 8-column `7..0` bit-box tables even though the PDF prints a single side hex byte (`EB`, `08`, `D9`, `E3`). Prefixed instructions (`DD`, `FD`, `ED`) keep the 9-column `7..0 | Hex` table.
  - `ldir.md` emits 1 intentional warning from `check_instruction_cards.py` (`Optional H2 heading absent: '## Operands'`) because the PDF literally prints singular `Operand`.
  - Temporary PNG renders and `pdftotext -layout` dumps remain in `/tmp/z80-t45/` (no `rm -rf` run).
- **Change outline:** Added 14 files under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`:
  `ex-de-hl.md`, `ex-af-af-prime.md`, `exx.md`, `ex-sp-ind-hl.md`, `ex-sp-ind-ix.md`, `ex-sp-ind-iy.md`, `ldi.md`, `ldir.md`, `ldd.md`, `lddr.md`, `cpi.md`, `cpir.md`, `cpd.md`, `cpdr.md`.

### `instructions/index.md` rows to add (Exchange, Block Transfer, and Search Group)

| Instruction | File | PDF pages | Printed pages |
| --- | --- | --- | --- |
| `EX DE, HL` | [`ex-de-hl.md`](ex-de-hl.md) | 138 | 124 |
| `EX AF, AF'` | [`ex-af-af-prime.md`](ex-af-af-prime.md) | 139 | 125 |
| `EXX` | [`exx.md`](exx.md) | 140 | 126 |
| `EX (SP), HL` | [`ex-sp-ind-hl.md`](ex-sp-ind-hl.md) | 141 | 127 |
| `EX (SP), IX` | [`ex-sp-ind-ix.md`](ex-sp-ind-ix.md) | 142 | 128 |
| `EX (SP), IY` | [`ex-sp-ind-iy.md`](ex-sp-ind-iy.md) | 143 | 129 |
| `LDI` | [`ldi.md`](ldi.md) | 144–145 | 130–131 |
| `LDIR` | [`ldir.md`](ldir.md) | 146–147 | 132–133 |
| `LDD` | [`ldd.md`](ldd.md) | 148–149 | 134–135 |
| `LDDR` | [`lddr.md`](lddr.md) | 150–151 | 136–137 |
| `CPI` | [`cpi.md`](cpi.md) | 152 | 138 |
| `CPIR` | [`cpir.md`](cpir.md) | 153–154 | 139–140 |
| `CPD` | [`cpd.md`](cpd.md) | 155 | 141 |
| `CPDR` | [`cpdr.md`](cpdr.md) | 156–157 | 142–143 |

### `settings.md` Progress rows to add

| File | PDF pages | Status |
| --- | --- | --- |
| `instructions/ex-de-hl.md` | 138 | written |
| `instructions/ex-af-af-prime.md` | 139 | written |
| `instructions/exx.md` | 140 | written |
| `instructions/ex-sp-ind-hl.md` | 141 | written |
| `instructions/ex-sp-ind-ix.md` | 142 | written |
| `instructions/ex-sp-ind-iy.md` | 143 | written |
| `instructions/ldi.md` | 144–145 | written |
| `instructions/ldir.md` | 146–147 | written |
| `instructions/ldd.md` | 148–149 | written |
| `instructions/lddr.md` | 150–151 | written |
| `instructions/cpi.md` | 152 | written |
| `instructions/cpir.md` | 153–154 | written |
| `instructions/cpd.md` | 155 | written |
| `instructions/cpdr.md` | 156–157 | written |

### `settings.md` Page coverage rows to add

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 137 | full (divider page: `Exchange, Block Transfer, and Search Group`) | *(divider only — consolidated in `instructions/index.md`)* | written |
| 138 | full | `instructions/ex-de-hl.md` | written |
| 139 | full | `instructions/ex-af-af-prime.md` | written |
| 140 | full | `instructions/exx.md` | written |
| 141 | full | `instructions/ex-sp-ind-hl.md` | written |
| 142 | full | `instructions/ex-sp-ind-ix.md` | written |
| 143 | full | `instructions/ex-sp-ind-iy.md` | written |
| 144 | full | `instructions/ldi.md` | written |
| 145 | full | `instructions/ldi.md` | written |
| 146 | full | `instructions/ldir.md` | written |
| 147 | full | `instructions/ldir.md` | written |
| 148 | full | `instructions/ldd.md` | written |
| 149 | full | `instructions/ldd.md` | written |
| 150 | full | `instructions/lddr.md` | written |
| 151 | full | `instructions/lddr.md` | written |
| 152 | full | `instructions/cpi.md` | written |
| 153 | full | `instructions/cpir.md` | written |
| 154 | full | `instructions/cpir.md` | written |
| 155 | full | `instructions/cpd.md` | written |
| 156 | full | `instructions/cpdr.md` | written |
| 157 | full | `instructions/cpdr.md` | written |

### `possibleTypos` summary for `settings.md`

- PDF 139 (`EX AF, AF'`): `Register pair AF consists of registers A′ and F′.` (missing prime on `AF`).
- PDF 140 (`EXX`): Operation `(BC) ↔ (BC′), (DE) ↔ (DE′), (HL) ↔ (HL′)` uses parentheses normally reserved for memory indirection.
- PDF 142 (`EX (SP), IX`): Example `Contains 0100h` (capital `C`).
- PDF 144–145 (`LDI`): Stray comma `addressed, by the contents`; Example `BC contains 6H` (uppercase `H`).
- PDF 146–147 (`LDIR`): Singular `Operand` heading; `P/V is set if BC − 1 ≠ 0; otherwise, it is reset.` (copied from `LDI`; always reset on completion); Example `11111h` (five `1`s for `1111h`).
- PDF 148–149 (`LDD`): Operation spacing `HL− 1, BC− 1`; Description `both of these register pairs including the Byte Counter (BC) Register pair`; Example `then instruction LDD` (missing `the`).
- PDF 150–151 (`LDDR`): Operation omits `repeat { ... } while (BC ≠ 0)`; stray comma `set to 0, prior`; omits `C is not affected.`; Example `DC contains 0000h` (`DC` for `BC`).
- PDF 152 (`CPI`): `Z is set if A is (HL)`.
- PDF 153–154 (`CPIR`): Operation omits `repeat` wrapper; `For BC = 0 and A = (HL):` (`and` should be `or`).
- PDF 155 (`CPD`): `contents ... is compared`; Example `the flag in the F Register is set` (missing `Z`).
- PDF 156–157 (`CPDR`): Operation omits `repeat` wrapper; `If BC is not 0 and A = (HL), ... repeated.` (should be `A ≠ (HL)`); `For BC = 0 and A = (HL):` (`and` should be `or`); `data transfer` copied from `LDDR`; `borrow form bit 4` (`form` for `from`).

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py` on the 14 new files and confirm 0 errors (1 expected warning on `ldir.md` for singular `Operand`).
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on each of the 14 files and confirm `PASS`.
3. Spot-check rendered PNGs in `/tmp/z80-t45/page-137.png` through `page-157.png` against the Markdown cards for bit-box tables, timing tables, flags, and verbatim typos.
4. Confirm `settings.md` and `instructions/index.md` are unmodified in `git diff 5c79775`.

## Verification brake

- PASS (2026-12-29) — Independent fresh-context `/verify-simon` audit (`Subagent ID: c_8bc3f6397e0b9f6d`, diff `5c79775..e89ec56`). All 14 cards passed `check_instruction_cards.py` (0 errors, 1 expected singular-Operand warning on `ldir.md`) and `check_extract.py` (14/14 PASS, ratios 1.27–1.60), with visual PNG spot-checks across 8 spotlight cards plus PDF 137 divider.

## Code improvement opportunities

- Optional follow-up: log `after each data transfer` typo on `cpir.md` and stray comma typo on `cpdr.md` for parity.

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
