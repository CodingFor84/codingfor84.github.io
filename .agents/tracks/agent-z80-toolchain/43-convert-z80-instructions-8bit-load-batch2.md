# Ticket 43: Convert Z80 Instruction Set — 8-Bit Load Group Batch 2 (PDF 97–111)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert the remaining 14 instructions in the **8-Bit Load Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 97–111, printed pages 83–97: `LD (IY+d), r` through `LD R, A`) into 14 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 97–111 (printed 83–97), 14 instructions:
  1. `LD (IY+d), r` → `ld-iy-d-r.md` (printed 83–84 / PDF 97–98)
  2. `LD (HL), n` → `ld-hl-ind-n.md` (printed 85 / PDF 99)
  3. `LD (IX+d), n` → `ld-ix-d-n.md` (printed 86 / PDF 100)
  4. `LD (IY+d), n` → `ld-iy-d-n.md` (printed 87 / PDF 101)
  5. `LD A, (BC)` → `ld-a-bc-ind.md` (printed 88 / PDF 102)
  6. `LD A, (DE)` → `ld-a-de-ind.md` (printed 89 / PDF 103)
  7. `LD A, (nn)` → `ld-a-nn-ind.md` (printed 90 / PDF 104)
  8. `LD (BC), A` → `ld-bc-ind-a.md` (printed 91 / PDF 105)
  9. `LD (DE), A` → `ld-de-ind-a.md` (printed 92 / PDF 106)
  10. `LD (nn), A` → `ld-nn-ind-a.md` (printed 93 / PDF 107)
  11. `LD A, I` → `ld-a-i.md` (printed 94 / PDF 108)
  12. `LD A, R` → `ld-a-r.md` (printed 95 / PDF 109)
  13. `LD I, A` → `ld-i-a.md` (printed 96 / PDF 110)
  14. `LD R, A` → `ld-r-a.md` (printed 97 / PDF 111)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (to avoid merge conflicts across parallel batches; the Overseer will consolidate both after merge). Record the exact index rows, page-coverage rows, and `possibleTypos` summary in `## Changes made`.

## Formatting Rules (Match Ticket 42 Exactly)

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "8-Bit Load Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), subscripts/superscripts, arrows, and exact bit-box labels. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 14 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 97–111 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 14 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 14 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 97–111) to verify bit-box tables, timing tables, flags, and overbars.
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
