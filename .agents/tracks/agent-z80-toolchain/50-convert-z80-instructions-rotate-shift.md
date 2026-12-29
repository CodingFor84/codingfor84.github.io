# Ticket 50: Convert Z80 Instruction Set — Rotate and Shift Group (PDF 218–255)

- **Status:** resolved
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

- [x] All 16 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 218–255 completely with zero dropped content.
- [x] All drawn bit-flow/rotation diagrams cropped cleanly to `source-material/verbatim-extracts/z80_cpu_user_manual/images/op-<slug>.svg` (13 vector SVGs + 3 embedded-raster PNGs extracted cleanly via `pdfimages -png` to avoid `data:image` inside SVGs) and embedded via `![...](../images/op-<slug>.{svg,png})`.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 16 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 16 new files.
- [x] Visual PNG inspection completed on all pages (PDF 218–255) to verify bit-box tables, rotation diagrams, timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Convert all 16 Rotate and Shift Group instructions (PDF 218–255 / printed 204–241) into verbatim Markdown instruction reference cards with cropped bit-flow diagrams under `source-material/verbatim-extracts/z80_cpu_user_manual/`.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were intentionally left untouched (parallel batches running); exact rows are recorded below for Overseer consolidation.
  - **13 vector SVG diagrams + 3 embedded-raster PNG diagrams:** `pdfimages -list` revealed that 3 source diagrams are embedded raster images in the PDF (`RLA` PDF 221 object 685 `148×72`, `RRC m` PDF 238 object 737 `172×72`, `RR m` PDF 241 object 747 `138×72`). Exporting those 3 through `crop_figure.py` would embed `<image>` / `data:image` inside SVG, so they were extracted cleanly via `pdfimages -png` as `op-rla.png`, `op-rrc-m.png`, and `op-rr-m.png`. The other 13 drawn vector diagrams were cropped with `crop_figure.py --bbox` to valid SVGs with `viewBox`, white background `<rect>`, and zero `<image>` / `data:image` elements.
  - Unprefixed single-byte instructions (`RLCA`, `RLA`, `RRCA`, `RRA`) use 8-column `7..0` opcode tables (dropping the PDF side hex labels `07`, `17`, `0F`, `1F` per rule). All prefixed instructions (`CB`, `DD CB`, `FD CB`, `ED`) keep the 9-column `Hex` column.
  - Scratch files left in `/tmp/z80-t50/` (no `rm -rf`).
