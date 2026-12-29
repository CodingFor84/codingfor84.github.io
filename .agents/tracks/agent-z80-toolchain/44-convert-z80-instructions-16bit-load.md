# Ticket 44: Convert Z80 Instruction Set — 16-Bit Load Group (PDF 112–136)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 20 instructions in the **16-Bit Load Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 112–136, printed pages 98–122: group divider PDF 112 + `LD dd, nn` through `POP IY`) into 20 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 112–136 (printed 98–122). Note: PDF 112 (printed 98) is the `16-Bit Load Group` section divider page (verify whether it has any intro prose beyond the group heading).
- **20 instructions:**
  1. `LD dd, nn` → `ld-dd-nn.md` (printed 99 / PDF 113)
  2. `LD IX, nn` → `ld-ix-nn.md` (printed 100 / PDF 114)
  3. `LD IY, nn` → `ld-iy-nn.md` (printed 101 / PDF 115)
  4. `LD HL, (nn)` → `ld-hl-nn-ind.md` (printed 102 / PDF 116)
  5. `LD dd, (nn)` → `ld-dd-nn-ind.md` (printed 103–104 / PDF 117–118)
  6. `LD IX, (nn)` → `ld-ix-nn-ind.md` (printed 105 / PDF 119)
  7. `LD IY, (nn)` → `ld-iy-nn-ind.md` (printed 106 / PDF 120)
  8. `LD (nn), HL` → `ld-nn-ind-hl.md` (printed 107 / PDF 121)
  9. `LD (nn), dd` → `ld-nn-ind-dd.md` (printed 108–109 / PDF 122–123)
  10. `LD (nn), IX` → `ld-nn-ind-ix.md` (printed 110 / PDF 124)
  11. `LD (nn), IY` → `ld-nn-ind-iy.md` (printed 111 / PDF 125)
  12. `LD SP, HL` → `ld-sp-hl.md` (printed 112 / PDF 126)
  13. `LD SP, IX` → `ld-sp-ix.md` (printed 113 / PDF 127)
  14. `LD SP, IY` → `ld-sp-iy.md` (printed 114 / PDF 128)
  15. `PUSH qq` → `push-qq.md` (printed 115–116 / PDF 129–130)
  16. `PUSH IX` → `push-ix.md` (printed 117 / PDF 131)
  17. `PUSH IY` → `push-iy.md` (printed 118 / PDF 132)
  18. `POP qq` → `pop-qq.md` (printed 119–120 / PDF 133–134)
  19. `POP IX` → `pop-ix.md` (printed 121 / PDF 135)
  20. `POP IY` → `pop-iy.md` (printed 122 / PDF 136)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (to avoid merge conflicts across parallel batches; the Overseer will consolidate both after merge). Record the exact index rows, page-coverage rows (including PDF 112 divider), and `possibleTypos` summary in `## Changes made`.

## Formatting Rules (Match Ticket 42 Exactly)

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "16-Bit Load Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), subscripts/superscripts, arrows, and exact bit-box labels. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 20 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 112–136 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 20 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 20 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 112–136) to verify bit-box tables, timing tables, flags, and overbars.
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
