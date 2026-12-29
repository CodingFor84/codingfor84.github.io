# Ticket 49: Convert Z80 Instruction Set — 16-Bit Arithmetic Group (PDF 201–217)

- **Status:** resolved
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 11 instructions in the **16-Bit Arithmetic Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 201–217, printed pages 187–203: group divider PDF 201 + `ADD HL, ss` through `DEC IY`) into 11 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 201–217 (printed 187–203). Note: PDF 201 (printed 187) is the `16-Bit Arithmetic Group` divider page.
- **11 instructions:**
  1. `ADD HL, ss` → `add-hl-ss.md` (printed 188–189 / PDF 202–203)
  2. `ADC HL, ss` → `adc-hl-ss.md` (printed 190–191 / PDF 204–205)
  3. `SBC HL, ss` → `sbc-hl-ss.md` (printed 192–193 / PDF 206–207)
  4. `ADD IX, pp` → `add-ix-pp.md` (printed 194–195 / PDF 208–209)
  5. `ADD IY, rr` → `add-iy-rr.md` (printed 196–197 / PDF 210–211)
  6. `INC ss` → `inc-ss.md` (printed 198 / PDF 212)
  7. `INC IX` → `inc-ix.md` (printed 199 / PDF 213)
  8. `INC IY` → `inc-iy.md` (printed 200 / PDF 214)
  9. `DEC ss` → `dec-ss.md` (printed 201 / PDF 215)
  10. `DEC IX` → `dec-ix.md` (printed 202 / PDF 216)
  11. `DEC IY` → `dec-iy.md` (printed 203 / PDF 217)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, page-coverage rows including PDF 201 divider, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "16-Bit Arithmetic Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), arrows, bit-box tables, timing tables, and exact source typos. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [x] All 11 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 201–217 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 11 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 11 new files.
- [x] Visual PNG inspection completed on all pages (PDF 201–217) to verify bit-box tables, timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Convert all 11 instructions in the Z80 **16-Bit Arithmetic Group** (`z80_cpu_user_manual.pdf`, PDF 201–217 / printed 187–203) into verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were left untouched per parallel-batch rules; exact rows to merge during consolidation are recorded below.
  - All 17 rendered page PNGs (PDF 201–217, `pdftoppm -png -r 150`) were visually inspected. No active-low signal overbars appear on PDF 201–217.
  - Unprefixed instructions (`ADD HL, ss`, `INC ss`, `DEC ss`) use 8-column `7..0` bit-box tables; prefixed instructions (`ED`, `DD`, `FD`) use 9-column `7..0 | Hex` tables matching the PDF side hex labels.
  - `## Operands` (plural) vs `## Operand` (singular) matches the PDF exactly (`Operands` on `ADD`/`ADC`/`SBC`; `Operand` on `INC`/`DEC`).
  - Temporary renders and layout text remain in `/tmp/z80-t49/` (no `rm -rf`).
