# PDF-specific settings — sdk83pguide

Document map for `sdk83pguide.pdf`. Written in the map pass. Read this before every section.

## Paths

- **pdf:** `source-material/others/sdk83pguide.pdf`
- **output:** `source-material/verbatim-extracts/sdk83pguide/`
- **images:** `source-material/verbatim-extracts/sdk83pguide/images/`

## Document

- **pages:** 188
- **tagged:** no
- **scope:** 51–66, 114–122, 142–146
- **default-code-language:** `asm`
- **title:** TI-83 Plus Developer Guide, Third Release (May 28, 2002)

`pdfinfo` (2026-08-16): PDF 1.3, Acrobat Distiller 3.02 from Word, encrypted with copy allowed, page size 446 × 579 pts, no named destinations, no object URLs.

## Page map

Always extract the PDF page to confirm. Do not trust a TOC printed number alone.

| Region | PDF page numbers | PDF printed page numbers |
| --- | --- | --- |
| Cover / legal | 1–2 | none |
| Table of contents | 3–10 | roman `i`–`xix` (figures and tables lists included) |
| Chapter 1 | 11–12 | 1–2 |
| Chapter 2 | 13–131 | 3–120. Printed *N* is PDF *N* − 10 |
| Chapter 3 start | 132 | reprints printed 120 |
| Chapter 3 body | 132–? | printed = PDF − 12 (PDF 142 = 130, PDF 146 = 134) |
| Chapter 4 / extras | see TOC below | confirm per page |

In-text “See page 14…” uses printed numbers. Leave them as-is on the first pass and flag them.

## Headers and footers

Strip these on body pages:

- Top: `Chapter N: …` plus the printed page number (left/right flips each page)
- Bottom: `TI-83 Plus Developer Guide` and `Third Release May 28, 2002`

## Known oddities

- Untagged. Use `pdftotext -layout` + `pdftohtml -xml -i` + a `pdftoppm` render. See the research note.
- TOC printed page can sit several pages away from the body heading. Search, then extract.
- Early figures (2.1–2.6, 2.15) are often drawn, not embedded. `pdfimages -list` will be empty. Crop with `crop_figure.py` to SVG (white background). `--suggest` then check the box. Fig. 2.6 used `--bbox 101,165,440,348`. Fig. 2.15 used `--bbox 101,98,444,307`. The SVG crop includes the `Fig. N:` caption — do not restate it as a markdown line. Keep a useful `alt`.
- Later figures and debugger screenshots are bitmaps. `pdfimages` on PDF 66, 142–145. Caption is page text, not in the bitmap — keep it as a markdown line (Fig. 2.7). Debugger shots have no figure caption.
- Some debugger shots (PDF 142–143) were pasted onto a 528-pixel-wide white canvas. That padding is in the original embed. Trim flush with the chrome (`crop_figure.py --trim`, no extra pad). p144 and p145 are already tight.
- Dense tables in `-layout` split words (`Tab le 2.18`). Rebuild from the render.
- Byte-map tables (Table 2.11, 2.12, later symbol-table maps) look like extra rows in `pdftotext -layout` because the heading text wraps. Run the skill helper before writing them:

  ```bash
  python3 ../.agents/skills/pdf-to-markdown-high-quality/scripts/dump_table_grid.py \
    source-material/others/sdk83pguide.pdf 54
  ```

  Write one HTML row per `Row N`. Text joined by ` / ` is a soft wrap — one string, space-joined, no `<br>` unless the PDF forces a hard break. Table 2.11 / 2.12 are **3 rows**: heading (4 cells, second cell `colspan="2"` over LSB+MSB), data (5 cells), arrow (1 cell spanning all columns).
- Continued tables repeat the header and say “(continued)”.
- Boxed notes look like bold `Note:` in the text extract. Write them as:

```
::: info Note:
...
:::
```

  VitePress only has `info`, `tip`, `warning`, `danger`, and `details`. Put the style first, then the label from the box.
