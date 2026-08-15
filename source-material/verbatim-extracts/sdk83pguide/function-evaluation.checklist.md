# Checklist — function-evaluation.md

PDF pages 118–119 (printed 108–109). Section: **Function Evaluation**. Next heading **Temporary Variables** is on PDF 120.

- [x] Headings match the PDF (wording and level) — `## Function Evaluation`, `### Parse Routine`
- [x] Headers and footers are gone
- [x] Lists still nested — Inputs/Outputs list on 118; example + code on 119 stay under Parse Routine
- [x] List children start at the item’s text column — nested result types at column 4
- [x] Tables — `ParseInp` is a hanging name|meaning headerless table (em dash in the PDF)
- [x] Consecutive Markdown tables — n/a
- [x] Boxed tables: ran `dump_table_grid.py` on 118–119; none (Table 2.24 is on 120)
- [x] Code fences — `asm`, 4-space opcodes; labels `ErrorHan:`, `storit:`, `y1Name:` in column 1
- [x] Bold / italic / monospace — **`Ans`**, **`ParseInp`**, equates in backticks
- [x] Paragraph breaks match
- [x] Boxes — none
- [x] Figures — none
- [x] Multi-column reading order — single column body
- [x] In-text page references left as-is and flagged
- [x] No TOC, no back-of-book index
- [x] No empty-outline headings
- [x] Flags written
- [x] Frontmatter YAML is valid
- [x] Possible typos listed
- [x] Repo extra rules and this PDF’s `settings.md` were followed

## Flags for review

1. “two floating-points numbers” kept.
2. “Error Handling section” (not “Error Handlers”) kept.
3. Blank line after `ErrorHan:` matches the PDF gap before `CleanAll`.
4. Preview: `content/temp/index.md` includes this file. No images.
