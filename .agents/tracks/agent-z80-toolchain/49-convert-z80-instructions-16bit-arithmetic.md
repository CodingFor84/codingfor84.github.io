# Ticket 49: Convert Z80 Instruction Set — 16-Bit Arithmetic Group (PDF 201–217)

- **Status:** ready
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

- [ ] All 11 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 201–217 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 11 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 11 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 201–217) to verify bit-box tables, timing tables, flags, and overbars.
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
