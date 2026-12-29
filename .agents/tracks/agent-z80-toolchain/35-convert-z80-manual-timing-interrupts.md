# 35 - Convert Z80 CPU User Manual: Timing & Interrupt Response (PDF 21–34)

Status: resolved
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert the remaining two sections of Chapter 1 of `content/public/pdf/z80_cpu_user_manual.pdf` (Zilog UM008011-0816, Aug 2016) into high-quality verbatim Markdown under `source-material/verbatim-extracts/z80_cpu_user_manual/`:
  1. `timing.md` — PDF 21 (`from Timing`) through PDF 31 (`until Interrupt Response`), printed pages 7–17, Figures 4–15.
  2. `interrupt-response.md` — PDF 31 (`from Interrupt Response`) through PDF 34 (full), printed pages 17–20, Figures 16–17, Table 1.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full before extracting.
  2. Follow every accepted convention in `settings.md`:
     - Keep YAML frontmatter matching `architectural-overview.md` and `pin-functions.md`, including `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `pageCoverage`, and `possibleTypos` (when any exist).
     - Use `[SIGNAL]{.overline}` bracketed spans for all active-low overlined signals (e.g., `[MREQ]{.overline}`, `[M1]{.overline}`, `[IORQ]{.overline}`, `[RD]{.overline}`, `[WR]{.overline}`, `[RFSH]{.overline}`, `[WAIT]{.overline}`, `[INT]{.overline}`, `[NMI]{.overline}`, `[HALT]{.overline}`, `[BUSREQ]{.overline}`, `[BUSACK]{.overline}`, `[RESET]{.overline}`). Inspect rendered `pdftoppm` PNGs to catch every overbar — `pdftotext` strips them.
     - Crop all vector diagrams (**Figures 4–17**) with `../.agents/skills/pdf-to-markdown-high-quality/scripts/crop_figure.py` (diagram-only, tight viewBox, white background) into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-4.svg` through `fig-17.svg`, placing captions as Markdown directly below each image (`Figure N. Title {.caption}`). Visually inspect rendered SVGs/PNGs to verify no clipped labels or Zilog header logo contamination.
     - Preserve Table 1 faithfully in Markdown.
     - Handle the PDF 31 split page cleanly: Figure 15 (`Power-Down Release Cycle, #3 of 3`) belongs at the end of `timing.md` (`until Interrupt Response`), and `## Interrupt Response` starts `interrupt-response.md` (`from Interrupt Response`).
  3. Update `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` (`Progress`, `Page coverage` including split page 31, and any new `Known oddities` discovered).
  4. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on both `timing.md` and `interrupt-response.md` and verify both pass cleanly.
  5. Remove any temporary `pdftoppm` PNGs / XML dumps before finishing so `git status --short` is clean.

## Acceptance Criteria

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/timing.md` (PDF 21 `from Timing` – PDF 31 `until Interrupt Response`) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, and passes `check_extract.py`.
- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/interrupt-response.md` (PDF 31 `from Interrupt Response` – PDF 34) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, Table 1 preserved, and passes `check_extract.py`.
- [x] Cropped SVG figures `fig-4.svg` through `fig-17.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/`, have tight diagram-only viewBoxes with white backgrounds, and are visually checked.
- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` accurately records `timing.md` and `interrupt-response.md` (`written`) and split page 31 in `Progress` and `Page coverage`.
- [x] No temporary `pdftoppm` PNG renders or XML dumps remain in the working tree.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/timing.md`.
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/interrupt-response.md`.
3. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`) and `[SIGNAL]{.overline}` syntax in both files.
4. Inspect SVG viewBoxes and visual crops for `fig-4.svg`..`fig-17.svg` and confirm clean `git status --short`.

## Changes made 2026-12-29

- Model: unknown
- **Why**: Completed verbatim Markdown conversion of the remaining two sections of Chapter 1 of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 21–34, printed 7–20) with cropped vector SVG diagrams (Figures 4–17), Table 1, and visually verified `[SIGNAL]{.overline}` active-low notation.
- **Special things to note**:
  - Split pages handled cleanly: PDF 21 (`from Timing` in `timing.md`) and PDF 31 (`until Interrupt Response` in `timing.md`; `from Interrupt Response` in `interrupt-response.md`).
  - Table 1 (spanning PDF 32–33) is joined into a single Markdown table with `[Table 1: Interrupt Enable/Disable, Flip-Flops]` caption. Visual verification caught a row-merge gap in `dump_table_grid.py` on PDF 32 (`LD A,I` and `LD A,R` rows).
  - All 14 vector diagrams (`fig-4.svg`–`fig-17.svg`) were cropped via `crop_figure.py --bbox` (diagram-only, white background, zero embedded bitmaps / Zilog header logo contamination), with Markdown captions (`Figure N. Title {.caption}`) placed directly underneath.
  - Preserved source PDF typos/inconsistencies verbatim in both `possibleTypos` frontmatter and `settings.md` (notably `ANT` instead of overlined `INT` on PDF 30, `El` instead of `EI` on PDF 32, `RD or NMI` in Figure 11, `WR. IORQ,` in Figure 8, `recycled` on PDF 33, and `Figures 9 and 10 on page 13` where Figure 10 is on printed 14).
- **Change outline**:
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/timing.md` (PDF 21–31, Figures 4–15, 32 `[SIGNAL]{.overline}` spans).
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/interrupt-response.md` (PDF 31–34, Figures 16–17, Table 1, 7 `[SIGNAL]{.overline}` spans).
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-4.svg` through `fig-17.svg`.
  - Updated `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` (`Progress`, `Page coverage` including split page 31, and `Known oddities`).

## Verification brake

- **2026-12-29 — PASS** (Fresh `/verify-simon` Subagent ID: `c_cd23d98ff7268598`, Model: `unknown`, audited `5469008..f2871c2`):
  - `check_extract.py`: `timing.md` `PASS` (`2209/2514` words, ratio `0.88`; split-trimmed `2332/2210`); `interrupt-response.md` `PASS` (`1379/1380` words, ratio `1.00`).
  - Valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `32` + `7` `[SIGNAL]{.overline}` spans (0 raw HTML overlines), Table 1 joined cleanly across PDF 32–33, clean split on PDF 31.
  - All 14 SVGs (`fig-4.svg`..`fig-17.svg`) verified valid XML with tight diagram-only `viewBox`, white background `<rect>`, and zero embedded `<image>` logos.
  - Clean `git status --short`.

## Code improvement opportunities

- `dump_table_grid.py` merged rows / omitted the separator between `LD A,I` and `LD A,R` on PDF 32 when horizontal rules are thin/missing; visual inspection against `pdftoppm` PNGs caught it. Consider adding a fallback warning when column header/row counts look inconsistent with XML `top` clusters.
- `crop_figure.py --suggest` captures the caption line inside the suggested bbox; adding a `--no-caption` flag would streamline diagram-only SVG extraction for repos that emit Markdown captions underneath.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
