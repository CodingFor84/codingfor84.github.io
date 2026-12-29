# Ticket 43: Convert Z80 Instruction Set — 8-Bit Load Group Batch 2 (PDF 97–111)

- **Status:** resolved
- **Type:** task
- **Priority:** high
- **Review:** batch
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

Convert the remaining 14 instructions in the **8-Bit Load Group** of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF pages 97–111, printed pages 83–97: `LD (IY+d), r` through `LD R, A`) into 14 individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.

## Scope & Files

- **PDF range:** PDF 97–111 (printed 83–97), 14 instructions:
  1. `LD (IY+d), r` → `ld-iy-d-r.md` (printed 83–84 / PDF 97–98)
  2. `LD (HL), n` → `ld-hl-ind-n.md` (printed 85 / PDF 99)
  3. `LD (IX+d), n` → `ld-ix-d-n.md` (printed 86 / PDF 100)
  4. `LD (IY+d), n` → `ld-iy-d-n.md` (printed 87 / PDF 101)
  5. `LD A, (BC)` → `ld-a-bc-ind.md` (printed 88 / PDF 102)
  6. `LD A, (DE)` → `ld-a-de-ind.md` (printed 89 / PDF 103)
  7. `LD A, (nn)` → `ld-a-nn-ind.md` (printed 90 / PDF 104)
  8. `LD (BC), A` → `ld-bc-ind-a.md` (printed 91 / PDF 105)
  9. `LD (DE), A` → `ld-de-ind-a.md` (printed 92 / PDF 106)
  10. `LD (nn), A` → `ld-nn-ind-a.md` (printed 93 / PDF 107)
  11. `LD A, I` → `ld-a-i.md` (printed 94 / PDF 108)
  12. `LD A, R` → `ld-a-r.md` (printed 95 / PDF 109)
  13. `LD I, A` → `ld-i-a.md` (printed 96 / PDF 110)
  14. `LD R, A` → `ld-r-a.md` (printed 97 / PDF 111)
- **Do NOT edit** `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` or `instructions/index.md` (to avoid merge conflicts across parallel batches; the Overseer will consolidate both after merge). Record the exact index rows, page-coverage rows, and `possibleTypos` summary in `## Changes made`.

## Formatting Rules (Match Ticket 42 Exactly)

- Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md`, and inspect `instructions/ld-r-r-prime.md` and `instructions/ld-r-ix-d.md` as templates.
- Every file MUST include YAML frontmatter: `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "8-Bit Load Group"`, `pageCoverage`, and `possibleTypos` (when source typos exist).
- Convert 8-bit opcode bit-pattern boxes into compact Markdown tables: 8-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` on unprefixed instructions, and 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` on prefixed instructions where the PDF shows a side hex label (`DD`, `FD`, `ED`, `CB`). Use `markdown-it-multimd-table` colspans (`|||`, `||||||||`). Never use `^^` rowspans.
- Leave two blank lines between consecutive Markdown tables.
- Preserve source PDF wording/typos verbatim and log them in `possibleTypos`.
- Check rendered page PNGs (`pdftoppm -png -r 150`) to catch overbars (`[SIGNAL]{.overline}`), subscripts/superscripts, arrows, and exact bit-box labels. Leave scratch files in `/tmp/` (do not run `rm -rf`).

## Acceptance Criteria

- [x] All 14 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 97–111 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 14 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 14 new files.
- [x] Visual PNG inspection completed on all pages (PDF 97–111) to verify bit-box tables, timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made (2026-12-29)

- **Model:** unknown
- **Why:** Convert the remaining 14 instructions in the Z80 8-Bit Load Group (PDF 97–111, printed 83–97) into individual verbatim Markdown reference cards matching Ticket 42 templates.
- **Special things to note:**
  - All 15 PDF pages (97–111) were rendered with `pdftoppm -png -r 150` into `/tmp/z80-t43/` and visually inspected alongside `pdftotext -layout` and `pdfimages -list` (only the Zilog header logo object `1025` appears on each page; no embedded figures or overbar signals on PDF 97–111).
  - Kept the 9-column `7..0 | Hex` bit-box table **only** on prefixed instructions (`DD`, `FD`, `ED`): `ld-iy-d-r.md`, `ld-ix-d-n.md`, `ld-iy-d-n.md`, `ld-a-i.md`, `ld-a-r.md`, `ld-i-a.md`, `ld-r-a.md`. Used 8-column `7..0` on unprefixed instructions (`ld-hl-ind-n.md`, `ld-a-bc-ind.md`, `ld-a-de-ind.md`, `ld-a-nn-ind.md`, `ld-bc-ind-a.md`, `ld-de-ind-a.md`, `ld-nn-ind-a.md`), omitting the single-byte side hex labels (`36`, `0A`, `1A`, `3A`, `02`, `12`, `32`).
  - `settings.md` and `instructions/index.md` were intentionally left untouched for Overseer consolidation after parallel batch merge.
  - `check_instruction_cards.py` emitted 4 expected warnings for absent optional `## Example` headings on `ld-a-i.md`, `ld-a-r.md`, `ld-i-a.md`, and `ld-r-a.md` (confirmed against PDF 108–111 PNGs: no Example section exists on those pages).