- Code fences use `asm` (not `z80`).
- Assembly indent is **4 spaces** for opcodes, even when the PDF gutter is wider. Labels stay in column 1. Keep opcode / operand / comment columns lined up. Do this on the first pass.
- Headerless two-column tables (`-|-`) whenever the PDF hangs a short label next to a longer meaning — routine names, `Inputs:` / `Outputs:`, `B` register = …, type lists — even if there are no drawn rules (accepted on Deleting Variables).
- **Hanging name|meaning lists:** do not leave these as loose paragraphs. One table per function when the block is a function plus its Inputs/Outputs. A shared Inputs (or similar) block that applies to more than one function is its own table. Two blank lines between consecutive tables — VitePress joins them if you leave only one. Several values under one label: one cell, `<br>` between items. Stacked result lines in the meaning column: one cell with `<br>` too.
- **Key map.** Font `KBODOO+TT1640o00` is keycaps. Grow this table when a new glyph shows up. Unknown glyph → flag, do not guess.

  | Extracted | Code | Write |
  | --- | --- | --- |
  | `Œ` | U+0152 | `<kbd>APPS</kbd>` |
  | `‘` | U+2018 | `<kbd>CLEAR</kbd>` |

  A real digit used as a key (Arial bold **2**) is also `<kbd>2</kbd>`. That is not this font.
- **List indent** is the skill’s **text column** rule, not a fixed number. Find the column of this item’s first word. Children start there.

  ```
  - **Reading bytes from the archive**     ← text column 2
    There are two methods…                 ← 2 spaces
    - **Direct**                           ← nested item; text column 4
      This method involves…                ← 4 spaces (Direct’s first word)
  ```

  Extra spaces past that column become a code block. “Always 2 spaces” and “always 3 spaces” are wrong. “Nested, so indent more than 4” is also wrong. A figure under a list item uses that same text column.

- **Code fences** use two layers. Backticks sit at the item’s text column (2 under a top-level `- `, 4 under `  - **Direct**`). Inside the fence, labels stay in column 1 of the code and opcodes stay at 4 spaces. `B_CALL` is not on the backticks. A flush-left fence ends the list.
- Proving slice (ticket 22): PDF **51–66**, **114–122**, **142–146**.

## TOC (PDF page numbers)

Faithful titles. PDF page = printed + 10 through Chapter 2, unless noted. Only the proving-slice neighbourhood is fully spot-checked against extracts; the rest is TOC printed + the page map above.

### Front

| Title | Level | PDF page |
| --- | --- | --- |
| Table of Contents | 0 | 3 |
| Figures | 0 | 9 |
| Tables | 0 | 10 |

### Chapter 1 — Introduction (PDF 11)

| Title | Level | PDF page |
| --- | --- | --- |
| TI-83 Plus Developer Guide | 1 | 11 |
| Conventions Used in this Guide | 2 | 11 |
| Purpose of this Guide | 2 | 12 |
| Structure of this Guide | 2 | 12 |

### Chapter 2 — TI-83 Plus Specific Information (PDF 13)

Selected headings used for the proving slice. Printed numbers from the TOC; PDF numbers from the page map and extracts.

| Title | Level | Printed | PDF page (checked) |
| --- | --- | --- | --- |
| Deleting Variables | 4 | 41 | 51 (section starts 50) |
| Archiving and Unarchiving | 4 | 43 | 52 (heading at bottom) / 53 |
| Related Routines | 5 | 44 | 54 |
| Accessing Archived Variables without Unarchiving | 5 | 45 | 54 |
| Manipulation Routines | 4 | 49 | 57 (heading at bottom; TOC printed 49 is Resizing on PDF 59) |
| List Element Routines | 5 | 49 | 57 |
| Matrix Element Routines | 5 | 49 | 58 |
| Resizing AppVar, Program, and Equation Variables | 4 | 50 | 59 |
| Symbol Table Structure | 3 | 52 | 61 |
| Floating Point Stack (FPS) | 3 | 57 | 66 (open; TOC body 57 = PDF 67) |
| Drivers Layer / Keyboard | 2 / 3 | 64 | 74 (not in this proving slice) |
| Floating-Point Math | 4 | 102 | 112 |
| Miscellaneous Math Functions | 4 | 104 | 114 |
| Complex Math | 4 | 105 | 115 |
| Other Math Functions | 4 | 107 | 117 |
| Function Evaluation | 4 | 108 | 118 |
| Temporary Variables | 4 | 110 | 120 |
| Working with TI Language Localization Applications | 3 | 114 | 124 |
| Entering and Exiting an Application Properly | 3 | 115 | 125 |

### Chapter 3 — Application Development Process

| Title | Level | Printed | PDF page (checked) |
| --- | --- | --- | --- |
| Loading the Application into the Simulator | 3 | 129 | 141–142 |
| Debugging the Application | 3 | 131 | 143 |
| Signing the Application | 3 | 134 | 146 (opens; continues after slice) |

### Chapter 4, glossary, fonts

