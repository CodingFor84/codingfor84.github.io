# Ticket 54: Convert Z80 Instruction Set — Jump Group (PDF 275–293)

- **Status:** ready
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

- [ ] All 11 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 275–293 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 11 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 11 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 275–293) to verify bit-box tables, conditional timing tables, flags, and overbars.
- [ ] `settings.md` and `instructions/index.md` left untouched; index rows + progress rows + page-coverage rows + typos recorded in `## Changes made`.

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
