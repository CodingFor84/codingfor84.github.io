# 36 - Convert Z80 CPU User Manual: Hardware/Software Implementation & Instruction Types/Addressing Modes (PDF 35–52)

Status: resolved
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

- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/hardware-and-software-implementation.md` (PDF 35–45) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, raw `asm` code listings, Tables 2–3 preserved, and passes `check_extract.py`.
- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/instruction-types-and-addressing-modes.md` (PDF 46–52) is a complete verbatim extract with valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` overbars verified against page renders, and passes `check_extract.py`.
- [x] Cropped SVG figures `fig-18.svg` through `fig-31.svg` exist in `source-material/verbatim-extracts/z80_cpu_user_manual/images/`, have tight diagram-only viewBoxes with white backgrounds, and are visually checked.
- [x] `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` accurately records `hardware-and-software-implementation.md` and `instruction-types-and-addressing-modes.md` (`written`) and PDF 35–52 in `Progress` and `Page coverage`.
- [x] No temporary `pdftoppm` PNG renders or XML dumps remain in the working tree.

## Steps to verify

1. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/hardware-and-software-implementation.md`.
2. Run `python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py source-material/verbatim-extracts/z80_cpu_user_manual/instruction-types-and-addressing-modes.md`.
3. Verify YAML frontmatter (`source: z80_cpu_user_manual.pdf`) and `[SIGNAL]{.overline}` syntax in both files.
4. Inspect SVG viewBoxes and visual crops for `fig-18.svg`..`fig-31.svg` and confirm clean `git status --short`.

## Changes made 2026-12-29

- Model: unknown
- **Why**: Convert Z80 CPU User Manual Chapter 2 (PDF 35–45) and Chapter 3a (PDF 46–52) into verbatim Markdown with cropped vector SVGs and verified active-low signal overbars.
- **Special things to note**:
  - Kept all source PDF typos and OCR artifacts verbatim and logged them in `possibleTypos` frontmatter and `settings.md` (`Known oddities`).
  - Cropped Figures 18–31 using visually verified diagram-only bounding boxes (excluding captions and Zilog logo JPEG object 1025) with white backgrounds and tight viewBoxes.
  - Subagent spawning (`invoke_subagent`) is unavailable in this subagent environment; per Verification Handoff Rule, stopped after Step 7 keeping `Status: claimed` and committed locally without pushing for parent Overseer to spawn a fresh `/verify-simon` subagent.
- **Change outline**:
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/hardware-and-software-implementation.md` (PDF 35–45, Figures 18–24, Tables 2–3, `check_extract.py`: ratio 1.13 PASS)
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/instruction-types-and-addressing-modes.md` (PDF 46–52, Figures 25–31, `check_extract.py`: ratio 0.99 PASS)
  - Added `source-material/verbatim-extracts/z80_cpu_user_manual/images/fig-18.svg` through `fig-31.svg` (14 vector SVGs, zero embedded raster images)
  - Updated `source-material/verbatim-extracts/z80_cpu_user_manual/settings.md` (`Known oddities`, `Progress`, and `Page coverage` for PDF 35–52)

## Verification brake

- **2026-12-29 — PASS** (Fresh `/verify-simon` Subagent ID: `c_ffcdd3dacce06f4b`, Model: `unknown`, audited `5469008..57c546b`):
  - `check_extract.py`: `hardware-and-software-implementation.md` `PASS` (`2797/2473` words, ratio `1.13`); `instruction-types-and-addressing-modes.md` `PASS` (`2164/2185` words, ratio `0.99`).
  - Valid YAML frontmatter (`source: z80_cpu_user_manual.pdf`), `[SIGNAL]{.overline}` verified against PDF 37, raw `asm` listings, Tables 2–3 verified verbatim against PDF 44–45.
  - All 14 SVGs (`fig-18.svg`..`fig-31.svg`) verified valid XML with tight diagram-only `viewBox`, white background `<rect>`, and zero embedded raster `<image>` logos.
  - Clean `git status --short` (zero stray temp files).

## Code improvement opportunities

- `crop_figure.py --suggest` spans from top-of-page to caption on multi-figure pages (e.g., Fig 22 on PDF 38 overlapped Fig 21); bounding each figure search below the previous caption/prose block would reduce manual `--bbox` tuning on future Z80 manual tickets.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
