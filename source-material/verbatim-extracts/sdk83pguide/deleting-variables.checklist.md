# Checklist — deleting-variables.md

PDF pages 51–52 (printed 41–42). Section: Deleting Variables.

- [x] Headings match the PDF (wording and level) — **flag:** heading text is on PDF 50, not on 51–52. Used `## Deleting Variables`. Opening bullets on PDF 50 are outside the proving slice and were not copied.
- [x] Headers and footers are gone
- [x] Lists still nested; a split list is one list — no list on these two pages (the DelVar block is a two-column name/description table)
- [x] Tables joined across pages; right table style chosen or asked — **ask:** headerless two-column (`-|-`). A header would invent columns the PDF does not have.
- [x] Code fences have a language; indent matches — `z80`. Label / opcode / operand / comment columns kept. **`MatAname`** in the `LD` vs **`MatAName:`** label kept as in the PDF.
- [x] Bold / italic / monospace match the page — routine names, `FindSym`, `OP1`/`OP6` bold+backticks; `b` register not bold in the PDF
- [x] Paragraph breaks match, or are flagged — the `return CA = 0` / `CA = 1` pair kept as two lines
- [x] Boxes are boxes, not plain “Note:” lines — **flag:** this environment could not open the page PNGs. Both `Note:` lines are `:::note` from style (bold “Note:”, inset) plus the old boxed-note lesson. Confirm against the PDF.
- [x] Figures cropped and linked; no full-page dumps — none on these pages (`pdfimages -list` empty)
- [x] Multi-column reading order is left then right, or flagged — single column body
- [x] In-text page references left as-is and flagged — none
- [x] No TOC, no back-of-book index
- [x] No skeleton headings
- [x] Flags written for anything unsure

## Flags for review

1. This file is only the **tail** of Deleting Variables (PDF 51–52). The heading and the opening bullets live on PDF 50, outside the proving slice.
2. Stopped before **Archiving and Unarchiving** (heading at the bottom of PDF 52). That is the next section (~PDF 52–57).
3. Confirm the two notes are really boxes.
4. Confirm headerless table is the right choice for DelVar / DelVarArc / DelVarNoArc.
5. PDF wording kept: “If the contents is non-zero” (`DelVar`) vs “If the content is non-zero” (`DelVarArc`).
