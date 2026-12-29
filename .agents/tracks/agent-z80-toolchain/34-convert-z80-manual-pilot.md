# 34 - Convert Z80 CPU User Manual PDF to Markdown (Document Map + First 2 Pilot Sections)

Status: ready-for-review
Type: feature
Review: gate
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Eliminate the need for AI agents to dig through the 332-page `content/public/pdf/z80_cpu_user_manual.pdf` (Zilog UM008011-0816, Aug 2016) by setting up the high-quality verbatim Markdown conversion pipeline and producing the **Document Map (`settings.md`) plus the first 2 pilot sections** for CEO review before converting the rest of the manual.
- **Action Steps**:
  1. Follow `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md` and `.agents/instructions/pdf-conversion.md` verbatim.
  2. **Step 2 (Document Map)**: Create `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` and `source-material/verbatim-extracts/z80_cpu_user_manual/images/` with all required fields:
     - `pdf`: `content/public/pdf/z80_cpu_user_manual.pdf`
     - `output`: `source-material/verbatim-extracts/z80_cpu_user_manual/`
     - `images`: `source-material/verbatim-extracts/z80_cpu_user_manual/images/`
     - `pages`: `332`, `tagged`: `yes`, `scope`: `PDF 15-330` (printed 1–316; skip cover/legal/revision/TOC/figures/tables lists PDF 1–14 and Customer Support PDF 331–332), `default-code-language`: `asm`.
     - Verified `page-map` (`Printed N = PDF N - 14` across PDF 15–330), complete `toc` (condensed or full faithfully matching PDF 5–10), `headers-footers` (`Z80 CPU User Manual`, printed page number, `UM008011-0816`, section footer), `known-oddities` (active-low overbar signal notation, vector figures vs. Zilog header JPEG object 1025, tagged PDF structure), `progress`, and `page-coverage`.
  3. **Pilot Section 1 (`architectural-overview.md`, PDF 15–18, printed 1–4)**:
     - Extract using `pdfinfo -struct` / `pdfinfo -struct-text`, `pdftotext -layout`, `pdftohtml -xml -i`, `pdftoppm` renders (inspect renders visually!), and `crop_figure.py` for **Figure 1** (Z80 CPU Block Diagram, PDF 15) and **Figure 2** (CPU Register Configuration, PDF 16) as crisp cropped SVGs in `source-material/verbatim-extracts/z80_cpu_user_manual/images/`.
     - Write `source-material/verbatim-extracts/z80_cpu_user_manual/architectural-overview.md` word-for-word with valid YAML frontmatter, matching headings, lists, bold/italic/monospace, active-low notation, and `possibleTypos` if any exist (never silently fix PDF typos).
     - Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/architectural-overview.md`.
  4. **Pilot Section 2 (`pin-functions.md`, PDF 19–21 `until Timing`, printed 5–7)**:
     - Extract PDF 19–21 using the full tagged extract set + `pdftoppm` renders.
     - Crop **Figure 3** (Z80 CPU I/O Pin Configuration, PDF 19) to SVG via `crop_figure.py`.
     - Write `source-material/verbatim-extracts/z80_cpu_user_manual/pin-functions.md` word-for-word, stopping cleanly before the `Timing` heading on PDF 21.
     - Record the split page (`21 | until Timing | pin-functions.md | written` and `21 | from Timing | timing.md | none`) in `settings.md` `page-coverage` and add the `timing.md` (`none`) row in `progress`.
     - Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/pin-functions.md`.
  5. Leave both pilot sections in `source-material/verbatim-extracts/z80_cpu_user_manual/` with status `written` (do NOT move to `content/` or mark `accepted` yet — wait for CEO review!).

