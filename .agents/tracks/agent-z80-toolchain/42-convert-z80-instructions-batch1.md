# 42 - Convert Z80 CPU User Manual: 8-Bit Load Group Instructions Batch 1 (PDF 85–96)

Status: ready
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert the first **7 individual Z80 instruction pages** (PDF 85–96, printed pages 71–82, start of `8-Bit Load Group`) of `content/public/pdf/z80_cpu_user_manual.pdf` into verbatim Markdown files under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` plus a grouped index page (`instructions/index.md`) so the CEO can inspect the exact instruction-card layout before scaling to the remaining 132 instructions.
- **CEO Layout Decisions (2026-12-29)**:
  1. **1 Markdown file per instruction** under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/`:
     - `ld-r-r-prime.md` — `LD r, r'` (PDF 85, printed 71)
     - `ld-r-n.md` — `LD r, n` (PDF 86–87, printed 72–73)
     - `ld-r-hl-ind.md` — `LD r, (HL)` (PDF 88, printed 74)
     - `ld-r-ix-d.md` — `LD r, (IX+d)` (PDF 89–90, printed 75–76)
     - `ld-r-iy-d.md` — `LD r, (IY+d)` (PDF 91–92, printed 77–78)
     - `ld-hl-ind-r.md` — `LD (HL), r` (PDF 93–94, printed 79–80)
     - `ld-ix-d-r.md` — `LD (IX+d), r` (PDF 95–96, printed 81–82)
  2. **8-bit opcode bit-pattern boxes** on each instruction card MUST be converted to **compact Markdown tables** (NOT SVGs) using `||` column-span syntax where multi-bit fields (`r`, `r'`, `n`, `d`, etc.) span multiple bits (e.g., 8 bit columns `7 | 6 | 5 | 4 | 3 | 2 | 1 | 0` with `|||` spans for 3-bit `r` fields, or exact cell layout matching the rendered PNG).
  3. **Grouped index page** (`source-material/verbatim-extracts/z80_cpu_user_manual/instructions/index.md`): Lists the 8-Bit Load Group table with links to these 7 completed instruction files (plus pending entries for the remaining 14 in the 8-Bit Load Group).
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full.
  2. Render PDF 85–96 PNGs (`pdftoppm -png -r 150`) and extract `pdftotext -layout` + `pdftohtml -xml -i` into `/tmp/z80-t42/`. Do **NOT** run `rm -rf`.
  3. Visually inspect EVERY rendered page PNG (`85..96`) via `view_file` so every bit field, arrow (`←`), subscript/superscript, timing table (`M Cycles | T States | E.T.`), `Condition Bits Affected`, `Example`, and source typo is captured 100% verbatim.
  4. Write all 7 instruction files (`instructions/ld-*.md`) with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `group: "8-Bit Load Group"`, `pageCoverage`, `possibleTypos` if any) and `instructions/index.md`.
  5. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on **all 7 instruction files** and confirm `PASS` on every file.
  6. Do **NOT** edit `settings.md` in this branch (Overseer will consolidate `settings.md` after merge) — log any new `Known oddities` in Ticket 42 `## Changes made`.

## Acceptance Criteria

- [ ] All 7 instruction files (`ld-r-r-prime.md`, `ld-r-n.md`, `ld-r-hl-ind.md`, `ld-r-ix-d.md`, `ld-r-iy-d.md`, `ld-hl-ind-r.md`, `ld-ix-d-r.md`) exist under `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` with verbatim content and valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`).
- [ ] Every 8-bit opcode bit-pattern box is converted to a compact Markdown table (zero SVGs) verified cell-by-cell against rendered PNGs 85–96.
- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/index.md` links cleanly to all 7 files.
- [ ] `check_extract.py` returns `PASS` on all 7 instruction files and `git status --short` has no stray temp files.

## Steps to verify

1. Run `check_extract.py` on all 7 files in `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/ld-*.md`.
2. Visually compare each instruction's bit-encoding table, `Operation`, `Description`, timing table, `Condition Bits Affected`, and `Example` against rendered PDF PNGs 85–96.
3. Verify YAML frontmatter and `instructions/index.md` links.

## Completion checklist (do not skip)

- [ ] All Acceptance Criteria verified and checked off individually
- [ ] Fresh `/verify-simon` subagent returned `PASS`
- [ ] Ticket status updated and committed
