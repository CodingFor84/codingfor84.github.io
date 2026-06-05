# Images for TI-83 Plus Developer Guide

This directory contains diagram and figure assets extracted from `source-material/others/sdk83pguide.pdf`.

## Current Images
- `fig-2-1-architecture.png`: Cropped diagram of the TI-83 Plus architecture layers (pyramid, Fig. 2.1).
- `fig-2-5-flash-rom-structure.png`: Cropped detailed Flash ROM memory map (Fig. 2.5 and related).
- `full-pages/`: Full-page renders (at 150/200 DPI) kept as reference/context for verification or if more surrounding text is needed. Not for direct embedding.

## Extraction & Cropping Process (Improved)
1. **Identify figure page(s)**: Use `pdftotext -layout ... | grep -n "Fig. 2.X"` or TOC. Note both PDF reader page number (user feedback convention) and embedded header number.

2. **Render page at high quality** (poppler):
   ```
   pdftoppm -png -f <reader-page> -l <reader-page> -r 200 \
     "source-material/others/sdk83pguide.pdf" \
     "content/ti-84-asm/dev-guide/images/fig-2-1-foo-hires"
   ```
   (Use 150-300 DPI; 200 is good balance for diagrams.)

3. **Crop to diagram only** (macOS `sips`; no ImageMagick/Pillow assumed):
   - Inspect size: `sips -g pixelWidth -g pixelHeight the-hires-0NN.png`
   - Typical page render ~1700x2200 at 200 DPI.
   - Crop off header (top ~7-10%, ~160 px), footer (bottom ~5-8%), and side margins (~80 px).
   - Command (adjust offsets/dims per figure; test iteratively):
     ```
     sips --cropOffset 160 80 --cropToHeightWidth 1750 1520 \
       "fig-2-1-foo-hires-013.png" --out "fig-2-1-foo.png"
     ```
   - Move full renders to `full-pages/` for reference:
     ```
     mkdir -p full-pages
     mv *hires*.png *-[0-9][0-9][0-9].png full-pages/
     ```

4. **For real embedded bitmap figures** (later in PDF, page 66+):
   - `pdfimages -png -j "sdk83pguide.pdf" images/fig-`
   - This pulls actual image objects cleanly (no surrounding page text). Rename by figure number.

5. **Naming convention**:
   - `fig-<chapter>-<num>-<short-desc>.png` (e.g. `fig-2-5-flash-rom-structure.png`)
   - Keep full-page renders in `full-pages/` with original render name if needed for audit.

6. **Embedding in Markdown** (from subdirs like `ti-83-plus-specific-information/`):
   ```markdown
   ![Fig. 2.1: TI-83 Plus Architecture](../images/fig-2-1-architecture.png)
   ```
   - Add caption text around it for accessibility/SEO.
   - For very large diagrams, consider adding width/height attrs if VitePress config allows, or post-process.

7. **Optimization & quality**:
   - Higher DPI (250-300) for critical diagrams.
   - After crop, you can downscale if final PNG >150KB: `sips -Z 1400 fig-xxx.png --out fig-xxx.png`
   - Future: Add `optipng` or similar for compression if installed.
   - Always compare cropped result visually against the PDF page render (use `read_file` tool on PDF or open the full-page PNG).

## Why full pages were a problem
Initial `pdftoppm` calls produced complete pages (headers, body text, footers). This duplicated Markdown content and made diagrams hard to focus on. Cropping (or `pdfimages` for bitmaps) solves it.

## Future Improvements
- Add a helper script in `scripts/extract-figures.sh` (or Python if Pillow/pymupdf added) that takes page + approximate crop rect or auto-trims whitespace.
- For vector-heavy figures: `pdftocairo -svg -f N -l N ...` then inline or extract `<svg>` fragment (more complex but resolution-independent).
- Track figures in a manifest (page + caption + MD location).
- See main [AGENTS.md](../../../../../AGENTS.md) "PDF Conversion Learnings" section for more context, page numbering notes (reader vs embedded), and general conversion rules.

Update this README and AGENTS.md when the process evolves or new figures are added.
