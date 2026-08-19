# Checklist — temporary-variables.md

PDF pages 120–122 (printed 110–112). Section: **Temporary Variables**. Continues after the proving slice (**What should applications do?** on PDF 123).

- [x] Headings match the PDF (wording and level) — `## Temporary Variables`; `### Using Temporary Variables`; `### Managing Temporary Variables`; `### Deleting Temps and Setting (pTempCnt)`
- [x] Headers and footers are gone
- [x] Lists still nested — five deletion methods; FixTempCnt follow-on paragraphs at that item’s text column
- [x] List children start at the item’s text column
- [x] Tables — Table 2.24 is HTML (9 columns). `dump_table_grid.py` on 120; stacked `ListObj`/`01h` and `$`/`24h` use `<br>`
- [x] Consecutive Markdown tables — n/a
- [x] Boxed tables: ran the dump on 120–122
- [x] Code fences — `asm`, 4-space opcodes; `MarkTemp:` in column 1
- [x] Bold / italic / monospace — **`CleanAll`**, **`EnoughMem`**, **`FixTempCnt`**, **`Ans`**
- [x] Paragraph breaks match
- [x] Boxes — none
- [x] Figures cropped and linked — Fig. 2.15 drawn (no `pdfimages` hit); cropped SVG from PDF 121. Callout text and caption are in the figure; no markdown restatement
- [x] Multi-column reading order — single column body (figure has side callouts, kept in the image)
- [x] In-text page references left as-is and flagged
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. Section continues on PDF 123 (**What should applications do?**), outside this proving-slice file.
2. Fig. 2.15 crop — cropped SVG (`crop_figure.py`, white background). Confirm Addr/8000h through FFFFh, both callouts, and caption.
3. Type list (`ListObj` … `EquObj`) is one line, not a drawn table.
4. Preview: `content/temp/index.md` includes this file. Fig. 2.15 is in `content/temp/images/` only.
