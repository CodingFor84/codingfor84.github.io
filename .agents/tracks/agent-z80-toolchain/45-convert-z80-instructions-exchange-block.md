# Ticket 45: Convert Z80 Instruction Set — Exchange, Block Transfer, and Search Group (PDF 137–157)

- **Status:** ready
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

- [ ] All 14 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 137–157 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 14 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 14 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 137–157) to verify bit-box tables, timing tables, flags, and overbars.
- [ ] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made

*(To be filled by implementer.)*

## Verification brake

*(To be filled by fresh `/verify-simon` subagent.)*

## Code improvement opportunities

*(To be filled by verifier if any.)*

## Completion checklist (do not skip)

- [ ] All acceptance criteria met and checked off individually
- [ ] Independent `/verify-simon` `PASS` recorded
- [ ] Ready for Overseer merge & consolidation
