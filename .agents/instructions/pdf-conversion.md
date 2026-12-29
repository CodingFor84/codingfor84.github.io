---
description: "Project-specific PDF conversion rules for verbatim extracts in this repo. Use with the shared pdf-to-markdown-high-quality skill whenever converting an official source PDF (sdk83pguide or later) into Markdown under source-material/verbatim-extracts/."
---

# Project-specific PDF conversion rules

This file is the extra rules for **this repo**. The process and the general rules live in the shared **pdf-to-markdown-high-quality** skill (`../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`). Read that first. Do not copy those rules here.

## Where files go

- **Waiting room** (while converting): `source-material/verbatim-extracts/<pdf-stem>/`
- PDF-specific settings + document map: `source-material/verbatim-extracts/<pdf-stem>/settings.md`
- Waiting-room images: `source-material/verbatim-extracts/<pdf-stem>/images/`
- One Markdown file per section. No new dumps in `source-material/others/`.
- **Publish ([ticket 23](../tracks/dev-guide/23-verbatim-extract-publish-path.md)):** waiting room, then move. After a section is accepted for the live site, the page lives under `content/` and that is the only maintained copy. For `sdk83pguide`, publish to `content/ti-84-asm/dev-guide/<chapter>/` with images in that chapter’s `images/` folder. Preview on the live VitePress route, not `content/temp/`.
- **Sidebar:** every live page under `content/` needs a matching item in `content/.vitepress/config.ts` in the same write. Put it in PDF order under the right chapter group (`'/ti-84-asm/dev-guide/'`). A page with no sidebar link is missing from the menu and is easy to miss in preview. Do this even if an earlier slice said not to touch `config.ts` — that skip is only for `settings.md` when the human names that file. A new live page still needs the menu row. Do not add a sidebar link for a file that does not exist yet.
- Do not keep a second rewritten book. Official SDK pages stay verbatim.

For `sdk83pguide.pdf`, read `source-material/verbatim-extracts/sdk83pguide/settings.md` before you extract.

This repo’s `scripts/pdf-*.sh` wrappers are optional. Fate of those scripts is [ticket 21](../tracks/dev-guide/21-leftover-sdk-conversion-scripts.md).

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
- **Drawn figures** (this guide’s RAM maps, and the same style in the Guidebooks) go to SVG with the skill’s `crop_figure.py`. Do not leave them as a full-page render. The helper already paints a white background — do not add a VitePress-only CSS rule for that.
- **Table captions.** Keep the same indent as the table.

  **Markdown tables** use the `markdown-it-multimd-table` form: square brackets on their own line immediately after the table.

  ```
  [Table 2.1: System Flags]
  ```

  **HTML `<table>`** captions sit just before the closing `</table>` tag. Use `<caption>…</caption>`. Do not use the square-bracket form.

  ```
    <caption>Table 2.11: Format of Archive Stored Variables</caption>
    </table>
  ```

- **Figure captions.** When the caption is page text (not already in the image), put it on a separate paragraph directly below the figure. Keep the same indent as the image. `Fig. N:`, then the title, then `{.caption}` at the end of that same line.

  ```
  Fig. 2.9: Home Screen Display Mapping {.caption}
  ```

  If an already-shipped crop still includes the `Fig. N:` line, do not add a second markdown caption. Debugger screenshots with no `Fig. N` caption stay without one.
- **Debugger / calculator screenshots** from `pdfimages` may sit on a wide white Word canvas (this guide: 528 px on PDF 142–143). Trim flush with the window chrome (`crop_figure.py --trim`, no extra pad). That empty field is in the original embed.
- **Code fences in a list** use two layers (see the skill). Backticks sit at the item’s text column. Inside the fence, labels stay in column 1 of the code and opcodes stay at 4 spaces. A flush-left fence ends the list.
- **VitePress tables.** Do not put Markdown (`**bold**`, backticks, lists, fences) inside an HTML `<table>` — VitePress will not render it. Prefer a **Markdown table** when the grid is simple (no rowspan; simple `||` colspans are supported). Note that `content/.vitepress/config.ts` does **not** enable `rowspan: true` in `markdown-it-multimd-table`, so never use `^^` rowspan syntax. HTML that VitePress already allows (`<br>`, `<kbd>`, `<code>`, `<pre>`) is fine inside Markdown table cells. Use `<br>` for a hard line break the PDF is forcing. If a cell needs a short listing, use `<pre><code>` in that cell. For complex multi-level tables needing rowspans or tighter layout control, use a raw HTML `<table>` and format every cell with HTML (`<strong>`, `<code>`, `<br>`), never Markdown.
- **Byte-map tables** (archive format, symbol-table maps): run the skill’s `dump_table_grid.py` on that PDF page before you write the table. One HTML row per `Row N`. Soft-wrapped heading text is one string, joined with a space. Use `<br>` only for a hard line break the PDF is forcing (rare). Do not turn each `pdftotext` line into a table row. Inside those HTML tables, HTML tags only.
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
