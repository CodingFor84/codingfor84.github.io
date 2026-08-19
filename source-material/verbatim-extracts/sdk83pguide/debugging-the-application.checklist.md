# Checklist — debugging-the-application.md

PDF pages 143–146 (printed 131–134). Section: **Debugging the Application**. Stops at **Signing the Application** on 146.

- [x] Headings match the PDF (wording and level) — `## Debugging the Application`
- [x] Headers and footers are gone
- [x] Lists still nested — numbered lists restart at each “Next:” / “Now:” / “Finally:” block, as in the PDF
- [x] List children start at the item’s text column — wrapped step lines stay in the same item; screenshots under a top-level `1. ` step start at column 3
- [x] Tables — none
- [x] Consecutive Markdown tables — n/a
- [x] Boxed tables: ran `dump_table_grid.py` on 143–146; none
- [x] Code fences — none
- [x] Bold / italic / monospace — **`StartApp`**, addresses in backticks
- [x] Paragraph breaks match
- [x] Boxes are boxes — `::: info Note:`
- [x] Figures cropped and linked — four embedded bitmaps from `pdfimages`; 528-wide Word canvas trimmed flush on the Memory Map and Edit Breakpoints shots; p144/p145 were already tight
- [x] Multi-column reading order — single column body
- [x] In-text page references — none in this cut
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed (`x4080`, `C:\Mydemo` vs `C:\mydemo`)
- [x] Repo extra rules and this PDF’s `settings.md` were followed — keys are `<kbd>APPS</kbd>` / `<kbd>2</kbd>`

## Flags for review

1. Stopped at **Signing the Application** (PDF 146). That heading and **Downloading the Application** are outside this file.
2. Two images on PDF 143: named memory-map (trimmed flush 339×247) then edit-breakpoints (trimmed flush 327×301) from `pdfimages` order. Confirm they match the windows on the page.
3. Preview: `content/temp/index.md` includes this file. Screenshots are in `content/temp/images/` only.
