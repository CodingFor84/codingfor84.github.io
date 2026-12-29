# Ticket 44: Convert Z80 Instruction Set — 16-Bit Load Group (PDF 112–136)

- **Status:** resolved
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

- [x] All 20 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 112–136 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 20 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 20 new files.
- [x] Visual PNG inspection completed on all pages (PDF 112–136) to verify bit-box tables, timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Convert all 20 instructions in the Z80 16-Bit Load Group (PDF 112–136 / printed 98–122) into verbatim Markdown instruction cards matching the Ticket 42 template.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were intentionally left untouched to avoid merge conflicts across parallel batches; all rows for consolidation are recorded below.
  - PDF 112 (printed 98) is the `16-Bit Load Group` section divider page containing only the heading, the lead-in line (`The following 16-bit load instructions are each described in this section. Simply click to jump to an instruction's description to learn more.`), and 20 hyperlinked TOC entries (`LD dd, nn – see page 99` through `POP IY – see page 122`); no prose beyond that divider list.
  - Per the repo rule ("Keep `Hex` column ONLY on prefixed instructions where the PDF prints a side hex label (`DD`, `FD`, `ED`, `CB`); use 8-column `7..0` on unprefixed instructions"), the three single-byte unprefixed cards whose PDFs print a side hex label (`LD HL, (nn)` = `2A`, `LD (nn), HL` = `22`, `LD SP, HL` = `F9`) use the 8-column `7..0` table without a `Hex` column.
  - On all six `PUSH`/`POP` cards (`push-qq.md`, `push-ix.md`, `push-iy.md`, `pop-qq.md`, `pop-ix.md`, `pop-iy.md`), the PDF prints singular `Operand` rather than `Operands`; preserved verbatim (producing 6 expected optional-heading warnings from `check_instruction_cards.py`).
  - No active-low signal overbars appear on PDF 112–136 (verified visually on all 25 rendered PNGs).
  - Scratch renders and text dumps remain in `/tmp/z80-t44/`.
