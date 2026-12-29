# Ticket 50: Convert Z80 Instruction Set — Rotate and Shift Group (PDF 218–255)

- **Status:** ready
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert all 16 instructions in the **Rotate and Shift Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 218–255, printed pages 204–241: group divider PDF 218 + `RLCA` through `RRD`) into 16 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` (plus any cropped bit-flow SVG diagrams under `source-material/verbatim-extracts/z80_cpu_user_manual/images/`).

## Scope & Files

- **PDF range:** PDF 218–255 (printed 204–241). Note: PDF 218 (printed 204) is the `Rotate and Shift Group` divider page.
- **16 instructions:**
  1. `RLCA` → `rlca.md` (printed 205–206 / PDF 219–220)
  2. `RLA` → `rla.md` (printed 207–208 / PDF 221–222)
  3. `RRCA` → `rrca.md` (printed 209–210 / PDF 223–224)
  4. `RRA` → `rra.md` (printed 211–212 / PDF 225–226)
  5. `RLC r` → `rlc-r.md` (printed 213–214 / PDF 227–228)
  6. `RLC (HL)` → `rlc-hl-ind.md` (printed 215–216 / PDF 229–230)
  7. `RLC (IX+d)` → `rlc-ix-d.md` (printed 217–218 / PDF 231–232)
  8. `RLC (IY+d)` → `rlc-iy-d.md` (printed 219–220 / PDF 233–234)
  9. `RL m` → `rl-m.md` (printed 221–223 / PDF 235–237)
  10. `RRC m` → `rrc-m.md` (printed 224–226 / PDF 238–240)
  11. `RR m` → `rr-m.md` (printed 227–229 / PDF 241–243)
  12. `SLA m` → `sla-m.md` (printed 230–232 / PDF 244–246)
  13. `SRA m` → `sra-m.md` (printed 233–235 / PDF 247–249)
  14. `SRL m` → `srl-m.md` (printed 236–237 / PDF 250–251)
  15. `RLD` → `rld.md` (printed 238–239 / PDF 252–253)
  16. `RRD` → `rrd.md` (printed 240–241 / PDF 254–255)
- **Bit-flow / rotation diagrams:** Many Rotate and Shift cards include a small drawn bit-flow diagram under `## Operation` (showing bit 7 → CY → bit 0, etc.). Crop each drawn diagram cleanly to `source-material/verbatim-extracts/z80_cpu_user_manual/images/op-<slug>.svg` (e.g., `../images/op-rlca.svg`) using `crop_figure.py --bbox` (verify valid XML, `viewBox`, white background `<rect>`, zero `<image>`, and no clipped labels or header bleed).
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (parallel batches are running; record exact index rows, page-coverage rows including PDF 218 divider, SVG diagram list, and `possibleTypos` summary in `## Changes made`).

## Formatting Rules

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "Rotate and Shift Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), arrows, bit-box tables, rotation diagrams, timing tables, and exact source typos. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [ ] All 16 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 218–255 completely with zero dropped content.
- [ ] All drawn bit-flow/rotation diagrams cropped cleanly to `source-material/verbatim-extracts/z80_cpu_user_manual/images/op-<slug>.svg` and embedded via `![...](../images/op-<slug>.svg)`.
- [ ] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 16 new files.
- [ ] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 16 new files.
- [ ] Visual PNG inspection completed on all pages (PDF 218–255) to verify bit-box tables, rotation diagrams, timing tables, flags, and overbars.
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
