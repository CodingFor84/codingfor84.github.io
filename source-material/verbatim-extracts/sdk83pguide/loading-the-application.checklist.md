# Checklist — loading-the-application.md

PDF pages 141–142 (printed 129–130). Section: **Loading the Application into the Simulator**. Starts at that heading on 141. Stops before **Debugging the Application** on 143.

- [x] Headings match the PDF (wording and level) — `# Loading the Application into the Simulator` (teal size-27 section head)
- [x] Headers and footers are gone
- [x] Lists still nested — first numbered list on 141; two “Next:” numbered lists on 142, each restarting at 1
- [x] List children start at the item’s text column — wrap of the last “Next:” step 1 joined in that item; screenshots under steps 4 and 6 start at column 3
- [x] Tables — none
- [x] Consecutive Markdown tables — n/a
- [x] Boxed tables: ran `dump_table_grid.py` on 141–142; none (header/footer rules only)
- [x] Code fences — none
- [x] Bold / italic / monospace — **Hello**, Arial bold **2** as a key, path in backticks
- [x] Paragraph breaks match — “Next:” is prose; sentence wrap on “the screen.” joined
- [x] Boxes — none
- [x] Figures cropped and linked — two `pdfimages` bitmaps; 528×531 Word canvas trimmed flush to 244×531; no Fig. N captions invented; short alts
- [x] Multi-column reading order — single column body
- [x] In-text page references — none
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed (`Application three will be titled Hello`; screenshot shows Hello as item 2)
- [x] Repo extra rules and this PDF’s `settings.md` were followed — keys are `<kbd>APPS</kbd>` / `<kbd>CLEAR</kbd>` / `<kbd>2</kbd>`
- [x] Page coverage spans this file owns: 141 from **Loading the Application into the Simulator**; 142 full. 143 is **Debugging the Application** (other file)

## Flags for review

1. Redo from scratch: old proving slice was PDF 142 only. Heading, steps 1–4, and the first screenshot are on 141.
2. Stopped at **Debugging the Application** (PDF 143). That file is accepted and was not edited.
3. Calculator keys from the keycap font are `<kbd>CLEAR</kbd>` and `<kbd>APPS</kbd>`; Arial bold **2** is `<kbd>2</kbd>`.
4. `settings.md` and `content/.vitepress/config.ts` were not updated (explicit instruction). Status should stay `written` until the parent sets it.