| Title | Printed | PDF page (map) |
| --- | --- | --- |
| Chapter 4: Development Tools | 136 | ~148 |
| Glossary | 151 | ~163 |
| TI83 Plus “Large” Character Fonts | 156 | ~168 |
| TI-83 Plus “Small” Character Fonts | 163 | ~175 |

## Page coverage

Source of truth for *pages*. A later session reads this before **progress**. An `until` in scope with no `from` is the next work.

**Span:** `full` · `until Heading` · `from Heading`

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 51 | full | `deleting-variables.md` | accepted |
| 52 | until Archiving and Unarchiving | `deleting-variables.md` | accepted |
| 52 | from Archiving and Unarchiving | `archiving-and-unarchiving.md` | accepted |
| 53 | full | `archiving-and-unarchiving.md` | accepted |
| 54 | full | `archiving-and-unarchiving.md` | accepted |
| 55 | full | `archiving-and-unarchiving.md` | accepted |
| 56 | full | `archiving-and-unarchiving.md` | accepted |
| 57 | until Manipulation Routines | `archiving-and-unarchiving.md` | accepted |
| 57 | from Manipulation Routines | `manipulation-routines.md` | accepted |
| 58 | full | `manipulation-routines.md` | accepted |
| 59 | full | `resizing-appvar-program-equation.md` | accepted |
| 60 | full | `resizing-appvar-program-equation.md` | accepted |
| 61 | full | `symbol-table-structure.md` | accepted |
| 62 | full | `symbol-table-structure.md` | accepted |
| 63 | full | `symbol-table-structure.md` | accepted |
| 64 | full | `symbol-table-structure.md` | accepted |
| 65 | full | `symbol-table-structure.md` | accepted |
| 66 | full | `floating-point-stack.md` | accepted |
| 114 | full | `math-tables-tail.md` | accepted |
| 115 | full | `math-tables-tail.md` | accepted |
| 116 | full | `math-tables-tail.md` | accepted |
| 117 | full | `other-math-functions.md` | accepted |
| 118 | full | `function-evaluation.md` | accepted |
| 119 | full | `function-evaluation.md` | accepted |
| 120 | full | `temporary-variables.md` | accepted |
| 121 | full | `temporary-variables.md` | accepted |
| 122 | full | `temporary-variables.md` | accepted |
| 142 | full | `loading-the-application.md` | accepted |
| 143 | full | `debugging-the-application.md` | accepted |
| 144 | full | `debugging-the-application.md` | accepted |
| 145 | full | `debugging-the-application.md` | accepted |
| 146 | until Signing the Application | `debugging-the-application.md` | accepted |

Page 146 leftover (**Signing the Application**) is outside scope — no `from` row on purpose.

Pages 50, 67, 123, and 141 have leftover or opening text outside scope. Not listed.

## Progress

One row per heading. After page coverage, start at the first row that is not `accepted`.

**Status:** `none` not started · `written` waiting for review · `accepted` human said yes.

| File | PDF pages | Split-page cut | Status |
| --- | --- | --- | --- |
| `deleting-variables.md` | 51–52 | 52 until **Archiving and Unarchiving**. Opening bullets are on PDF 50 (outside the proving slice). | accepted |
| `archiving-and-unarchiving.md` | 52–57 | 52 from **Archiving and Unarchiving**. 57 until **Manipulation Routines**. | accepted |
| `manipulation-routines.md` | 57–58 | 57 from **Manipulation Routines**. Stops before **Resizing AppVar, Program, and Equation Variables** on 59. | accepted |
| `resizing-appvar-program-equation.md` | 59–60 | | accepted |
| `symbol-table-structure.md` | 61–65 | | accepted |
| `floating-point-stack.md` | 66 | Opens only; continues after the proving slice (Naming Convention on 67). | accepted |
| `math-tables-tail.md` | 114–116 | Stops before **Other Math Functions** on 117. | accepted |
| `other-math-functions.md` | 117 | | accepted |
| `function-evaluation.md` | 118–119 | | accepted |
| `temporary-variables.md` | 120–122 | Continues after the proving slice on 123. | accepted |
| `loading-the-application.md` | 142 | Tail only. Heading and steps 1–4 are on 141 (outside the proving slice). | accepted |
| `debugging-the-application.md` | 143–146 | 146 until **Signing the Application**. | accepted |

## Open next time

None from the proving slice. SVG crop is solved (`crop_figure.py`: `-paperw/-paperh -nocenter`, then a white rect). Screenshot canvas on PDF 142–143 is trimmed.
