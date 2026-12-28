# Convert TI-83 Plus character-font appendices from sdk83pguide

Type: task
Status: open
Blocked by: 23

## Question

`sdk83pguide.pdf` ends with two font-map appendices:

- Appendix A — TI-83 Plus “Large” Character Fonts (PDF **173–179**, printed 157–162)
- Appendix B — TI-83 Plus “Small” Character Fonts (PDF **180–187**, printed 163–170)

The 2026-08-20 full conversion of this **official source** covers Chapters 1–4 and the glossary only. These appendices were skipped on purpose.

Should they be published later as verbatim pages under `content/ti-84-asm/dev-guide/`, and if so how (HTML tables vs cropped glyph images vs both)?

## Notes

- Out of scope for the current conversion run.
- The PDF pages are glyph grids (code, symbolic name, bitmap). A later pass should look at whether `pdftotext` is enough or whether each cell needs a crop.
- TOC printed pages (156 / 163) do not match the body. Use the PDF page numbers above.
- Publish path is waiting-room-then-move ([23](./23-verbatim-extract-publish-path.md)).
