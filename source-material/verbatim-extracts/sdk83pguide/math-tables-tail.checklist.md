# Checklist — math-tables-tail.md

PDF pages 114–116 (printed 104–106). Table 2.20 (tail of Floating-Point Math) + **Miscellaneous Math Functions** + **Complex Math**. Stops before **Other Math Functions** on 117.

- [x] Headings match the PDF (wording and level) — `## Miscellaneous Math Functions`, `### Floating-Point Math Functions that Output Complex Results`, `## Complex Math`
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — the complex-mode list starts on 114 and the third bullet is on 115
- [x] List children start at the item’s text column — hanging mode flags are headerless tables at the nested item’s column
- [x] Tables joined across pages; right table style chosen — 2.20–2.23 are two-column Markdown with headers. `dump_table_grid.py` merged short names into the Function cell; columns rebuilt from XML `left` + layout
- [x] Consecutive Markdown tables have two blank lines — captions sit between 2.21 / 2.22 / 2.23
- [x] Boxed tables: ran `dump_table_grid.py` on 114–116; 2-column grids; soft wraps space-joined
- [x] Code fences — none
- [x] Bold / italic / monospace — `LnX` etc. bold+backticks; `UnOPExec` / `BinOPExec` bold+backticks
- [x] Paragraph breaks match
- [x] Boxes are boxes — `::: info Note:`
- [x] Figures — none (`pdfimages` empty)
- [x] Multi-column reading order — single column body
- [x] In-text page references left as-is and flagged
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed (`RnFx`)
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. Table 2.20 is the last Floating-Point Math table. That heading lives on PDF 112, outside this slice.
2. Polar mode is written `re^θI` (theta from Symbol font).
3. `dump_table_grid.py` often left the Routine cell empty when the name is short. Tables were rebuilt from XML + layout, not from those empty cells.
4. Preview: `content/temp/index.md` includes this file. No new images.
