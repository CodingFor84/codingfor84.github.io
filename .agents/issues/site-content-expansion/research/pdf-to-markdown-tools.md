# PDF-to-Markdown tool facts

Notes for [Write the PDF-to-Markdown skill and prove it](../../dev-guide/issues/22-write-pdf-to-md-skill-and-prove-slice.md). Tool facts only. No pages were converted.

Checked 2026-08-16 against poppler 26.04.0 on this machine, `sdk83pguide.pdf`, the old conversion instructions, and the two existing PDF skills.

---

## What this PDF is

`source-material/others/sdk83pguide.pdf` is **not tagged**. `pdfinfo` prints `Tagged: no`. There is no structure tree to walk (`pdfinfo -struct` is empty). It was distilled from Word in 1999 (Acrobat Distiller 3.02, PDF 1.3). Copy is allowed even though the file is encrypted.

So the ticket-01 rule “if tagged, use that structure” does not apply here. The working path is layout text + style XML + a page picture. That is not a fork. It is the untagged branch the skill already has to describe.

| Fact | Value | Source |
| --- | --- | --- |
| Pages | 188 | `pdfinfo` |
| Tagged | no | `pdfinfo` |
| Page size | 446 × 579 pts | `pdfinfo` |
| Named destinations | none | `pdfinfo -dests` |
| URLs in objects | none | `pdfinfo -url` |

---

## Page numbers

**PDF page number** is the reader number (`pdftotext -f N`). **PDF printed page number** is the number in the header.

On this book they are not the same:

- PDF 1–2 are cover and legal. They have no printed body number.
- PDF 3–10 are the table of contents. Printed numbers are roman (`i` … `xix`).
- From Chapter 1 (PDF 11 = printed 1) through the end of Chapter 2, printed *N* is almost always PDF *N* + 10. Spot-checked on PDF 11, 12, 13, 50, 51, 66, 67, 77, 102, 112, 114, 122, 125, 130.
- Chapter 3 reprints **120** (PDF 132 header is printed 120). After that the offset is +12 (PDF 142 = printed 130, PDF 146 = printed 134).

Always confirm a page by extracting it. Do not trust TOC printed numbers alone. The old instructions already saw this: math “TOC 102” is body around PDF 112.

Header/footer noise on body pages:

- Top: chapter title + printed page number (side flips each page).
- Bottom: `TI-83 Plus Developer Guide` and `Third Release May 28, 2002`.

---

## Poppler modes (what each one is good for)

All of these are in poppler 26.04. Run `--help` for flags. The skill names these tools. It does not require this repo’s `scripts/pdf-*.sh`.

| Tool | Use |
| --- | --- |
| `pdfinfo` | Page count, **Tagged: yes/no**, encryption, `-struct` / `-struct-text` when tagged |
| `pdftotext -layout` | Words plus indent, columns, and code alignment. Best untagged text draft |
| `pdftotext -raw` | Content-stream order. Drops indent. Mixes header/footer into the first lines |
| `pdftotext -bbox-layout` | Word boxes as HTML. Useful when you need positions. Verbose |
| `pdftohtml -xml -i` | Font family, size, colour, bold tags, x/y. Use this to see headings, code (Courier), and emphasis |
| `pdftoppm` | Raster of the whole page. Visual check, and a fallback picture of a vector diagram |
| `pdftocairo -svg` | Vector page. Diagrams that are not embedded bitmaps |
| `pdfimages -list` / `pdfimages -all` | Embedded bitmaps only. Does not see drawn figures |

On PDF 52 (a code page) of this book:

- **`-layout`** keeps the assembly columns and the `;` comments.
- **`-raw`** flattens the same code to one column and sticks the footer on line 2.
- **`-xml`** marks code as `family="Courier"`. Headers are blue Arial (`#000080` / `#0000ff`). Footer is small ArialMT.

So for an untagged docs PDF: write from `-layout`, check style in `-xml`, look at a `pdftoppm` render. Do not use `-raw` as the draft.

