# Checklist — symbol-table-structure.md

PDF pages 61–65 (printed 51–55). Section: **Symbol Table Structure**. Next heading **Floating Point Stack (FPS)** is on PDF 66.

- [x] Headings match the PDF (wording and level) — `## Symbol Table Structure`; `### Program, AppVar, Group` / `### Lists` / `### Real, Cplx, Mat, EQU, GDB, Pict` (blue 21pt in the PDF; nested under this section)
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — field list starts on 63 (`T`) and ends on 64 (`Variable names`)
- [x] List children start at the item’s text column — nested `–` items at column 4; Note, Table 2.16, and the two type tables at the parent item’s column
- [x] Tables joined across pages; right table style chosen or asked — byte-maps are HTML; Bit/Flag and Object Type tables are Markdown with headers
- [x] Consecutive Markdown tables have two blank lines between them — Bit table and Object Type table
- [x] Boxed tables: ran `dump_table_grid.py` plus a raw SVG rule dump on 62 and 64. One HTML row per `Row N`. Soft wraps space-joined (`Second token of name`). Stacked cell labels (`8 characters max`, `5Dh`, `3Fh`) use `<br>`
- [x] Code fences have a language — `asm`, 4-space opcodes; labels in column 1
- [x] Bold / italic / monospace match the page — addresses and equates in backticks
- [x] Paragraph breaks match, or are flagged — PAGE wrap is one sentence
- [x] Boxes are boxes — NL `Note:` is `::: info Note:`
- [x] Figures cropped and linked — Fig. 2.6 cropped SVG from PDF 61 (`images/fig-2-6-symbol-table-structure.svg`); `pdfimages` empty on 61–65 (drawn figure). Caption is in the SVG; no markdown restatement
- [x] Multi-column reading order — single column body
- [x] In-text page references left as-is and flagged — “See Naming Conventions”
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed; wording left as in the PDF
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. Fig. 2.6 is drawn, not an embedded bitmap. Cropped SVG (`crop_figure.py`, white background). Confirm the crop (Addr / 8000h through FFFFh plus caption).
2. “Start of Entry” is a label + brace on the right of each byte-map. Written as a line above each table; the brace is not drawn.
3. `dump_table_grid.py` merged some heading numbers into one cell (they are one PDF text run). Row/column counts come from the SVG rules: 2.13 is 15+8, 2.14 is 14+10, 2.15 and 2.16 are 9+9.
4. Program / Lists / Real headings are the large blue style. Used `###` so they stay under Symbol Table Structure.
5. Preview: `content/temp/index.md` includes this file. Fig. 2.6 is copied to `content/temp/images/` for `/temp` only — not into published `content/images/`.
