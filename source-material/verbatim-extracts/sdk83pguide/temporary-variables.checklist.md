# Checklist — temporary-variables.md

PDF pages 120–123 (printed 110–113). Section: Temporary Variables. Redo from the heading on PDF 120. PDF 123 is full (no Localization heading).

- [x] Headings match the PDF (wording and level) — olive H4 **Temporary Variables** → `#`; blue **Using / Managing / Deleting Temps** → `##`; **What should applications do?** is black 17-pt bold, shipped as `**…**` not a heading
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — five deletion bullets on PDF 122; FixTempCnt continuations stay under that item; CleanAll is the fifth bullet
- [x] List children start at the item’s text column — FixTempCnt paragraphs at column 2
- [x] Tables — Table 2.24 is a 9-column Markdown grid; type names are a 5-column headerless grid
- [x] Consecutive Markdown tables have two blank lines between them — n/a (not consecutive)
- [x] Boxed tables: ran `dump_table_grid.py` on 120–123; one table on 120 (header cells jammed; rebuilt from the page picture); none on 121–123
- [x] Code fences have a language. Fence is top-level (`asm`); `MarkTemp:` column 1; opcodes at 4 spaces; `B_CALL` not on the backtick column
- [x] Bold / italic / monospace — **`CleanAll`**, **`EnoughMem`**, **`FixTempCnt`**, **`Ans`**, **`StoAns`**; names and hex in backticks
- [x] Paragraph breaks match
- [x] Boxes — none
- [x] Figures cropped and linked — Fig. 2.15 SVG `--bbox 101,98,444,307`; caption in the crop; `pdfimages -list` empty
- [x] Multi-column reading order — single column body; figure callouts stay in the SVG
- [x] In-text page references left as-is and flagged
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed, wording left as in the PDF
- [x] Page coverage has a row for every page this file touches — **not written to `settings.md`** (explicit instruction). File frontmatter records 120–123 full
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. PDF **123** is full Temporary Variables. Next heading **Working with TI Language Localization Applications** is on PDF 124.
2. `settings.md` progress / page-coverage were **not** updated (explicit instruction).
3. Not marked accepted.
4. Table 2.24: `dump_table_grid` dumped the header into one cell; `04h`/`00h` use a leading `<br>` so they stay on the hex row.
5. Live page has no new `config.ts` sidebar row (explicit instruction not to edit `config.ts`).