If a later PDF is tagged, start with `pdfinfo -struct` / `pdfinfo -struct-text` and keep `-layout` as a check, not the other way around.

### Images on the proving slice

`pdfimages -list`:

- PDF 51–65: no embedded images.
- PDF 66: one indexed bitmap (570×413). That is Fig. 2.7 (Floating Point Stack).
- PDF 114–122: none. Fig. 2.15 on PDF 121 is drawn, not embedded — render or SVG, then crop.
- PDF 142–145: screenshot bitmaps (debugger UI). Use `pdfimages`, not a full-page render.

That matches the old lesson: early figures are often vectors; later ones are real pictures. Never keep the full page (header, footer, and the same text twice).

---

## Hiccups from the old sdk83pguide instructions

Folded from [`.agents/instructions/pdf-sdk83pguide-conversion.instructions.md`](../../../instructions/pdf-sdk83pguide-conversion.instructions.md). These are the failures that already happened in this repo.

1. **TOC printed page ≠ body PDF page.** Find the heading with a search, then extract that PDF page.
2. **Tables that continue** repeat the header and say “(continued)”. Join them into one table.
3. **Code** grows extra blank lines, stray `.` rows (those are ellipses), and comments that bleed into the next column.
4. **Nested lists** flatten. Sub-sentences under a bullet become top-level lines.
5. **Boxed notes** become a bold `Note:` paragraph. They are boxes on the page.
6. **Headerless tables** (name in one column, meaning in the other) get a fake header or get turned into prose.
7. **“See the source PDF”** stand-ins for long tables or diagrams. The whole point of a verbatim extract is that the reader does not need the PDF for that section.
8. **Skeleton files** from a headings-only pass. Empty `###` plus a one-line summary. Ticket 01 forbids this.
9. **Full-page figure embeds** that still show the header and the caption text.
10. **Column bleed** in `-layout` on dense tables (the TOC table list already shows `Tab le 2.18` and split words).

---

## What the existing PDF skills do not cover

Two skills already talk about PDFs:

- Shared [`pdf-processing`](../../../../../.agents/skills/pdf-processing/SKILL.md) — merge, split, extract text/tables, forms, OCR.
- Grok bundled `pdf` — the same job, plus poppler/qpdf recipes.

They pull text out. They do not rebuild a documentation PDF as a word-for-word Markdown extract with headings, nested lists, joined tables, cropped figures, and a human check. Automated dumps in `source-material/others/` (CloudConvert, Mistral, ghostscript, default `pdftotext`) show the same gap: words arrive, structure does not.

The new skill is that missing process. It can name poppler the same way. It should not become a second general-PDF toolkit.

---

## Proving slice, as real sections

PDF page numbers. Printed number in parentheses. Split on the PDF’s own headings, not on a 5-page grid.

**51–66**

| Section | PDF pages | Notes |
| --- | --- | --- |
| Deleting Variables (tail) | 51–52 | Section starts on PDF 50, outside the slice |
| Archiving and Unarchiving | 52–57 | Heading at the bottom of 52. Tables 2.11–2.12, nested lists, code |
| Manipulation Routines | 58 | Short |
| Resizing AppVar, Program, and Equation Variables | 59–60 | |
| Symbol Table Structure | 61–65 | Fig. 2.6 (drawn), Tables 2.13–2.16, code |
| Floating Point Stack (open) | 66 | Fig. 2.7 bitmap. Section continues after the slice |

**114–122**

| Section | PDF pages | Notes |
| --- | --- | --- |
| Math tables tail (2.20–2.22) | 114–116 | |
| Other Math Functions | 117 | |
| Function Evaluation | 118–119 | Code |
| Temporary Variables | 120–122 | Fig. 2.15 is drawn, not a bitmap |

**142–146**

| Section | PDF pages | Notes |
| --- | --- | --- |
| Loading the application (tail) | 142 | Screenshot |
| Debugging the Application | 143–146 | Several screenshot bitmaps |

First write in ticket 22 should be one of these sections, about 3–5 PDF pages, units kept whole.
