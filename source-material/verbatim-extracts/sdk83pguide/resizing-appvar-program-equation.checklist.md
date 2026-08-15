# Checklist — resizing-appvar-program-equation.md

PDF pages 59–60 (printed 49–50). Section: **Resizing AppVar, Program, and Equation Variables**. Next heading **Symbol Table Structure** is on PDF 61.

- [x] Headings match the PDF (wording and level) — `## Resizing AppVar, Program, and Equation Variables`
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — “Increasing…” on 59 and “Decreasing…” on 60 are one two-item list
- [x] List children start at the item’s text column (2) — tables, example prose, fences, and the “See the System…” lines
- [x] Tables joined across pages; right table style chosen or asked — one headerless `-|-` row per hanging routine (`InsertMem`, `DelMem`)
- [x] Consecutive Markdown tables have two blank lines between them — not consecutive (code and a new list item sit between them)
- [x] Boxed tables: ran `dump_table_grid.py` on 59–60; no boxed table
- [x] Code fences have a language; in a list the fence sits at the item’s text column; opcodes 4 spaces from the fence; labels in column 1 of the code (`Insert_10:`, `Delete_10:`, `AppVarName:`)
- [x] Bold / italic / monospace match the page — routine names bold+backticks; `CA` in backticks in prose
- [x] Paragraph breaks match, or are flagged — each example intro is one paragraph
- [x] Boxes are boxes, not plain “Note:” lines — no notes
- [x] Figures cropped and linked — none (`pdfimages -list` empty)
- [x] Multi-column reading order — single column body
- [x] In-text page references left as-is and flagged — “See the System Routine Documentation…” twice
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed; wording left as in the PDF (`ldHLind`, `0FFh`, “number bytes to insert” in the delete example, no period on “Decreasing the data size”)
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. “Decreasing the data size” has no period in the PDF; “Increasing the data size.” does.
2. `Delete_10` comment still says “number bytes to insert” (PDF wording). Listed under `possibleTypos`.
3. `ldHLind` mixed case kept as in the PDF.
