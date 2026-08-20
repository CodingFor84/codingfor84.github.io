# Checklist — deleting-variables.md

PDF pages 50–52 (printed 40–42). Section: Deleting Variables. Redo from the heading on PDF 50.

- [x] Headings match the PDF (wording and level) — PDF H4 blue **Deleting Variables** → live H1
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — six bullets on PDF 50; last bullet continues through Common inputs, the first Note, the DelVar table, and the OP1–OP6 Note on PDF 51
- [x] List children (prose, nested lists, tables, notes, fences, figures) start at that item’s text column — continuations, hanging tables, and notes at column 2; `For example` / fence at body left (list ends)
- [x] Tables joined across pages; right table style chosen or asked — headerless `|-|-|` for Common inputs and for DelVar / DelVarArc / DelVarNoArc (no invented headers)
- [x] Consecutive Markdown tables have two blank lines between them — a Note sits between the two tables, so they are not consecutive
- [x] Boxed tables: ran `dump_table_grid.py` on 50–52; no boxed table found (drawn rules are Note boxes)
- [x] Code fences have a language. Fence is top-level (`asm`); labels column 1; opcodes at 4 spaces; `B_CALL` not on the backtick column
- [x] Bold / italic / monospace match the page — **immediately**, **`Create0Equ`**, **`DelVar`** / **`DelVarArc`** / **`DelVarNoArc`**, **`FindSym`**, **`OP1`** / **`OP6`**; registers and names in backticks
- [x] Paragraph breaks match, or are flagged — two paragraphs under bullets 3, 4, and 5; `return CA = 0` / `CA = 1` kept as two lines
- [x] Boxes are boxes, not plain “Note:” lines — both notes are `::: info Note:` (confirmed on `p-051.png`)
- [x] Figures cropped and linked; no full-page dumps — none (`pdfimages -list` empty)
- [x] Multi-column reading order is left then right, or flagged — single column body
- [x] In-text page references left as-is and flagged — Create0Equ routine (not a printed page number)
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written for anything unsure
- [x] Frontmatter YAML is valid (quote a whole value, or quote none of it)
- [x] Possible typos listed in frontmatter (`possibleTypos`), wording left as in the PDF
- [x] Page coverage has a row for every page this file touches — **not written to `settings.md`** (explicit instruction). File frontmatter records: 50 from Deleting Variables; 51 full; 52 until Archiving and Unarchiving
- [x] Repo extra rules and this PDF’s `settings.md` were followed, if they exist

## Flags for review

1. Split PDF **50**: Recalling Variables (Example: Recall `C`) is omitted.
2. Split PDF **52**: stopped at blue H4 **Archiving and Unarchiving** (already accepted).
3. `settings.md` progress / page-coverage were **not** updated (explicit instruction).
4. Not marked accepted.
