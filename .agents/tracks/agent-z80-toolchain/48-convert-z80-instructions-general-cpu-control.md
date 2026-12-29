# Ticket 48: Convert Z80 Instruction Set — General-Purpose Arithmetic and CPU Control Groups (PDF 186–200)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 12 instructions in the **General-Purpose Arithmetic and CPU Control Groups** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 186–200, printed pages 172–186: group divider PDF 186 + `DAA` through `IM 2`) into 12 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 186–200 (printed 172–186). Note: PDF 186 (printed 172) is the group divider page (verify whether it has any intro prose beyond the group heading).
- **12 instructions:**
  1. `DAA` → `daa.md` (printed 173–174 / PDF 187–188)
  2. `CPL` → `cpl.md` (printed 175 / PDF 189)
  3. `NEG` → `neg.md` (printed 176–177 / PDF 190–191)
  4. `CCF` → `ccf.md` (printed 178 / PDF 192)
  5. `SCF` → `scf.md` (printed 179 / PDF 193)
  6. `NOP` → `nop.md` (printed 180 / PDF 194)
  7. `HALT` → `halt.md` (printed 181 / PDF 195)
  8. `DI` → `di.md` (printed 182 / PDF 196)
  9. `EI` → `ei.md` (printed 183 / PDF 197)
  10. `IM 0` → `im-0.md` (printed 184 / PDF 198)
  11. `IM 1` → `im-1.md` (printed 185 / PDF 199)
  12. `IM 2` → `im-2.md` (printed 186 / PDF 200)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, page-coverage rows including PDF 186 divider, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "General-Purpose Arithmetic and CPU Control Groups"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans; for complex multi-level tables (e.g., `DAA` conversion table on PDF 187–188 if it needs rowspans), use raw HTML `<table>` with HTML formatting inside cells.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}` — watch for `[HALT]{.overline}`, `[INT]{.overline}`, `[NMI]{.overline}`, `[RESET]{.overline}`, `[M1]{.overline}`, `[IORQ]{.overline}` on `HALT`/`DI`/`EI`/`IM 0–2`!), arrows, tables, and exact bit-box labels. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 12 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 186–200 completely with zero dropped content.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 12 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 12 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 186–200) to verify bit-box tables, DAA table, timing tables, flags, and active-low overbars.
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
