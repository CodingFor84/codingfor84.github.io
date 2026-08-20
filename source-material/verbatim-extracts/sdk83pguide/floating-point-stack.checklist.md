# Checklist — floating-point-stack.md (PDF 66–68)

PDF pages 66–68 (printed 56–58). Section: **Floating Point Stack (FPS)** including **Naming Convention**. Stops at **FPS System Routines**.

- [x] Headings match the PDF (wording and level) — `#` olive H3 Floating Point Stack (FPS) as live H1; `##` blue H4 Naming Convention as live H2; `###` green italic General Use Rules
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — six top-level bullets under General Use Rules; list does not cross a page
- [x] List children (prose, nested lists, tables, notes, fences, figures) start at that item’s text column — wrapped bullet continuations at column 2; closing Error Handlers paragraph is body, not under the last bullet
- [x] Tables joined across pages; right table style chosen — one headerless `|-|-|` for FPS / FPST / FPS1; no HTML table
- [x] Consecutive Markdown tables have two blank lines — only one table
- [x] Boxed tables: ran `dump_table_grid.py` on 66–68; no boxed table (page 67 third horizontal rule is the Address underline)
- [x] Code fences have language `asm`. Top-level fence; opcodes at 4 spaces; `;` row at column 1 of the code. RAM dump is a `text` fence
- [x] Bold / italic / monospace match the page — abbreviation names bold+backticks; first letters of expansions bold; `FPS` / `OP1` / `fpBase` / `ERR:DOMAIN` backticked in prose; ONLY left as in the PDF (not bold)
- [x] Paragraph breaks match — four body paragraphs on 66; example paragraph then listing then RAM dump on 67
- [x] Boxes are boxes, not plain “Note:” lines — none on this slice
- [x] Figures cropped and linked; no full-page dumps — Fig. 2.7 is the original 570×413 `pdfimages` bitmap (not recropped). Caption is page text, restated as `**Fig. 2.7: …**`. Copied to live `images/`
- [x] Multi-column reading order is left then right, or flagged — single column body
- [x] In-text page references left as-is and flagged — Error Handlers later in Chapter 2
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written for anything unsure
- [x] Frontmatter YAML is valid (quote a whole value, or quote none of it)
- [x] Possible typos listed in frontmatter (`possibleTypos`), wording left as in the PDF
- [x] Page coverage has a row for every page this file touches — **not written to `settings.md`** (this slice was told not to edit it). File frontmatter records: 66 from Floating Point Stack (FPS); 67 full; 68 until FPS System Routines
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. Split PDF **68**: stopped at blue H4 **FPS System Routines**. That heading and the rest of 68 are not in this file (`fps-system-routines.md`).
2. PDF **66** has no Symbol Table leftover — the FPS heading is the first body text.
3. `settings.md` progress / page-coverage were **not** updated (explicit instruction).
4. `content/.vitepress/config.ts` was **not** updated (explicit instruction). The live page has no sidebar row yet.
5. Fig. 2.7 was already a tight bitmap; SHA256 matches `pdfimages` on PDF 66. Not recropped.
6. Address underline shipped inside the `text` fence as the word `Address` (no `<u>`).