### Change outline

Created 14 instruction cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`:
`ld-iy-d-r.md`, `ld-hl-ind-n.md`, `ld-ix-d-n.md`, `ld-iy-d-n.md`, `ld-a-bc-ind.md`, `ld-a-de-ind.md`, `ld-a-nn-ind.md`, `ld-bc-ind-a.md`, `ld-de-ind-a.md`, `ld-nn-ind-a.md`, `ld-a-i.md`, `ld-a-r.md`, `ld-i-a.md`, `ld-r-a.md`.

### Proposed `instructions/index.md` rows (for Overseer consolidation)

```markdown
| `LD (IY+d), r` | 97–98 | 83–84 | [ld-iy-d-r.md](ld-iy-d-r.md) | written |
| `LD (HL), n` | 99 | 85 | [ld-hl-ind-n.md](ld-hl-ind-n.md) | written |
| `LD (IX+d), n` | 100 | 86 | [ld-ix-d-n.md](ld-ix-d-n.md) | written |
| `LD (IY+d), n` | 101 | 87 | [ld-iy-d-n.md](ld-iy-d-n.md) | written |
| `LD A, (BC)` | 102 | 88 | [ld-a-bc-ind.md](ld-a-bc-ind.md) | written |
| `LD A, (DE)` | 103 | 89 | [ld-a-de-ind.md](ld-a-de-ind.md) | written |
| `LD A, (nn)` | 104 | 90 | [ld-a-nn-ind.md](ld-a-nn-ind.md) | written |
| `LD (BC), A` | 105 | 91 | [ld-bc-ind-a.md](ld-bc-ind-a.md) | written |
| `LD (DE), A` | 106 | 92 | [ld-de-ind-a.md](ld-de-ind-a.md) | written |
| `LD (nn), A` | 107 | 93 | [ld-nn-ind-a.md](ld-nn-ind-a.md) | written |
| `LD A, I` | 108 | 94 | [ld-a-i.md](ld-a-i.md) | written |
| `LD A, R` | 109 | 95 | [ld-a-r.md](ld-a-r.md) | written |
| `LD I,A` | 110 | 96 | [ld-i-a.md](ld-i-a.md) | written |
| `LD R, A` | 111 | 97 | [ld-r-a.md](ld-r-a.md) | written |
```

### Proposed `settings.md` Progress & Page coverage rows (for Overseer consolidation)

Progress:
```markdown
| `instructions/ld-iy-d-r.md` | 97–98 | written |
| `instructions/ld-hl-ind-n.md` | 99 | written |
| `instructions/ld-ix-d-n.md` | 100 | written |
| `instructions/ld-iy-d-n.md` | 101 | written |
| `instructions/ld-a-bc-ind.md` | 102 | written |
| `instructions/ld-a-de-ind.md` | 103 | written |
| `instructions/ld-a-nn-ind.md` | 104 | written |
| `instructions/ld-bc-ind-a.md` | 105 | written |
| `instructions/ld-de-ind-a.md` | 106 | written |
| `instructions/ld-nn-ind-a.md` | 107 | written |
| `instructions/ld-a-i.md` | 108 | written |
| `instructions/ld-a-r.md` | 109 | written |
| `instructions/ld-i-a.md` | 110 | written |
| `instructions/ld-r-a.md` | 111 | written |
```

Page coverage:
```markdown
| 97 | full | `instructions/ld-iy-d-r.md` | written |
| 98 | full | `instructions/ld-iy-d-r.md` | written |
| 99 | full | `instructions/ld-hl-ind-n.md` | written |
| 100 | full | `instructions/ld-ix-d-n.md` | written |
| 101 | full | `instructions/ld-iy-d-n.md` | written |
| 102 | full | `instructions/ld-a-bc-ind.md` | written |
| 103 | full | `instructions/ld-a-de-ind.md` | written |
| 104 | full | `instructions/ld-a-nn-ind.md` | written |
| 105 | full | `instructions/ld-bc-ind-a.md` | written |
| 106 | full | `instructions/ld-de-ind-a.md` | written |
| 107 | full | `instructions/ld-nn-ind-a.md` | written |
| 108 | full | `instructions/ld-a-i.md` | written |
| 109 | full | `instructions/ld-a-r.md` | written |
| 110 | full | `instructions/ld-i-a.md` | written |
| 111 | full | `instructions/ld-r-a.md` | written |
```

### `possibleTypos` summary (for `settings.md` Known oddities)

- PDF 97–98 (`ld-iy-d-r.md`): `(lY+d) ← r` (lowercase `l` in Operation/Operands), `resister r` (for `register`), `memory location 2A15` (missing `h` suffix).
- PDF 100 (`ld-ix-d-n.md`): `19 (4, 4, 3,5,3)` (missing spaces after commas in T States).
- PDF 101 (`ld-iy-d-n.md`): `(lY+d) ← n` (lowercase `l` in Operation/Operands), `contents of Index Register summed with` (missing `IY`), `4 MHz E.T.` printed as `2.50` (actual `4.75`).
- PDF 105 (`ld-bc-ind-a.md`): `contains 1212h the instruction` (missing comma).
- PDF 106 (`ld-de-ind-a.md`): `execution of a LD (DE), A instruction` (`a` instead of `an`).
- PDF 107 (`ld-nn-ind-a.md`): `LD (3141h), AD7h instruction results in memory location 3141h.` (garbled `AD7h` and missing value loaded).
- PDF 108 (`ld-a-i.md`): `A ← 1` (numeral `1` instead of `I`), `MHz E.T.` (missing `4`).
- PDF 109 (`ld-a-r.md`): `MHz E.T.` (missing `4`), `S is set if, R-Register is negative` (stray comma after `if`, hyphenated `R-Register`).
- PDF 110 (`ld-i-a.md`): `LD I,A` (missing space after comma), `MHz E.T.` (missing `4`).
- PDF 111 (`ld-r-a.md`): `MHz E.T.` (missing `4`), `Memory Refresh register R` (lowercase `register`).

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py` on the 14 new files and confirm `0 error(s), 4 warning(s)` (absent optional `## Example` on `ld-a-i.md`, `ld-a-r.md`, `ld-i-a.md`, `ld-r-a.md`).
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on each of the 14 files and confirm `PASS` on all 14.
3. Spot-check rendered PNGs in `/tmp/z80-t43/page-097.png` through `page-111.png` against the Markdown cards (especially `ld-iy-d-r.md`, `ld-iy-d-n.md`, `ld-nn-ind-a.md`, `ld-a-i.md`, and `ld-a-r.md` for preserved source typos).
4. Verify `git diff --stat 5c79775` confirms `settings.md` and `instructions/index.md` are untouched.

## Verification brake

- PASS (2026-12-29) — Independent fresh-context `/verify-simon` audit (`Subagent ID: c_04841817d3fdedde`, diff `5c79775..b23b70b`). All 14 cards passed `check_instruction_cards.py` (0 errors, 4 expected absent-Example warnings confirmed against PDF 108–111) and `check_extract.py` (14/14 PASS, ratios 1.49–2.07), with visual PNG spot-check across 8 spotlight cards.

## Code improvement opportunities

- Minor inline backtick variations in examples match PDF font switches; can be standardized in a later polish pass (Ticket 47).

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
