# Checklist — manipulation-routines.md

PDF pages 57–58 (printed 47–48). Split: starts at **Manipulation Routines** on 57 (after the archive AppVar listing); stops before **Resizing AppVar, Program, and Equation Variables** on 59.

- [x] Headings match the PDF (wording and level) — `## Manipulation Routines` (blue heading), `### List Element Routines` and `### Matrix Element Routines` (green italic in the PDF; colour/italic dropped as style)
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — no bullets on these pages
- [x] List children (prose, nested lists, tables, notes, fences) start at that item’s text column — no list children
- [x] Tables joined across pages; right table style chosen or asked — `AdrLEle` starts on 57 and the rest of the list table is on 58; one headerless `-|-` table. Matrix routines are a second headerless table. Hanging name|meaning, same as DelVar / Related Routines
- [x] Consecutive Markdown tables have two blank lines between them — the two tables are not consecutive (heading and prose sit between them)
- [x] Boxed tables: ran `dump_table_grid.py` on 57–58; no boxed table (0 interior rules). Tab-aligned name|meaning only
- [x] Code fences have a language — no code on these pages
- [x] Bold / italic / monospace match the page — routine names bold+backticks; `OP1` / `OP2` in backticks
- [x] Paragraph breaks match, or are flagged — each intro is one paragraph (PDF wraps are not breaks)
- [x] Boxes are boxes, not plain “Note:” lines — no notes on these pages
- [x] Figures cropped and linked; no full-page dumps — none (`pdfimages -list` empty)
- [x] Multi-column reading order is left then right, or flagged — single column body
- [x] In-text page references left as-is and flagged — “See the System Routine Documentation for details.” (twice)
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written for anything unsure
- [x] Frontmatter YAML is valid
- [x] Possible typos — none spotted; wording left as in the PDF
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. Heading **Manipulation Routines** is at the bottom of PDF 57 (printed 47), not on 58. The book TOC printed page 49 is **Resizing**, not this section.
2. `dump_table_grid.py` found no boxed grid. Routine lists are hanging name|meaning → headerless `-|-`.
3. `AdrLEle` / `AdrMEle` descriptions wrap in the PDF (`Returns the RAM` / `address of…`). Soft wrap → one cell, space-joined. Same for `IncLstSize`.
4. The check script on `pdfPages: "57-58"` will also count the long archive listing that belongs to the previous file. That is a split-page artefact, not missing text.