- **Change outline:**
  - Added 20 instruction cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`: `ld-dd-nn.md`, `ld-ix-nn.md`, `ld-iy-nn.md`, `ld-hl-nn-ind.md`, `ld-dd-nn-ind.md`, `ld-ix-nn-ind.md`, `ld-iy-nn-ind.md`, `ld-nn-ind-hl.md`, `ld-nn-ind-dd.md`, `ld-nn-ind-ix.md`, `ld-nn-ind-iy.md`, `ld-sp-hl.md`, `ld-sp-ix.md`, `ld-sp-iy.md`, `push-qq.md`, `push-ix.md`, `push-iy.md`, `pop-qq.md`, `pop-ix.md`, `pop-iy.md`.
  - Updated this ticket log only (left `settings.md`, `instructions/index.md`, and all other files untouched).

### Validator results

- `python3 scripts/check_instruction_cards.py <20 files>`: `Checked 20 card(s): 0 error(s), 6 warning(s).` (6 warnings are all `Optional H2 heading absent (verify against PDF): '## Operands'` on the 6 `PUSH`/`POP` cards that print singular `Operand`).
- `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py <file> --pdf content/public/pdf/z80_cpu_user_manual.pdf`: 20/20 `PASS` (ratios `1.31`–`1.79`).

### Rows for `instructions/index.md` consolidation

| Instruction | File | Printed page | PDF page |
| --- | --- | --- | --- |
| `LD dd, nn` | [`ld-dd-nn.md`](ld-dd-nn.md) | 99 | 113 |
| `LD IX, nn` | [`ld-ix-nn.md`](ld-ix-nn.md) | 100 | 114 |
| `LD IY, nn` | [`ld-iy-nn.md`](ld-iy-nn.md) | 101 | 115 |
| `LD HL, (nn)` | [`ld-hl-nn-ind.md`](ld-hl-nn-ind.md) | 102 | 116 |
| `LD dd, (nn)` | [`ld-dd-nn-ind.md`](ld-dd-nn-ind.md) | 103–104 | 117–118 |
| `LD IX, (nn)` | [`ld-ix-nn-ind.md`](ld-ix-nn-ind.md) | 105 | 119 |
| `LD IY, (nn)` | [`ld-iy-nn-ind.md`](ld-iy-nn-ind.md) | 106 | 120 |
| `LD (nn), HL` | [`ld-nn-ind-hl.md`](ld-nn-ind-hl.md) | 107 | 121 |
| `LD (nn), dd` | [`ld-nn-ind-dd.md`](ld-nn-ind-dd.md) | 108–109 | 122–123 |
| `LD (nn), IX` | [`ld-nn-ind-ix.md`](ld-nn-ind-ix.md) | 110 | 124 |
| `LD (nn), IY` | [`ld-nn-ind-iy.md`](ld-nn-ind-iy.md) | 111 | 125 |
| `LD SP, HL` | [`ld-sp-hl.md`](ld-sp-hl.md) | 112 | 126 |
| `LD SP, IX` | [`ld-sp-ix.md`](ld-sp-ix.md) | 113 | 127 |
| `LD SP, IY` | [`ld-sp-iy.md`](ld-sp-iy.md) | 114 | 128 |
| `PUSH qq` | [`push-qq.md`](push-qq.md) | 115–116 | 129–130 |
| `PUSH IX` | [`push-ix.md`](push-ix.md) | 117 | 131 |
| `PUSH IY` | [`push-iy.md`](push-iy.md) | 118 | 132 |
| `POP qq` | [`pop-qq.md`](pop-qq.md) | 119–120 | 133–134 |
| `POP IX` | [`pop-ix.md`](pop-ix.md) | 121 | 135 |
| `POP IY` | [`pop-iy.md`](pop-iy.md) | 122 | 136 |

### Rows for `settings.md` Progress consolidation

| File | PDF pages | Status |
| --- | --- | --- |
| `instructions/index.md` (`16-Bit Load Group` divider) | 112 | written |
| `instructions/ld-dd-nn.md` | 113 | written |
| `instructions/ld-ix-nn.md` | 114 | written |
| `instructions/ld-iy-nn.md` | 115 | written |
| `instructions/ld-hl-nn-ind.md` | 116 | written |
| `instructions/ld-dd-nn-ind.md` | 117–118 | written |
| `instructions/ld-ix-nn-ind.md` | 119 | written |
| `instructions/ld-iy-nn-ind.md` | 120 | written |
| `instructions/ld-nn-ind-hl.md` | 121 | written |
| `instructions/ld-nn-ind-dd.md` | 122–123 | written |
| `instructions/ld-nn-ind-ix.md` | 124 | written |
| `instructions/ld-nn-ind-iy.md` | 125 | written |
| `instructions/ld-sp-hl.md` | 126 | written |
| `instructions/ld-sp-ix.md` | 127 | written |
| `instructions/ld-sp-iy.md` | 128 | written |
| `instructions/push-qq.md` | 129–130 | written |
| `instructions/push-ix.md` | 131 | written |
| `instructions/push-iy.md` | 132 | written |
| `instructions/pop-qq.md` | 133–134 | written |
| `instructions/pop-ix.md` | 135 | written |
| `instructions/pop-iy.md` | 136 | written |

### Rows for `settings.md` Page coverage consolidation

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 112 | full | `instructions/index.md` (`16-Bit Load Group` divider) | written |
| 113 | full | `instructions/ld-dd-nn.md` | written |
| 114 | full | `instructions/ld-ix-nn.md` | written |
| 115 | full | `instructions/ld-iy-nn.md` | written |
| 116 | full | `instructions/ld-hl-nn-ind.md` | written |
| 117 | full | `instructions/ld-dd-nn-ind.md` | written |
| 118 | full | `instructions/ld-dd-nn-ind.md` | written |
| 119 | full | `instructions/ld-ix-nn-ind.md` | written |
| 120 | full | `instructions/ld-iy-nn-ind.md` | written |
| 121 | full | `instructions/ld-nn-ind-hl.md` | written |
| 122 | full | `instructions/ld-nn-ind-dd.md` | written |
| 123 | full | `instructions/ld-nn-ind-dd.md` | written |
| 124 | full | `instructions/ld-nn-ind-ix.md` | written |
| 125 | full | `instructions/ld-nn-ind-iy.md` | written |
| 126 | full | `instructions/ld-sp-hl.md` | written |
| 127 | full | `instructions/ld-sp-ix.md` | written |
| 128 | full | `instructions/ld-sp-iy.md` | written |
| 129 | full | `instructions/push-qq.md` | written |
| 130 | full | `instructions/push-qq.md` | written |
| 131 | full | `instructions/push-ix.md` | written |
| 132 | full | `instructions/push-iy.md` | written |
| 133 | full | `instructions/pop-qq.md` | written |
| 134 | full | `instructions/pop-qq.md` | written |
| 135 | full | `instructions/pop-ix.md` | written |
| 136 | full | `instructions/pop-iy.md` | written |

### `possibleTypos` summary (for `settings.md` Known oddities)

- **PDF 114 (`ld-ix-nn.md`):** `The n integer is loaded` (missing second `n` for `nn`); `index register` lowercase in Example.
- **PDF 118 (`ld-dd-nn-ind.md`):** `If Address 2130h` (capital `A` vs lowercase `address 2131h`).
- **PDF 120 (`ld-iy-nn-ind.md`):** Operation `IYl ← nn)` (missing opening `(` before `nn`).
- **PDF 121 (`ld-nn-ind-hl.md`):** Example `LD (B2291 – 1), HL` (should be `LD (B229h), HL`).
- **PDF 122–123 (`ld-nn-ind-dd.md`):** `two byte memory address` (missing hyphen); `LD (1000h) , BC` (stray space before comma).
- **PDF 133 (`pop-qq.md`):** Register table header prints `r` instead of `qq`.
- **PDF 136 (`pop-iy.md`):** Operation `IYH ← (SP – X1), IYL ← (SP)` (should be `(SP+1)`); Example `If the Stack Pointer Contains 1000h` (capital `C`).

## Steps to verify

1. Spot-check rendered PNGs in `/tmp/z80-t44/png/page-112.png`..`page-136.png` against the 20 new Markdown cards.
2. Re-run `python3 scripts/check_instruction_cards.py` and `check_extract.py` on the 20 new files.
3. Confirm `settings.md` and `instructions/index.md` are unmodified in `git diff 5c79775`.

## Verification brake

- PASS (2026-12-29) — Independent fresh-context `/verify-simon` audit (`Subagent ID: c_258ad307489290f3`, diff `5c79775..306a693`). All 20 cards passed `check_instruction_cards.py` (0 errors, 6 expected singular-Operand warnings on PUSH/POP) and `check_extract.py` (20/20 PASS, ratios 1.31–1.79), with visual PNG spot-checks including PDF 112 divider and multi-page cards.

## Code improvement opportunities

- Allow singular `## Operand` in `scripts/check_instruction_cards.py` to avoid warnings on single-operand instructions.

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
