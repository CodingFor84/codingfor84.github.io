# Ticket 51: Convert Z80 Instruction Set — Bit Set, Reset, and Test Group (PDF 256–274)

- **Status:** resolved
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

- [x] All 9 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 256–274 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 9 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 9 new files.
- [x] Visual PNG inspection completed on all pages (PDF 256–274) to verify bit-box tables, timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made (2026-12-29)

- **Model:** unknown
- **Why:** Convert all 9 instructions in the Z80 **Bit Set, Reset, and Test Group** (PDF 256–274 / printed 242–260) into individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were intentionally left untouched (per ticket instructions for parallel batch runs); exact rows to merge during consolidation are recorded below.
  - All 19 PDF pages (PDF 256–274) were visually inspected via `pdftoppm -png -r 150` renders in `/tmp/z80-t51/`.
  - **Embedded raster bit-box diagrams:** PDF 267 (`SET b, (HL)`) and PDF 269 (`SET b, (IX+d)`) store their opcode bit-box diagrams as embedded raster images omitted by `pdftotext`; both were transcribed verbatim from the rendered PNGs.
  - **Active-low / complement overbars:** Rendered PNG inspection confirmed overbars in `BIT b, r` (`Z ← [rb]{.overline}`), `BIT b, (IX+d)` (`Z ← ([IX+d]{.overline})b`), and `BIT b, (IY+d)` (`Z ← ([IY+d]{.overline})b`), while `BIT b, (HL)` prints `Z ← (HL)b` with no overbar (preserved verbatim and logged in `possibleTypos`).
  - **Prefixed bit-pattern tables:** All 9 instructions carry side hex prefix labels (`CB`, `DD`/`CB`, `FD`/`CB`), so every opcode bit-pattern table uses the 9-column `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex` format with `markdown-it-multimd-table` colspans (`|||`, `||||||||`) and zero `^^` rowspans.
  - **Spacing:** Fixed 1 single-blank-line separator between consecutive tables in `res-b-m.md` (`RES b, (IY+d)` bit-box table → `Bit | b | Register | r` table).
- **Change outline (9 new files):**
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/bit-b-r.md` (PDF 257–258 / printed 243–244)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/bit-b-hl-ind.md` (PDF 259–260 / printed 245–246)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/bit-b-ix-d.md` (PDF 261–262 / printed 247–248)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/bit-b-iy-d.md` (PDF 263–264 / printed 249–250)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/set-b-r.md` (PDF 265–266 / printed 251–252)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/set-b-hl-ind.md` (PDF 267–268 / printed 253–254)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/set-b-ix-d.md` (PDF 269–270 / printed 255–256)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/set-b-iy-d.md` (PDF 271–272 / printed 257–258)
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/res-b-m.md` (PDF 273–274 / printed 259–260)

### Rows to merge into `instructions/index.md`

```markdown
## Bit Set, Reset, and Test Group

*(Divider: printed 242 / PDF 256)*

