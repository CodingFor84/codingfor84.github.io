# Checklist — archiving-and-unarchiving.md

PDF pages 52–57 (printed 42–47). Split: starts after the code on 52; stops at **Manipulation Routines** on 57.

- [x] Headings match the PDF (wording and level)
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — “What cannot be unarchived?” crosses 52–53 (`GroupObj` / `AppObj`)
- [x] List children start at the parent item’s text column — Direct/Cached prose and tables at 4 spaces
- [x] Tables joined across pages; right table style chosen or asked — hanging name|meaning lists are headerless tables (including shared Inputs and `B`/`DE` register pairs); one table per function; values under one label in one cell with `<br>`; two blank lines between consecutive tables; Tables 2.11 and 2.12 are 3-row HTML byte-maps (heading text space-joined, data, spanning arrow)
- [x] Boxed tables: ran `dump_table_grid.py` on PDF 54 and 56; 3 rows each; heading wraps joined with a space
- [x] Code fences have a language; indent matches — `asm`, 4-space opcodes
- [x] Bold / italic / monospace match the page
- [x] Paragraph breaks match, or are flagged
- [x] Boxes are boxes (`::: info Note:`)
- [x] Figures cropped and linked; no full-page dumps — Tables 2.11/2.12 reconstructed, not full-page PNGs
- [x] Multi-column reading order — single column body
- [x] In-text page/section references left as-is and listed in frontmatter
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Possible typos listed in frontmatter; wording left as in the PDF
