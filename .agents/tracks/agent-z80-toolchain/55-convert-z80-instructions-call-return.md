# Ticket 55: Convert Z80 Instruction Set — Call and Return Group (PDF 294–307)

- **Status:** resolved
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

- [x] All 7 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 294–307 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 7 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 7 new files.
- [x] Visual PNG inspection completed on all pages (PDF 294–307) to verify bit-box tables, conditional timing tables, flags, and overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + progress rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Convert all 7 instructions in the Z80 **Call and Return Group** (PDF 294–307, printed 280–293) into individual verbatim Markdown reference cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
- **Special things to note:**
  - Cropped the vector daisy-chain interrupt diagram on PDF 303 (printed 289) for `RETI` to `source-material/verbatim-extracts/z80_cpu_user_manual/images/reti-daisy-chain.svg` (`crop_figure.py --bbox 135,145,195,80`, white background) and linked it from `instructions/reti.md` as `../images/reti-daisy-chain.svg`.
  - Kept 8-column `7..0` bit-pattern tables on all 5 unprefixed instructions (`CALL nn`, `CALL cc, nn`, `RET`, `RET cc`, `RST p`) and 9-column `7..0 | Hex` tables on the 2 `ED`-prefixed instructions (`RETI`: `ED`/`4D`; `RETN`: `ED`/`45`). Note that PDF 295 (`CALL nn`) prints side hex label `CD` and PDF 299 (`RET`) prints side hex label `C9`; those columns were omitted per the ticket rule limiting `Hex` to prefixed instructions (`DD`, `FD`, `ED`, `CB`).
  - Overbar check across PDF 294–307 PNG renders (`pdftoppm -png -r 150`): **no** active-low overbars appear in prose on any of these pages (including `RETI` and `RETN`; `NMI` on PDF 304 is un-overlined). Only the `RETI` diagram on PDF 303 draws an overbar over `INT` (preserved in the cropped SVG).
  - `RST p` (PDF 306–307) omits the `Condition Bits Affected` section in the source PDF; recorded as `*(Not printed in source PDF.)*` to satisfy `check_instruction_cards.py` without inventing `None.`.
  - `settings.md` and `instructions/index.md` were left untouched per ticket instructions.
- **Change outline:**
  - Added 7 cards in `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`: `call-nn.md`, `call-cc-nn.md`, `ret.md`, `ret-cc.md`, `reti.md`, `retn.md`, `rst-p.md`.
  - Added 1 cropped vector figure: `source-material/verbatim-extracts/z80_cpu_user_manual/images/reti-daisy-chain.svg`.
- **Validator results:**
  - `python3 scripts/check_instruction_cards.py` (all 7 cards): `7/7 PASS`, `0 error(s), 0 warning(s)`.
  - `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` (each of the 7 cards): `7/7 PASS` (`call-nn.md`: 1.19, `call-cc-nn.md`: 1.26, `ret.md`: 1.28, `ret-cc.md`: 1.27, `reti.md`: 1.22, `retn.md`: 1.19, `rst-p.md`: 1.30). *(Note: `reti.md` alt text was tightened after the run to remove `[INT]{.overline}` inside the alt attribute so raw markup does not appear in HTML alt text.)*

### Exact `instructions/index.md` rows to add (Call and Return Group, PDF 294 divider)

| Instruction | PDF pages | Printed pages |
| --- | --- | --- |
| [`CALL nn`](call-nn.md) | 295–296 | 281–282 |
| [`CALL cc, nn`](call-cc-nn.md) | 297–298 | 283–284 |
| [`RET`](ret.md) | 299 | 285 |
| [`RET cc`](ret-cc.md) | 300–301 | 286–287 |
| [`RETI`](reti.md) | 302–303 | 288–289 |
| [`RETN`](retn.md) | 304–305 | 290–291 |
| [`RST p`](rst-p.md) | 306–307 | 292–293 |

### Exact `settings.md` Progress rows to add

| File | PDF pages | Status |
| --- | --- | --- |
| `instructions/call-nn.md` | 295–296 | written |
| `instructions/call-cc-nn.md` | 297–298 | written |
| `instructions/ret.md` | 299 | written |
| `instructions/ret-cc.md` | 300–301 | written |
| `instructions/reti.md` | 302–303 | written |
| `instructions/retn.md` | 304–305 | written |
| `instructions/rst-p.md` | 306–307 | written |

### Exact `settings.md` Page coverage rows to add

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 294 | group divider (Call and Return Group) | `instructions/index.md` | written |
| 295 | full | `instructions/call-nn.md` | written |
| 296 | full | `instructions/call-nn.md` | written |
| 297 | full | `instructions/call-cc-nn.md` | written |
| 298 | full | `instructions/call-cc-nn.md` | written |
| 299 | full | `instructions/ret.md` | written |
| 300 | full | `instructions/ret-cc.md` | written |
| 301 | full | `instructions/ret-cc.md` | written |
| 302 | full | `instructions/reti.md` | written |
| 303 | full | `instructions/reti.md` | written |
| 304 | full | `instructions/retn.md` | written |
| 305 | full | `instructions/retn.md` | written |
| 306 | full | `instructions/rst-p.md` | written |
| 307 | full | `instructions/rst-p.md` | written |

### `possibleTypos` summary for `settings.md` Known oddities

- PDF 294–307 (Ticket 55, Call and Return Group): PDF 296 `CALL nn` Example table `IA48h` (letter `I` for digit `1`); PDF 297–298 `CALL cc, nn` `IF`/`sp`/`pc` casing, `011 Carry (C)` Relevant Flag printed as `Z` (for `C`), Example table `1448h` (for `1A48h`); PDF 299 `RET` `pCL`/`pCH`/`sp` casing, Description omitted phrase (`new contents of this instruction is fetched`); PDF 300 `RET cc` `sp`/`pCH` casing, `eight status` (missing `es`); PDF 303 `RETI` `IE0` (digit `0` for `O` in `IEO`); PDF 304–305 `RETN` `nonmaskable interrupts service routine`, garbled duplicate fragment on PDF 304 (`order-byte first, and 0066h is loaded onto the Program Counter.`), duplicated paragraph on PDF 305; PDF 306–307 `RST p` `PCL ← P` (uppercase `P`), `corresponding T state` (for `t` field), omitted `Condition Bits Affected` section, `object code 1101111` (7 bits, missing one `1` for `11011111` / `DFh`).

## Verification brake

- **2026-12-29 (PASS):** Fresh `/verify-simon` subagent `c_0b32c5f473a01dfc` audited `f892dea..03e8d3f` and returned **`PASS`** (7/7 `check_instruction_cards.py` 0 errors/0 warnings, 7/7 `check_extract.py` PASS, 0 prose/timing/header-footer leaks, valid tight-cropped `images/reti-daisy-chain.svg`, visual PNG spot-check across PDF 294–307 confirmed).

## Code improvement opportunities

- *(None blocking.)*

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