| Instruction | File | Printed pages | PDF pages |
| --- | --- | --- | --- |
| `BIT b, r` | [bit-b-r.md](bit-b-r.md) | 243–244 | 257–258 |
| `BIT b, (HL)` | [bit-b-hl-ind.md](bit-b-hl-ind.md) | 245–246 | 259–260 |
| `BIT b, (IX+d)` | [bit-b-ix-d.md](bit-b-ix-d.md) | 247–248 | 261–262 |
| `BIT b, (IY+d)` | [bit-b-iy-d.md](bit-b-iy-d.md) | 249–250 | 263–264 |
| `SET b, r` | [set-b-r.md](set-b-r.md) | 251–252 | 265–266 |
| `SET b, (HL)` | [set-b-hl-ind.md](set-b-hl-ind.md) | 253–254 | 267–268 |
| `SET b, (IX+d)` | [set-b-ix-d.md](set-b-ix-d.md) | 255–256 | 269–270 |
| `SET b, (IY+d)` | [set-b-iy-d.md](set-b-iy-d.md) | 257–258 | 271–272 |
| `RES b, m` | [res-b-m.md](res-b-m.md) | 259–260 | 273–274 |
```

### Rows to merge into `settings.md` (`Progress`)

```markdown
| `instructions/bit-b-r.md` | 257–258 | written |
| `instructions/bit-b-hl-ind.md` | 259–260 | written |
| `instructions/bit-b-ix-d.md` | 261–262 | written |
| `instructions/bit-b-iy-d.md` | 263–264 | written |
| `instructions/set-b-r.md` | 265–266 | written |
| `instructions/set-b-hl-ind.md` | 267–268 | written |
| `instructions/set-b-ix-d.md` | 269–270 | written |
| `instructions/set-b-iy-d.md` | 271–272 | written |
| `instructions/res-b-m.md` | 273–274 | written |
```

### Rows to merge into `settings.md` (`Page coverage`)

```markdown
| 256 | group divider (Bit Set, Reset, and Test Group) | `instructions/index.md` | written |
| 257 | full | `instructions/bit-b-r.md` | written |
| 258 | full | `instructions/bit-b-r.md` | written |
| 259 | full | `instructions/bit-b-hl-ind.md` | written |
| 260 | full | `instructions/bit-b-hl-ind.md` | written |
| 261 | full | `instructions/bit-b-ix-d.md` | written |
| 262 | full | `instructions/bit-b-ix-d.md` | written |
| 263 | full | `instructions/bit-b-iy-d.md` | written |
| 264 | full | `instructions/bit-b-iy-d.md` | written |
| 265 | full | `instructions/set-b-r.md` | written |
| 266 | full | `instructions/set-b-r.md` | written |
| 267 | full | `instructions/set-b-hl-ind.md` | written |
| 268 | full | `instructions/set-b-hl-ind.md` | written |
| 269 | full | `instructions/set-b-ix-d.md` | written |
| 270 | full | `instructions/set-b-ix-d.md` | written |
| 271 | full | `instructions/set-b-iy-d.md` | written |
| 272 | full | `instructions/set-b-iy-d.md` | written |
| 273 | full | `instructions/res-b-m.md` | written |
| 274 | full | `instructions/res-b-m.md` | written |
```

### `possibleTypos` summary to merge into `settings.md` (`Known oddities`)

- **PDF 257 (`BIT b, r`):** `4 MHz E.T.` printed as `4.50` (8 T states at 4 MHz is `2.00`).
- **PDF 259–260 (`BIT b, (HL)`):** Operation prints `Z ← (HL)b` without an overbar; `Bit Tested` row for `111` prints `1` instead of `7`; `T States` prints `12 (4, 4, 4) 4` (stray `4`); `Condition Bits Affected` prints `H is reset.` instead of `N is reset.`; Example prints `memory location 444h` instead of `4444h`.
- **PDF 263–264 (`BIT b, (IY+d)`):** Operands prints `b, (lY+d)` (lowercase `l`); Description ends with period (`.`) instead of colon (`:`); `Condition Bits Affected` prints `H is reset.` instead of `N is reset.`; Example omits `IY` after `Index Register` and prints `the Z flag and the F Register still contains a 0`.
- **PDF 270 (`SET b, (IX+d)`):** Example prints `If the index register` (lowercase, omits `IX`).
- **PDF 272 (`SET b, (IY+d)`):** Example prints `Set 0` instead of `SET 0`.
- **PDF 273–274 (`RES b, m`):** Operation prints `sb ← 0` instead of `mb ← 0`; Operands prose and Timing table print `(lY+d)` (lowercase `l`); opcode label prints `RES b, rn` instead of `RES b, r`; Timing table prints `M Cycles` as `4` for `RES r` (should be `2`); Example prints `bit 6 in register 0 is reset.` instead of `Register D`.

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py` on all 9 files in `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/{bit-b-*,set-b-*,res-b-m}.md` (expect 0 errors, 0 warnings).
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on each of the 9 files (expect `PASS` on all 9).
3. Spot-check rendered PNGs in `/tmp/z80-t51/` against the cards, especially overbars on PDF 257/259/261/263, embedded bit-box rasters on PDF 267/269, and preserved source typos on PDF 259–260, 263–264, and 273–274.
4. Confirm `settings.md` and `instructions/index.md` are unmodified in `git diff --stat`.

## Verification brake

- **2026-12-29 (PASS):** Fresh `/verify-simon` subagent `c_b915713d411ed60f` audited `0e50d9b..7cd67c3` and returned **`PASS`** (9/9 `check_instruction_cards.py` 0 errors/0 warnings, 9/9 `check_extract.py` PASS, visual PNG spot-check of overbars, embedded bit-box rasters, and verbatim source typos confirmed).

## Code improvement opportunities

- *(None blocking.)*

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
