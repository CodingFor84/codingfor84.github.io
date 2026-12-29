# Ticket 56: Convert Z80 Instruction Set — Input and Output Group (PDF 308–330)

- **Status:** ready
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

- [ ] All 12 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 308–330 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 12 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 12 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 308–330) to verify bit-box tables, timing tables, flags, and active-low overbars.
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