## Acceptance Criteria

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` exists with every required field populated (`pdf`, `output`, `images`, `pages`, `tagged`, `scope`, `default-code-language`, `page-map`, `toc`, `headers-footers`, `known-oddities`, `progress`, `page-coverage`).
- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/architectural-overview.md` (PDF 15–18) and `pin-functions.md` (PDF 19–21 `until Timing`) are complete verbatim extracts passing `check_extract.py` (taking split-page word count into account on PDF 21).
- [x] Cropped SVG figures (`fig-1.svg`, `fig-2.svg`, `fig-3.svg`) exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/`, have clean tight viewBoxes (not full letter pages) with white backgrounds, and are visually inspected.
- [x] `settings.md` `progress` and `page-coverage` accurately track PDF 15–21 including the split page on PDF 21 (`until Timing` / `from Timing`).
- [x] No temporary `pdftoppm` PNG renders or XML dumps are left untracked or committed to Git.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/architectural-overview.md`.
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/pin-functions.md`.
3. Inspect `settings.md`, both Markdown files, and all 3 cropped SVG figures (`fig-1.svg`, `fig-2.svg`, `fig-3.svg`).
4. Confirm `git status --short` has no stray temp files.

## Changes made 2026-12-29

- Model: unknown
- **Why**: Establish the Z80 CPU User Manual (`UM008011-0816`) verbatim Markdown extraction pipeline with a verified document map and 2 pilot sections (PDF 15–21) for CEO review before converting the rest of the 332-page manual.
- **Special things to note**:
  - Active-low overbars are rendered using inline HTML `<span style="text-decoration: overline">SIGNAL</span>` (standalone in VitePress, grep-friendly for signal names, handles partial overbars like `B/<span style="text-decoration: overline">W</span>`, and mechanically reversible to `/SIGNAL` or `~SIGNAL` if preferred).
  - Source PDF typos and diagram inconsistencies are preserved verbatim and recorded in `possibleTypos` / `settings.md` `known-oddities` (e.g., `programing` and `sections performs` on PDF 18, duplicate `B'` in Figure 2, `BUSRQ` / overlined `CLK` in Figure 3 vs prose, missing overbar on first `BUSREQ` occurrence in PDF 20 prose).
  - `Pin Description` (PDF 18 stub heading + 1 sentence) stays at the end of `architectural-overview.md` per Ticket 34 scope; flagged for Simon's preference.
  - Both pilot sections remain in `source-material/verbatim-extracts/z80_cpu_user_manual/` with status `written` (not moved to `content/` or marked `accepted`).
- **Change outline**:
  - `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` — full document map (`pdf`, `output`, `images`, `pages: 332`, `tagged: yes`, `scope: PDF 15–330`, `default-code-language: asm`, verified `page-map`, faithful `toc`, `headers-footers`, `known-oddities`, `progress`, `page-coverage` including split page 21).
  - `source-material/verbatim-extracts/z80_cpu_user_manual/architectural-overview.md` — verbatim extract of PDF 15–18 (printed 1–4); `check_extract.py` ratio `0.96 PASS`.
  - `source-material/verbatim-extracts/z80_cpu_user_manual/pin-functions.md` — verbatim extract of PDF 19–21 `until Timing` (printed 5–7); `check_extract.py` ratio `0.75 PASS` (split page 21).
  - `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-{1,2,3}.svg` — tight diagram-only vector SVG crops with white background (`430×262`, `321×197`, `453×394` pt).

## Verification brake

- **2026-12-29 — PASS** (Fresh `/verify-simon` Subagent ID: `c_fa525cf123da6184`, Model: `unknown`, audited `7b2e481..302c968`):
  - `check_extract.py`: `architectural-overview.md` `PASS` (`1200/1247` words, ratio `0.96`); `pin-functions.md` `PASS` (`812/1076` words, ratio `0.75` due to PDF 21 split page before `Timing`).
  - YAML frontmatter (`yaml.safe_load`) valid on both files.
  - SVG viewBoxes & white backgrounds verified (`fig-1.svg` `430×262`, `fig-2.svg` `321×197`, `fig-3.svg` `453×394` pt).
  - Word-level `difflib` check vs. `pdftotext` confirmed zero missing sentences, zero dropped footnotes, and verbatim typo preservation.
  - Clean `git status --short` (no stray PNG/XML temp files).

## Code improvement opportunities

- `crop_figure.py --suggest` only matches `Fig. N:` / `Figure N:` captions and misses Zilog's `Figure N.` format; supporting period-delimited figure captions would speed up converting the remaining 38 figures in this manual.
- `check_extract.py` does not account for split-page `pageCoverage` spans when computing the PDF word count denominator; optionally passing or parsing `until`/`from` spans would avoid false-low ratio warnings on split pages.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
