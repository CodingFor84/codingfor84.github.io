# Ticket 48: Convert Z80 Instruction Set — General-Purpose Arithmetic and CPU Control Groups (PDF 186–200)

- **Status:** resolved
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

- [x] All 12 instruction `.md` files created under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` covering PDF 186–200 completely with zero dropped content.
- [x] `python3 scripts/check_instruction_cards.py` passes with 0 errors on all 12 new files.
- [x] `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` passes cleanly on all 12 new files.
- [x] Visual PNG inspection completed on all pages (PDF 186–200) to verify bit-box tables, DAA table, timing tables, flags, and active-low overbars.
- [x] `settings.md` and `instructions/index.md` left untouched; index rows + page-coverage rows + typos recorded in `## Changes made`.

## Changes made [2026-12-29]

- **Model:** unknown
- **Why:** Converted all 12 instructions in the General-Purpose Arithmetic and CPU Control Groups (PDF 186–200 / printed 172–186) into verbatim Markdown instruction cards under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
- **Special things to note:**
  - `settings.md` and `instructions/index.md` were left untouched per parallel-batch rules; exact rows to merge are recorded below.
  - Visual PNG inspection (`pdftoppm -png -r 150`, scratch in `/tmp/z80-t48/`) confirmed overbars on `CPL` (`A ← [A]{.overline}`) and `CCF` (`CY ← [CY]{.overline}`); no overbars are drawn in the PDF PNGs on `HALT`, `DI`, `EI`, `IM 0`, `IM 1`, or `IM 2` (including `DI`'s `(INT)` text).
  - `DAA`'s multi-row grouped conversion table (PDF 187) has no interior grid rules in `dump_table_grid.py`, so it uses a raw HTML `<table>` with `rowspan="9"` (`ADD/ADC/INC`) and `rowspan="4"` (`SUB/SBC/DEC/NEG`) and no `^^` syntax.
  - `ED`-prefixed instructions (`NEG`, `IM 0`, `IM 1`, `IM 2`) use 9-column bit tables with `Hex`; unprefixed instructions (`DAA`, `CPL`, `CCF`, `SCF`, `NOP`, `HALT`, `DI`, `EI`) use 8-column `7..0` bit tables without `Hex`.
  - Boxed `Note:` callouts on `NEG`, `DI`, and `EI` use VitePress `::: info Note:` containers.
  - `IM 0`, `IM 1`, and `IM 2` use singular `## Operand` matching the PDF.
  - PDF 186 (printed 172) is a group divider page containing the heading `General-Purpose Arithmetic and CPU Control Groups`, the 1-sentence link intro (`The following general-purpose arithmetic and CPU control group instructions are each described in this section. Simply click to jump to an instruction’s description to learn more.`), and 12 `NAME – see page N` navigation links (no additional intro prose).
- **Change outline:** Added 12 instruction cards (`daa.md`, `cpl.md`, `neg.md`, `ccf.md`, `scf.md`, `nop.md`, `halt.md`, `di.md`, `ei.md`, `im-0.md`, `im-1.md`, `im-2.md`) under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`.
- **Validator results:**
  - `python3 scripts/check_instruction_cards.py` (12 new files): **0 error(s), 7 warning(s)** (all 7 are expected `Optional H2 heading absent (verify against PDF): '## Example'` on `ccf.md`, `scf.md`, `nop.md`, `halt.md`, `im-0.md`, `im-1.md`, `im-2.md`).
  - `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` (12 new files): **12/12 PASS** (ratios: `daa` 1.27, `cpl` 1.61, `neg` 1.65, `ccf` 1.64, `scf` 1.75, `nop` 2.08, `halt` 1.78, `di` 1.58, `ei` 1.56, `im-0` 1.65, `im-1` 1.88, `im-2` 1.54).

### Proposed `instructions/index.md` rows

```markdown
## General-Purpose Arithmetic and CPU Control Groups

| Instruction | PDF pages | Printed pages | File | Status |
| --- | --- | --- | --- | --- |
| `DAA` | 187–188 | 173–174 | [daa.md](daa.md) | written |
| `CPL` | 189 | 175 | [cpl.md](cpl.md) | written |
| `NEG` | 190–191 | 176–177 | [neg.md](neg.md) | written |
| `CCF` | 192 | 178 | [ccf.md](ccf.md) | written |
| `SCF` | 193 | 179 | [scf.md](scf.md) | written |
| `NOP` | 194 | 180 | [nop.md](nop.md) | written |
| `HALT` | 195 | 181 | [halt.md](halt.md) | written |
| `DI` | 196 | 182 | [di.md](di.md) | written |
| `EI` | 197 | 183 | [ei.md](ei.md) | written |
| `IM 0` | 198 | 184 | [im-0.md](im-0.md) | written |
| `IM 1` | 199 | 185 | [im-1.md](im-1.md) | written |
| `IM 2` | 200 | 186 | [im-2.md](im-2.md) | written |
```

### Proposed `settings.md` Progress & Page coverage rows

Progress:

```markdown
| `instructions/daa.md` | 187–188 | written |
| `instructions/cpl.md` | 189 | written |
| `instructions/neg.md` | 190–191 | written |
| `instructions/ccf.md` | 192 | written |
| `instructions/scf.md` | 193 | written |
| `instructions/nop.md` | 194 | written |
| `instructions/halt.md` | 195 | written |
| `instructions/di.md` | 196 | written |
| `instructions/ei.md` | 197 | written |
| `instructions/im-0.md` | 198 | written |
| `instructions/im-1.md` | 199 | written |
| `instructions/im-2.md` | 200 | written |
```

Page coverage:

```markdown
| 186 | group divider (General-Purpose Arithmetic and CPU Control Groups) | `instructions/index.md` | written |
| 187 | full | `instructions/daa.md` | written |
| 188 | full | `instructions/daa.md` | written |
| 189 | full | `instructions/cpl.md` | written |
| 190 | full | `instructions/neg.md` | written |
| 191 | full | `instructions/neg.md` | written |
| 192 | full | `instructions/ccf.md` | written |
| 193 | full | `instructions/scf.md` | written |
| 194 | full | `instructions/nop.md` | written |
| 195 | full | `instructions/halt.md` | written |
| 196 | full | `instructions/di.md` | written |
| 197 | full | `instructions/ei.md` | written |
| 198 | full | `instructions/im-0.md` | written |
| 199 | full | `instructions/im-1.md` | written |
| 200 | full | `instructions/im-2.md` | written |
```

### `possibleTypos` summary (for `settings.md` Known oddities)

- PDF 186–200 (Ticket 48, General-Purpose Arithmetic and CPU Control Groups):
  - PDF 187 (`DAA`): Operation prints `@`; table row 1 upper-digit hex range prints `9–0` (for `0–9`); PDF 188 `H: see the DAA instruction table on the previous page.` references a table that only has `H Before DAA` (no `H After DAA` column).
  - PDF 190 (`NEG`): Note prints `The 80h address remains unchanged.` (`address` for `value`/`contents`).
  - PDF 192 (`CCF`): `H, previous carry is copied.` (comma phrasing).
  - PDF 197 (`EI`): Description prints `(IFFI and IFF2)` (capital `I` for `1`) and `flip flops` (missing hyphen vs `DI`'s `flip-flops`); Example prints `enabled then upon the execution of an the RETI instruction.` (stray `then` and duplicate `an the`).

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py` on the 12 new files and confirm 0 errors (7 expected missing-`Example` warnings on `ccf`, `scf`, `nop`, `halt`, `im-0`, `im-1`, `im-2`).
2. Run `python3 /home/spark/work/.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on each card with `--pdf content/public/pdf/z80_cpu_user_manual.pdf` and confirm all 12 return `PASS`.
3. Spot-check rendered PNGs in `/tmp/z80-t48/` against: `daa.md` (`@`, `rowspan` table, `9–0`, arithmetic blocks), `cpl.md` (`A ← [A]{.overline}`), `neg.md` (`ED`/`44`, `Note:`, 8-bit example boxes), `ccf.md` (`CY ← [CY]{.overline}`), and `ei.md` (`IFFI`, `flip flops`, `an the`).
4. Confirm `settings.md` and `instructions/index.md` are unmodified in `git diff 0e50d9b`.

## Verification brake

- **Date:** 2026-12-29
- **Subagent ID:** `c_277cf17ca34d985d` (fresh `/verify-simon`, Model: unknown)
- **Diff audited:** `0e50d9b..01e3384`
- **Verdict:** **PASS** — 12/12 `check_extract.py` PASS, `check_instruction_cards.py` 0 errors (7 expected absent-Example warnings verified against PDF PNGs), all 15 PDF PNGs (186–200) visually audited including `daa.md` raw HTML `<table>` rowspans, `[A]{.overline}` / `[CY]{.overline}`, no-overbar confirmation on `HALT`/`DI`/`EI`/`IM 0–2`, and verbatim typos.

## Code improvement opportunities

- Single-byte unprefixed cards omit the `Hex` column per ticket spec (even when the PDF prints a side hex byte); optional template standardization can be considered during Ticket 47 if desired.

## Completion checklist (do not skip)

- [x] All acceptance criteria met and checked off individually
- [x] Independent `/verify-simon` `PASS` recorded
- [x] Ready for Overseer merge & consolidation