- **Change outline:**
  - Created 16 instruction cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`: `rlca.md`, `rla.md`, `rrca.md`, `rra.md`, `rlc-r.md`, `rlc-hl-ind.md`, `rlc-ix-d.md`, `rlc-iy-d.md`, `rl-m.md`, `rrc-m.md`, `rr-m.md`, `sla-m.md`, `sra-m.md`, `srl-m.md`, `rld.md`, `rrd.md`.
  - Created 13 cropped vector SVGs under `source-material/verbatim-extracts/z80_cpu_user_manual/images/`: `op-rlca.svg`, `op-rrca.svg`, `op-rra.svg`, `op-rlc-r.svg`, `op-rlc-hl-ind.svg`, `op-rlc-ix-d.svg`, `op-rlc-iy-d.svg`, `op-rl-m.svg`, `op-sla-m.svg`, `op-sra-m.svg`, `op-srl-m.svg`, `op-rld.svg`, `op-rrd.svg`.
  - Extracted 3 embedded raster PNGs under `source-material/verbatim-extracts/z80_cpu_user_manual/images/`: `op-rla.png`, `op-rrc-m.png`, `op-rr-m.png`.

### Index rows for `instructions/index.md` (Rotate and Shift Group)

| Instruction | File | Printed | PDF |
| --- | --- | --- | --- |
| `RLCA` | [rlca.md](rlca.md) | 205–206 | 219–220 |
| `RLA` | [rla.md](rla.md) | 207–208 | 221–222 |
| `RRCA` | [rrca.md](rrca.md) | 209–210 | 223–224 |
| `RRA` | [rra.md](rra.md) | 211–212 | 225–226 |
| `RLC r` | [rlc-r.md](rlc-r.md) | 213–214 | 227–228 |
| `RLC (HL)` | [rlc-hl-ind.md](rlc-hl-ind.md) | 215–216 | 229–230 |
| `RLC (IX+d)` | [rlc-ix-d.md](rlc-ix-d.md) | 217–218 | 231–232 |
| `RLC (IY+d)` | [rlc-iy-d.md](rlc-iy-d.md) | 219–220 | 233–234 |
| `RL m` | [rl-m.md](rl-m.md) | 221–223 | 235–237 |
| `RRC m` | [rrc-m.md](rrc-m.md) | 224–226 | 238–240 |
| `RR m` | [rr-m.md](rr-m.md) | 227–229 | 241–243 |
| `SLA m` | [sla-m.md](sla-m.md) | 230–232 | 244–246 |
| `SRA m` | [sra-m.md](sra-m.md) | 233–235 | 247–249 |
| `SRL m` | [srl-m.md](srl-m.md) | 236–237 | 250–251 |
| `RLD` | [rld.md](rld.md) | 238–239 | 252–253 |
| `RRD` | [rrd.md](rrd.md) | 240–241 | 254–255 |

### Page-coverage rows for `settings.md` (PDF 218–255)

- `218 | group divider (Rotate and Shift Group) | instructions/index.md | written`
- `219–220 | full | instructions/rlca.md | written`
- `221–222 | full | instructions/rla.md | written`
- `223–224 | full | instructions/rrca.md | written`
- `225–226 | full | instructions/rra.md | written`
- `227–228 | full | instructions/rlc-r.md | written`
- `229–230 | full | instructions/rlc-hl-ind.md | written`
- `231–232 | full | instructions/rlc-ix-d.md | written`
- `233–234 | full | instructions/rlc-iy-d.md | written`
- `235–237 | full | instructions/rl-m.md | written`
- `238–240 | full | instructions/rrc-m.md | written`
- `241–243 | full | instructions/rr-m.md | written`
- `244–246 | full | instructions/sla-m.md | written`
- `247–249 | full | instructions/sra-m.md | written`
- `250–251 | full | instructions/srl-m.md | written`
- `252–253 | full | instructions/rld.md | written`
- `254–255 | full | instructions/rrd.md | written`

### `possibleTypos` summary (preserved verbatim in cards)

- `rlca.md` (PDF 220): `the Accumulator and Carry flag contains:` (subject-verb mismatch).
- `rla.md` (PDF 221–222): repeated `Condition Bits Affected.` line inside section; `contains` subject-verb mismatch twice in Example.
- `rra.md` (PDF 226): `Carry Flag` vs `Carry flag` inconsistent capitalization.
- `rlc-ix-d.md` (PDF 232): `memory location 1022h` (should be `1002h`).
- `rlc-iy-d.md` (PDF 233–234): `(lY+d)` lowercase `l`; `memory location 1002h contain` (subject-verb mismatch).
- `rl-m.md` (PDF 235): `(lY+d)` lowercase `l`.
- `rrc-m.md` (PDF 238–239): `(lY+d)` lowercase `l`; `OE` (letter O instead of zero `0`) side hex label for `00001110` on `(HL)`, `(IX+d)`, `(IY+d)`.
- `rr-m.md`, `sla-m.md`, `sra-m.md`, `srl-m.md`: `(lY+d)` lowercase `l` in Operand prose.

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py` on the 16 new files under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
2. Run `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on each of the 16 files.
3. Confirm all 13 `op-*.svg` files parse as valid XML with `viewBox`, white background `<rect>`, and zero `<image>`/`data:image` elements, and confirm the 3 embedded-raster PNGs (`op-rla.png`, `op-rrc-m.png`, `op-rr-m.png`) render cleanly.
4. Spot-check rendered PDF pages 218–255 in `/tmp/z80-t50/` against the cards.

- **Follow-up fix (`/verify-simon` Pass 1 `c_400a40cee7da16f6`):** Stripped trailing raw `pdftotext -layout` timing-table leaks from `## Description` prose in `sra-m.md:74`, `srl-m.md:64`, `rld.md:29`, and `rrd.md:29`. Re-scanned all 16 cards (0 remaining multi-space or timing-header leaks in prose). Re-ran `check_instruction_cards.py` and `check_extract.py` on the 4 modified cards.

## Verification brake

- **2026-12-29 (Pass 1 — FAIL):** Fresh `/verify-simon` subagent `c_400a40cee7da16f6` audited `0e50d9b..3ae9dd8` and flagged 4 cards (`sra-m.md:74`, `srl-m.md:64`, `rld.md:29`, `rrd.md:29`) with trailing `pdftotext -layout` timing-table text concatenated onto `## Description`. Fixed in `1f32b1d`.
- **2026-12-29 (Pass 2 — PASS):** Fresh `/verify-simon` subagent `c_a5531c2f3f2cec3d` audited `0e50d9b..1f32b1d` and returned **`PASS`** (16/16 `check_instruction_cards.py` 0 errors/0 warnings, 16/16 `check_extract.py` PASS, 0 prose/multi-space/timing-header leaks across all 16 cards, 13 valid SVGs + 3 valid PNGs with all image links resolving).

## Code improvement opportunities

- Consider adding a prose-line leak detector to `scripts/check_instruction_cards.py` (flagging `3+` consecutive spaces or raw `M Cycles` / `T States` / `4 MHz E.T.` outside Markdown tables).

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
