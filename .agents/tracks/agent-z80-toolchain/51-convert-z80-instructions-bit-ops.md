# Ticket 51: Convert Z80 Instruction Set — Bit Set, Reset, and Test Group (PDF 256–274)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 9 instructions in the **Bit Set, Reset, and Test Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 256–274, printed pages 242–260: group divider PDF 256 + `BIT b, r` through `RES b, m`) into 9 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 256–274 (printed 242–260). Note: PDF 256 (printed 242) is the `Bit Set, Reset, and Test Group` divider page.
- **9 instructions:**
  1. `BIT b, r` → `bit-b-r.md` (printed 243–244 / PDF 257–258)
  2. `BIT b, (HL)` → `bit-b-hl-ind.md` (printed 245–246 / PDF 259–260)
  3. `BIT b, (IX+d)` → `bit-b-ix-d.md` (printed 247–248 / PDF 261–262)
  4. `BIT b, (IY+d)` → `bit-b-iy-d.md` (printed 249–250 / PDF 263–264)
  5. `SET b, r` → `set-b-r.md` (printed 251–252 / PDF 265–266)
  6. `SET b, (HL)` → `set-b-hl-ind.md` (printed 253–254 / PDF 267–268)
  7. `SET b, (IX+d)` → `set-b-ix-d.md` (printed 255–256 / PDF 269–270)
  8. `SET b, (IY+d)` → `set-b-iy-d.md` (printed 257–258 / PDF 271–272)
  9. `RES b, m` → `res-b-m.md` (printed 259–260 / PDF 273–274)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, page-coverage rows including PDF 256 divider, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "Bit Set, Reset, and Test Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}` — watch for overbarred `r_b` or `Z ← r_b` in `BIT` Operation!), subscripts/superscripts, arrows, bit-box tables, timing tables, and exact source typos. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 9 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 256–274 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 9 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 9 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 256–274) to verify bit-box tables, timing tables, flags, and overbars.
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