- **Change outline:**
  - Added 11 cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`:
    `add-hl-ss.md`, `adc-hl-ss.md`, `sbc-hl-ss.md`, `add-ix-pp.md`, `add-iy-rr.md`, `inc-ss.md`, `inc-ix.md`, `inc-iy.md`, `dec-ss.md`, `dec-ix.md`, `dec-iy.md`.
- **Index rows for `instructions/index.md` (16-Bit Arithmetic Group, PDF 201–217 / printed 187–203):**
  ```markdown
  | [ADD HL, ss](add-hl-ss.md) | `HL ← HL + ss` | 188–189 | 202–203 |
  | [ADC HL, ss](adc-hl-ss.md) | `HL ← HL + ss + CY` | 190–191 | 204–205 |
  | [SBC HL, ss](sbc-hl-ss.md) | `HL ← HL – ss – CY` | 192–193 | 206–207 |
  | [ADD IX, pp](add-ix-pp.md) | `IX ← IX + pp` | 194–195 | 208–209 |
  | [ADD IY, rr](add-iy-rr.md) | `IY ← IY + rr` | 196–197 | 210–211 |
  | [INC ss](inc-ss.md) | `ss ← ss + 1` | 198 | 212 |
  | [INC IX](inc-ix.md) | `IX ← IX + 1` | 199 | 213 |
  | [INC IY](inc-iy.md) | `IY ← IY + 1` | 200 | 214 |
  | [DEC ss](dec-ss.md) | `ss ← ss – 1` | 201 | 215 |
  | [DEC IX](dec-ix.md) | `IX ← IX – 1` | 202 | 216 |
  | [DEC IY](dec-iy.md) | `IY ← IY– 1` | 203 | 217 |
  ```
- **Progress rows for `settings.md`:**
  ```markdown
  | `instructions/add-hl-ss.md` | 202–203 | written |
  | `instructions/adc-hl-ss.md` | 204–205 | written |
  | `instructions/sbc-hl-ss.md` | 206–207 | written |
  | `instructions/add-ix-pp.md` | 208–209 | written |
  | `instructions/add-iy-rr.md` | 210–211 | written |
  | `instructions/inc-ss.md` | 212 | written |
  | `instructions/inc-ix.md` | 213 | written |
  | `instructions/inc-iy.md` | 214 | written |
  | `instructions/dec-ss.md` | 215 | written |
  | `instructions/dec-ix.md` | 216 | written |
  | `instructions/dec-iy.md` | 217 | written |
  ```
- **Page-coverage rows for `settings.md` (including PDF 201 divider):**
  ```markdown
  | 201 | group divider (16-Bit Arithmetic Group) | `instructions/index.md` | written |
  | 202 | full | `instructions/add-hl-ss.md` | written |
  | 203 | full | `instructions/add-hl-ss.md` | written |
  | 204 | full | `instructions/adc-hl-ss.md` | written |
  | 205 | full | `instructions/adc-hl-ss.md` | written |
  | 206 | full | `instructions/sbc-hl-ss.md` | written |
  | 207 | full | `instructions/sbc-hl-ss.md` | written |
  | 208 | full | `instructions/add-ix-pp.md` | written |
  | 209 | full | `instructions/add-ix-pp.md` | written |
  | 210 | full | `instructions/add-iy-rr.md` | written |
  | 211 | full | `instructions/add-iy-rr.md` | written |
  | 212 | full | `instructions/inc-ss.md` | written |
  | 213 | full | `instructions/inc-ix.md` | written |
  | 214 | full | `instructions/inc-iy.md` | written |
  | 215 | full | `instructions/dec-ss.md` | written |
  | 216 | full | `instructions/dec-ix.md` | written |
  | 217 | full | `instructions/dec-iy.md` | written |
  ```
- **`possibleTypos` summary (preserved verbatim in cards):**
  - `add-ix-pp.md` (PDF 208–209): Register Pair table header printed as `ss` instead of `pp`; Example prints `333h` (missing digit; `3333h + 5555h = 8888h`, whereas `0333h + 5555h = 5888h`).
  - `add-iy-rr.md` (PDF 210–211): Register Pair table header printed as `ss` instead of `rr`; Example prints `333h` and `555h` (missing digits; `3333h + 5555h = 8888h`, whereas `0333h + 0555h = 0888h`).
  - `inc-ss.md` (PDF 212): Example reads `If the register pair contains 1000h` (omits `HL`).
  - `inc-iy.md` (PDF 214): Example reads `If the index register contains 2977h` (omits `IY`).
  - `dec-ss.md` (PDF 215): Example reads `an DEC HL instruction` (`an` instead of `a`).
  - `dec-iy.md` (PDF 217): Operation reads `IY ← IY– 1` (missing space before en-dash).

## Verification brake

- **Date:** 2026-12-29
- **Subagent ID:** `c_324141b38b22bd0f` (fresh `/verify-simon`, Model: unknown)
- **Diff audited:** `0e50d9b..6493f4f`
- **Verdict:** **PASS** — 11/11 `check_instruction_cards.py` PASS (0 errors, 0 warnings), 11/11 `check_extract.py` PASS, all 17 PDF PNGs (201–217) visually audited including bit-box tables, register-pair encodings, timing tables, condition bits, and verbatim source typos.

## Code improvement opportunities

- None.

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
