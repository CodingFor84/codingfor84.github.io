# Ticket 46: Convert Z80 Instruction Set — 8-Bit Arithmetic Group (PDF 158–185)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 17 instructions in the **8-Bit Arithmetic Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 158–185, printed pages 144–171: group divider PDF 158 + `ADD A, r` through `DEC m`) into 17 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 158–185 (printed 144–171). Note: PDF 158 (printed 144) is the `8-Bit Arithmetic Group` section divider page (verify whether it has any intro prose beyond the group heading).
- **17 instructions:**
  1. `ADD A, r` → `add-a-r.md` (printed 145–146 / PDF 159–160)
  2. `ADD A, n` → `add-a-n.md` (printed 147 / PDF 161)
  3. `ADD A, (HL)` → `add-a-hl-ind.md` (printed 148 / PDF 162)
  4. `ADD A, (IX+d)` → `add-a-ix-d.md` (printed 149 / PDF 163)
  5. `ADD A, (IY+d)` → `add-a-iy-d.md` (printed 150 / PDF 164)
  6. `ADC A, s` → `adc-a-s.md` (printed 151–152 / PDF 165–166)
  7. `SUB s` → `sub-s.md` (printed 153–154 / PDF 167–168)
  8. `SBC A, s` → `sbc-a-s.md` (printed 155–156 / PDF 169–170)
  9. `AND s` → `and-s.md` (printed 157–158 / PDF 171–172)
  10. `OR s` → `or-s.md` (printed 159–160 / PDF 173–174)
  11. `XOR s` → `xor-s.md` (printed 161–162 / PDF 175–176)
  12. `CP s` → `cp-s.md` (printed 163–164 / PDF 177–178)
  13. `INC r` → `inc-r.md` (printed 165–166 / PDF 179–180)
  14. `INC (HL)` → `inc-hl-ind.md` (printed 167 / PDF 181)
  15. `INC (IX+d)` → `inc-ix-d.md` (printed 168 / PDF 182)
  16. `INC (IY+d)` → `inc-iy-d.md` (printed 169 / PDF 183)
  17. `DEC m` → `dec-m.md` (printed 170–171 / PDF 184–185)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (to avoid merge conflicts across parallel batches; the Overseer will consolidate both after merge). Record the exact index rows, page-coverage rows (including PDF 158 divider), and `possibleTypos` summary in `## Changes made`.

## Formatting Rules (Match Ticket 42 Exactly)

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "8-Bit Arithmetic Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Note: multi-variant cards (`ADC A, s`, `SUB s`, `SBC A, s`, `AND s`, `OR s`, `XOR s`, `CP s`, `DEC m`) may contain multiple timing rows or bit-box layouts — check rendered PNGs carefully and represent them faithfully (two blank lines between consecutive Markdown tables).
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), subscripts/superscripts, arrows, and exact bit-box labels. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 17 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 158–185 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 17 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 17 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 158–185) to verify bit-box tables, timing tables, flags, and overbars.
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
