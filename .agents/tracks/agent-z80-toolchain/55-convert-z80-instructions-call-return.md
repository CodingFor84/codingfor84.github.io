# Ticket 55: Convert Z80 Instruction Set — Call and Return Group (PDF 294–307)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 7 instructions in the **Call and Return Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 294–307, printed pages 280–293: group divider PDF 294 + `CALL nn` through `RST p`) into 7 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 294–307 (printed 280–293). Note: PDF 294 (printed 280) is the `Call and Return Group` divider page.
- **7 instructions:**
  1. `CALL nn` → `call-nn.md` (printed 281–282 / PDF 295–296)
  2. `CALL cc, nn` → `call-cc-nn.md` (printed 283–284 / PDF 297–298)
  3. `RET` → `ret.md` (printed 285 / PDF 299)
  4. `RET cc` → `ret-cc.md` (printed 286–287 / PDF 300–301)
  5. `RETI` → `reti.md` (printed 288–289 / PDF 302–303)
  6. `RETN` → `retn.md` (printed 290–291 / PDF 304–305)
  7. `RST p` → `rst-p.md` (printed 292–293 / PDF 306–307)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, progress rows, page-coverage rows including PDF 294 divider, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "Call and Return Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) carefully for overbars (`[SIGNAL]{.overline}` — especially on `RETI`/`RETN`), arrows, bit-box tables, conditional timing tables, any example diagrams, and exact source typos. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 7 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 294–307 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 7 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 7 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 294–307) to verify bit-box tables, conditional timing tables, flags, and overbars.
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
