---
description: "Project-specific PDF conversion rules for verbatim extracts in this repo. Use with the shared pdf-to-markdown-high-quality skill whenever converting an official source PDF (sdk83pguide or later) into Markdown under source-material/verbatim-extracts/."
---

# Project-specific PDF conversion rules

This file is the extra rules for **this repo**. The process and the general rules live in the shared **pdf-to-markdown-high-quality** skill (`../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`). Read that first. Do not copy those rules here.

## Where files go

- Verbatim extract: `source-material/verbatim-extracts/<pdf-stem>/`
- PDF-specific settings + document map: `source-material/verbatim-extracts/<pdf-stem>/settings.md`
- Images: `source-material/verbatim-extracts/<pdf-stem>/images/`
- One Markdown file per section. No new dumps in `source-material/others/`.
- Do not write live site pages under `content/` in this pass. How an extract becomes a published page is ticket 23.
- After writing a section, point `content/temp/index.md` at that extract so it can be previewed at `http://localhost:5173/temp`:

  ```
  <!-- @include: ../../source-material/verbatim-extracts/<pdf-stem>/<file>.md -->
  ```

  Copy extract images into `content/temp/images/` only (local preview). Do not copy them into `content/images/` or other published folders.

For `sdk83pguide.pdf`, read `source-material/verbatim-extracts/sdk83pguide/settings.md` before you extract.

This repo’s `scripts/pdf-*.sh` wrappers are optional. Fate of those scripts is ticket 21.

## This repo’s extra rules

- Wrap code labels, memory addresses, and variable/function names in backticks when they appear in prose. Leave them raw inside a fenced code block.
- **Calculator keys.** Official TI PDFs (this guide, the Guidebooks, sysroutines) often draw keys in a custom icon font. `pdftotext` / XML emit junk letters (`Œ`, `‘`, private-use codes). Each PDF’s `settings.md` holds a growing **key map** (extracted character → `<kbd>NAME</kbd>`). Look that map up. A new glyph: flag it, do not guess, add a row after the human names it. A normal letter or digit that is clearly a key (the **2** key) also becomes `<kbd>2</kbd>`.
- Boxed notes, warnings, and tips → VitePress containers. VitePress has five styles: `info`, `tip`, `warning`, `danger`, `details`. Put the style first, then a custom label. Notes in this guide:

```
::: info Note:
...
:::
```
- Headerless two-column lists (name | meaning) use the multimd headerless form (`-|-`). Use this whenever the PDF hangs a short label next to a longer meaning — routine names, `Inputs:` / `Outputs:`, `B` register = …, type lists — even if there are no drawn rules. Ask if a header would invent a column the PDF does not have.
- **List indent** follows the skill’s **text column** rule. Find the column of this item’s first word. A top-level `- Item` is column 2. A nested `  - Item` is column 4. A top-level `1. Item` is column 3. A nested numbered item is further in. Prose, tables, notes, fences, and figures under an item start at **that item’s** text column. Extra spaces past that column become a code block.
- **Drawn figures** (this guide’s RAM maps, and the same style in the Guidebooks) go to SVG with the skill’s `crop_figure.py`. Do not leave them as a full-page render. The helper already paints a white background — do not add a VitePress-only CSS rule for that. The SVG crop includes the `Fig. N:` caption. Link the image only; do not add a `**Fig. N:**` line under it.
- **Debugger / calculator screenshots** from `pdfimages` may sit on a wide white Word canvas (this guide: 528 px on PDF 142–143). Trim flush with the window chrome (`crop_figure.py --trim`, no extra pad). That empty field is in the original embed.
- **Code fences in a list** use two layers (see the skill). Backticks sit at the item’s text column. Inside the fence, labels stay in column 1 of the code and opcodes stay at 4 spaces. A flush-left fence ends the list.
- **Byte-map tables** (archive format, symbol-table maps): run the skill’s `dump_table_grid.py` on that PDF page before you write the table. One HTML row per `Row N`. Soft-wrapped heading text is one string, joined with a space. Use `<br>` only for a hard line break the PDF is forcing (rare). Do not turn each `pdftotext` line into a table row.
- **Hanging name|meaning lists:** do not leave these as loose paragraphs. Write a short headerless table so the labels line up. One table per function when the block is a function plus its Inputs/Outputs. A shared Inputs (or similar) block that applies to more than one function is its own table. Two blank lines between consecutive tables — VitePress joins them if you leave only one. Several values under one label: one cell, `<br>` between items. Stacked result lines in the meaning column: one cell with `<br>` too.
- Write the whole section. Do not replace a table, listing, or multi-paragraph block with “see the source PDF” or “see tables in the source”.
- Frontmatter on each section file:

```yaml
---
source: sdk83pguide.pdf
pdfPages: "51-52"
printedPages: "41-42"
section: Deleting Variables
pageCoverage: "51 full; 52 until heading Archiving and Unarchiving"
possibleTypos:
  - "If the contents is non-zero (DelVar)"
---
```

Use the real range and title. YAML: quote a whole string, or quote none of it.

Progress lives in that PDF’s `settings.md`. Read it before you pick a section. Update the row after you write, and again when the human accepts.

## Check

```bash
python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/check_extract.py \
  source-material/verbatim-extracts/sdk83pguide/<file>.md
```

Then complete the skill’s checklist and ask the human to accept the section. Until 2–3 accepted examples exist, do not start the next section.
