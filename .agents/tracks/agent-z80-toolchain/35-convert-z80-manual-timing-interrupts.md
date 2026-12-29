# 35 - Convert Z80 CPU User Manual: Timing & Interrupt Response (PDF 21–34)

Status: ready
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

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/timing.md` (PDF 21 `from Timing` – PDF 31 `until Interrupt Response`) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, and passes `check_extract.py`.
- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/interrupt-response.md` (PDF 31 `from Interrupt Response` – PDF 34) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, Table 1 preserved, and passes `check_extract.py`.
- [ ] Cropped SVG figures `fig-4.svg` through `fig-17.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/`, have tight diagram-only viewBoxes with white backgrounds, and are visually checked.
- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` accurately records `timing.md` and `interrupt-response.md` (`written`) and split page 31 in `Progress` and `Page coverage`.
- [ ] No temporary `pdftoppm` PNG renders or XML dumps remain in the working tree.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/timing.md`.
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/interrupt-response.md`.
3. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`) and `[SIGNAL]{.overline}` syntax in both files.
4. Inspect SVG viewBoxes and visual crops for `fig-4.svg`..`fig-17.svg` and confirm clean `git status --short`.

## Changes made

- *(to be filled during implementation)*

## Verification brake

- *(to be filled by fresh `/verify-simon` subagent)*

## Code improvement opportunities

- *(to be filled if applicable)*

## Completion checklist (do not skip)

- [ ] All Acceptance Criteria verified and checked off individually
- [ ] Fresh `/verify-simon` subagent returned `PASS`
- [ ] Ticket status updated and committed
