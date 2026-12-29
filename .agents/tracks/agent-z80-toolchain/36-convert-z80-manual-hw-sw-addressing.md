# 36 - Convert Z80 CPU User Manual: Hardware/Software Implementation & Instruction Types/Addressing Modes (PDF 35–52)

Status: ready
Type: feature
Review: batch
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Convert Chapter 2 (`Hardware and Software Implementation`) and the first half of Chapter 3 (`Z80 CPU Instructions`: Instruction Types & Addressing Modes) of `content/public/pdf/z80_cpu_user_manual.pdf` (Zilog UM008011-0816, Aug 2016) into high-quality verbatim Markdown under `source-material/verbatim-extracts/z80_cpu_user_manual/`:
  1. `hardware-and-software-implementation.md` — PDF 35–45 (full), printed pages 21–31, Figures 18–24, Tables 2–3.
  2. `instruction-types-and-addressing-modes.md` — PDF 46–52 (full), printed pages 32–38, Figures 25–31.
- **Action Steps**:
  1. Read `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`, `.agents/instructions/pdf-conversion.md`, and `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` in full before extracting.
  2. Follow every accepted convention in `settings.md`:
     - Keep YAML frontmatter matching `architectural-overview.md` and `pin-functions.md`, including `source: z80_cpu_user_manual.pdf`, `pdfPages`, `printedPages`, `section`, `pageCoverage`, and `possibleTypos` (when any exist).
     - Use `[SIGNAL]{.overline}` bracketed spans for all active-low overlined signals (verify against `pdftoppm` page PNGs — `pdftotext` strips overbars).
     - Keep assembly code listings in raw ` ```asm ` fenced code blocks with original spacing/columns preserved (no inline Markdown inside code fences).
     - Preserve Tables 2 and 3 (and any inline tables) faithfully in Markdown.
     - Crop all vector diagrams (**Figures 18–31**) with `../.agents/skills/pdf-to-markdown-high-quality/scripts/crop_figure.py` (diagram-only, tight viewBox, white background) into `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-18.svg` through `fig-31.svg`, placing captions as Markdown directly below each image (`Figure N. Title {.caption}`). Visually inspect rendered SVGs/PNGs to verify no clipped labels or Zilog header logo contamination.
  3. Update `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` (`Progress`, `Page coverage` for PDF 35–52, and any new `Known oddities` discovered).
  4. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py` on both `hardware-and-software-implementation.md` and `instruction-types-and-addressing-modes.md` and verify both pass cleanly.
  5. Remove any temporary `pdftoppm` PNGs / XML dumps before finishing so `git status --short` is clean.

## Acceptance Criteria

- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/hardware-and-software-implementation.md` (PDF 35–45) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, raw `asm` code listings, Tables 2–3 preserved, and passes `check_extract.py`.
- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/instruction-types-and-addressing-modes.md` (PDF 46–52) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, and passes `check_extract.py`.
- [ ] Cropped SVG figures `fig-18.svg` through `fig-31.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/`, have tight diagram-only viewBoxes with white backgrounds, and are visually checked.
- [ ] `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` accurately records `hardware-and-software-implementation.md` and `instruction-types-and-addressing-modes.md` (`written`) and PDF 35–52 in `Progress` and `Page coverage`.
- [ ] No temporary `pdftoppm` PNG renders or XML dumps remain in the working tree.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/hardware-and-software-implementation.md`.
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/instruction-types-and-addressing-modes.md`.
3. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`) and `[SIGNAL]{.overline}` syntax in both files.
4. Inspect SVG viewBoxes and visual crops for `fig-18.svg`..`fig-31.svg` and confirm clean `git status --short`.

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
