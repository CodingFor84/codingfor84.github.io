# PDF-specific settings — sdk83pguide

Document map for `sdk83pguide.pdf`. Written in the map pass. Read this before every section.

## Paths

- **pdf:** `source-material/others/sdk83pguide.pdf`
- **output (waiting room):** `source-material/verbatim-extracts/sdk83pguide/`
- **images (waiting room):** `source-material/verbatim-extracts/sdk83pguide/images/`
- **publish:** `content/ti-84-asm/dev-guide/<chapter>/` — after a section is accepted for the live site, this is the only maintained copy
- **publish images:** `content/ti-84-asm/dev-guide/<chapter>/images/`
- **preview:** live VitePress pages (not `content/temp/`)

Chapter folders:

| PDF part | Folder |
| --- | --- |
| Chapter 1 | `content/ti-84-asm/dev-guide/introduction/` |
| Chapter 2 | `content/ti-84-asm/dev-guide/ti-83-plus-specific-information/` |
| Chapter 3 | `content/ti-84-asm/dev-guide/application-development-process/` |
| Chapter 4 | `content/ti-84-asm/dev-guide/development-tools/` |
| Glossary | `content/ti-84-asm/dev-guide/glossary.md` |

## Document

- **pages:** 188
- **tagged:** no
- **scope:** PDF 11–172 (Chapters 1–4 + glossary). Skip cover/legal (1–2), TOC/figures/tables lists (3–10), character-font appendices (173–187), back addresses (188).
- **default-code-language:** `asm`
- **title:** TI-83 Plus Developer Guide, Third Release (May 28, 2002)

`pdfinfo` (2026-08-20): PDF 1.3, Acrobat Distiller 3.02 from Word, encrypted with copy allowed, page size 446 × 579 pts, untagged, no named destinations, no object URLs.

## Page map

Always extract the PDF page to confirm. Do not trust a TOC printed number alone.

| Region | PDF page numbers | PDF printed page numbers |
| --- | --- | --- |
| Cover / legal | 1–2 | none |
| Table of contents | 3–10 | roman `i`–`vi` (TOC), then `xviii`–`xix` (figures and tables lists) |
| Chapter 1 | 11–12 | 1–2. Printed *N* is PDF *N* − 10 |
| Chapter 2 | 13–130 | 3–120. Printed *N* is PDF *N* − 10 |
| Chapter 3 title | 131 | none on the title page |
| Chapter 3 body | 132–146 | 120–134. Printed *N* is PDF *N* − 12. PDF 132 reprints printed 120 (also the last Ch2 printed number) |
| Chapter 4 title | 147 | none on the title page (TOC printed 136) |
| Chapter 4 body | 148–167 | 137–156. Printed *N* is PDF *N* − 11 |
| Glossary | 168–172 | 151–155. Restarts numbering; printed 151 also appears on Ch4 PDF 162. TOC “Glossary 151” is this restart, not Ch4 |
| Appendix A large fonts | 173–179 | 157–162. **Out of scope** (ticket 24) |
| Appendix B small fonts | 180–187 | 163–170. **Out of scope** (ticket 24) |
| Back addresses | 188 | none |

Always extract the PDF page to confirm. Do not trust a TOC printed number alone. In-text “See page 14…” uses printed numbers. Leave them as-is on the first pass and flag them.

## Headers and footers

Strip these on body pages:

- Top: `Chapter N: …` plus the printed page number (left/right flips each page)
- Bottom: `TI-83 Plus Developer Guide` and `Third Release May 28, 2002`

## Known oddities

- Untagged. Use `pdftotext -layout` + `pdftohtml -xml -i` + a `pdftoppm` render. See the research note.
- TOC printed page can sit several pages away from the body heading. Search, then extract.
- Early figures (2.1–2.6, 2.15) are often drawn, not embedded. `pdfimages -list` will be empty. Crop with `crop_figure.py` to SVG (white background). `--suggest` then check the box. Fig. 2.1 used `--bbox 100,236,320,255` (`--suggest` was too narrow for the drawn triangle). Fig. 2.2 used `--bbox 125,128,205,72`. Fig. 2.3 used `--bbox 125,408,270,122`. Fig. 2.4 used `--bbox 100,318,380,385` (legend included). Fig. 2.5 used `--bbox 50,145,380,580` (legend under caption; height 595 included the footer rule). Fig. 2.5b used `--bbox 70,175,520,530` (`--suggest` missed the wrapped two-line caption). Fig. 2.6 used `--bbox 101,165,440,348`. Fig. 2.15 used `--bbox 101,98,444,307`. The SVG crop includes the `Fig. N:` caption — do not restate it as a markdown line. Keep a useful `alt`.
- Flash ROM charts on PDF 18–19 (Fig. 2.5 / 2.5b) look like tables to `dump_table_grid.py` (36/37-row, 1-column). They are colored bar diagrams. Ship cropped SVG, not HTML tables.
- **VitePress tables:** do not put Markdown (`**`, backticks, lists, fences) inside an HTML `<table>`. Prefer a Markdown table when the grid is simple. `<br>`, `<kbd>`, `<code>`, and `<pre>` are fine in Markdown cells. HTML `<table>` is only for true colspan/rowspan byte-maps; then HTML tags only (`<strong>`, `<code>`, `<br>`).
- Table 2.1 (PDF 23–26) is 4 columns (Flag Name, IY Offset, Equate Description, Comments). `dump_table_grid` only reports IY Offset + Equate Description. Rebuild from the page picture + XML. Table 2.8 (PDF 31) often dumps all three cells into the middle column; θ rows put the name in column 0. Rebuild from the page picture. Ship Tables 2.1–2.8 as **Markdown tables**.
- Table 2.9 (PDF 32) is a 3-row byte-map plus a drawn arrow. Ship cropped SVG (`--bbox 102,462,420,92`); include the caption in the crop and do not restate it.
- **Safe RAM Locations for Application Use** is its own page (`safe-ram-locations.md`), not combined with OP1.
- Extra Distiller spaces after “TI-83 Plus ” in XML are artifacts. Do not keep them in the Markdown. An original extra space after an ellipsis (`18h`… `1Fh` on PDF 19) is kept.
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
  | `É` | U+00C9 | `<kbd>ON</kbd>` (font `JHDAOF+TT10B2o00`, Table 2.1 onInterrupt) |
  | `ƒ` | U+0192 | `<kbd>ALPHA</kbd>` (same keycap font; `ƒƒ` is two ALPHA keys) |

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
- Proving slice (ticket 22): PDF **51–66**, **114–122**, **142–146** — accepted as extracts. Live-site publish is a later move (see **Publish queue**).
- TOC printed page for Glossary (151) and the font appendices (156 / 163) does not match the body. Glossary is PDF **168–172**. Fonts are PDF **173–187** (out of scope).
- Pillow (`PIL`) is needed for `crop_figure.py --trim` on debugger screenshots. Not required to move already-cropped extracts.

## TOC (PDF page numbers)

Faithful titles from TOC pages 3–8. **PDF page (checked)** is where the heading actually opens in the body (page-heads scan 2026-08-20), not TOC printed + a formula. Deeper H4/H5 rows without a check still use TOC printed only.

### Front (out of scope for extracts)

| Title | Level | PDF page |
| --- | --- | --- |
| Table of Contents | 0 | 3 |
| Figures | 0 | 9 |
| Tables | 0 | 10 |

### Chapter 1 — Introduction (PDF 11–12)

| Title | Level | TOC printed | PDF page (checked) |
| --- | --- | --- | --- |
| TI-83 Plus Developer Guide | 1 | 1 | 11 |
| Conventions Used in this Guide | 2 | 1 | 11 |
| Purpose of this Guide | 2 | 2 | 12 |
| Structure of this Guide | 2 | 2 | 12 |

### Chapter 2 — TI-83 Plus Specific Information (PDF 13–130)

| Title | Level | TOC printed | PDF page (checked) |
| --- | --- | --- | --- |
| Architecture | 2 | 3 | 13 |
| Hardware Layer | 2 | 4 | 14 |
| Z80 CPU and Memory | 3 | 4 | 14 |
| Z80 RAM Structure | 3 | 5 | 15 |
| Flash ROM Structure | 3 | 8 | 18 |
| System Development Environment | 3 | 11 | 21 |
| System Routines | 4 | 11 | 21 |
| RST Routines | 4 | 12 | 22 |
| System RAM Areas | 4 | 12 | 22 |
| System Flags | 5 | 12 | 22 |
| OP1 through OP6 RAM Registers | 5 | 17 | 27 |
| Safe RAM Locations for Application Use | 5 | 18 | 28 |
| System Variables Area | 4 | 19 | 29 |
| User RAM | 3 | 22 | 32 |
| Variable Data Structures | 4 | 22 | 32 |
| Variable Naming Conventions | 4 | 26 | 36 |
| Accessing User Variables Stored In RAM — (Unarchived) | 4 | 33 | 43 |
| Creating Variables | 4 | 36 | 46 |
| Storing to Variables | 4 | 39 | 48 |
| Recalling Variables | 4 | 40 | 49 |
| Deleting Variables | 4 | 41 | 50 |
| Archiving and Unarchiving | 4 | 43 | 52 (heading at bottom) / 53 |
| Related Routines | 5 | 44 | 54 |
| Accessing Archived Variables without Unarchiving | 5 | 45 | 54 |
| Manipulation Routines | 4 | 49 | 57 (heading at bottom; TOC printed 49 is Resizing on PDF 59) |
| List Element Routines | 5 | 49 | 57 |
| Matrix Element Routines | 5 | 49 | 58 |
| Resizing AppVar, Program, and Equation Variables | 4 | 50 | 59 |
| Symbol Table Structure | 3 | 52 | 61 |
| Floating Point Stack (FPS) | 3 | 57 | 66 |
| Naming Convention | 4 | 58 | 67 |
| FPS System Routines | 4 | 59 | 68 |
| Drivers Layer | 2 | 64 | 73 |
| Keyboard | 3 | 64 | 73 |
| Display | 3 | 71 | 80 |
| Graphing and Drawing — What’s the difference? | 3 | 84 | 93 |
| Run (Busy) Indicator | 3 | 91 | 101 |
| APD (Automatic Power Down) | 3 | 92 | 102 |
| Link Port | 3 | 93 | 103 |
| Tools and Utilities Layer | 2 | 99 | 109 |
| Error Handlers | 3 | 99 | 109 |
| Nested Error Handlers | 3 | 101 | 111 |
| Utility Routines | 3 | 102 | 112 |
| Floating-Point Math | 4 | 102 | 112 |
| Miscellaneous Math Functions | 4 | 104 | 114 |
| Complex Math | 4 | 105 | 115 |
| Other Math Functions | 4 | 107 | 117 |
| Function Evaluation | 4 | 108 | 118 |
| Temporary Variables | 4 | 110 | 120 |
| Working with TI Language Localization Applications | 3 | 114 | 124 |
| Entering and Exiting an Application Properly | 3 | 115 | 125 |
| Stand-alone | 4 | 115 | 125 |
| Stand-alone with Put Away Notification | 4 | 117 | 127 |
| Put Away Code | 5 | 120 | 130 |

### Chapter 3 — Application Development Process (PDF 131–146)

| Title | Level | TOC printed | PDF page (checked) |
| --- | --- | --- | --- |
| Application Development Process | 1 | 120 | 131 |
| Programming Layer | 2 | 120 | 132 |
| Development System | 2 | 121 | 133 |
| Using the Simulator System — Requirements for Getting Started | 3 | 121 | 133 |
| Creating an Application for Debugging — One-Page and Multi-Page Apps | 3 | 122 | 134 |
| A Brief Overview of Certificates and Application Signing | 3 | 122 | 134 |
| Creating Applications that Fit On One Page | 3 | 122 | 134 |
| The Hello Application | 4 | 123 | 135 |
| Creating a Multiple Page Application | 3 | 125 | 137 |
| Creating a Zilog Developer Studio Project | 2 | 127 | 139 |
| Building the Application | 3 | 128 | 140 |
| Loading the Application into the Simulator | 3 | 129 | 141 |
| Debugging the Application | 3 | 131 | 143 |
| Signing the Application | 3 | 134 | 146 |
| Downloading the Application | 3 | 134 | 146 |

### Chapter 4 — Development Tools (PDF 147–167)

| Title | Level | TOC printed | PDF page (checked) |
| --- | --- | --- | --- |
| Development Tools | 1 | 136 | 147 |
| Development Architecture | 2 | 136 | 147 |
| Installation | 2 | 136 | 148 |
| TI Software Simulator and Debugger | 2 | 136 | 147 |
| Introduction | 3 | 136 | 147 |
| Installation (debugger) | 3 | 137 | 148 |
| Getting Started | 3 | 137 | 149 |
| Breakpoints | 3 | 141 | 152 |
| Address Watch Points | 3 | 141 | 152 |
| Trace Options | 3 | 142 | 153 |
| CPU View Window | 3 | 143 | 154 |
| Disassembly View Window | 3 | 144 | 155 |
| Flash View Window | 3 | 145 | 156 |
| Flash Monitor Window | 3 | 145 | 156 |
| RAM View Window | 3 | 146 | 157 |
| RAM Monitor Window | 3 | 147 | 158 |
| Memory Map Window | 3 | 148 | 159 |
| Calculator Simulator Window | 3 | 148 | 159 |
| Symbol Table | 3 | 150 | 161 |
| Trace Log Window | 3 | 150 | 161 |
| IO Log Window | 3 | 152 | 163 |
| Loading Applications and RAM Files | 3 | 152 | 164 |
| Link Settings | 3 | 154 | 165 |
| Key Press Recording and Playback | 3 | 155 | 166 |
| Save/Display/Compare Calculator Screens | 3 | 156 | 167 |
| Terminating a Session | 3 | 156 | 167 |
| Support in Writing Applications | 3 | 156 | 167 |

### Glossary (PDF 168–172) and fonts (out of scope)

| Title | Level | TOC printed | PDF page (checked) |
| --- | --- | --- | --- |
| Glossary | 1 | 151 | 168 |
| TI83 Plus “Large” Character Fonts | 1 | 156 | 173 (out of scope) |
| TI-83 Plus “Small” Character Fonts | 1 | 163 | 180 (out of scope) |

## Publish queue

Waiting room → live `content/` page. After accept, `content/` is the only maintained copy.

**Move (complete accepted extracts):**

| Waiting-room file | Publish path | Status |
| --- | --- | --- |
| `archiving-and-unarchiving.md` | `content/ti-84-asm/dev-guide/ti-83-plus-specific-information/archiving-and-unarchiving.md` | accepted |
| `manipulation-routines.md` | `…/ti-83-plus-specific-information/manipulation-routines.md` | accepted |
| `resizing-appvar-program-equation.md` | `…/ti-83-plus-specific-information/resizing-appvar-program-equation.md` | accepted |
| `symbol-table-structure.md` | `…/ti-83-plus-specific-information/symbol-table-structure.md` | accepted |
| `other-math-functions.md` | `…/ti-83-plus-specific-information/other-math-functions.md` | accepted |
| `function-evaluation.md` | `…/ti-83-plus-specific-information/function-evaluation.md` | accepted |
| `debugging-the-application.md` | `…/application-development-process/debugging-the-application.md` | accepted |

**Redo from scratch** (truncated proving-slice headings): `deleting-variables.md`, `floating-point-stack.md`, `math-tables-tail.md`, `temporary-variables.md`, `loading-the-application.md`.

After the move queue: convert remaining scope in PDF order from Chapter 1.

## Page coverage

Source of truth for *pages*. A later session reads this before **progress**. An `until` in scope with no `from` is the next work.

**Span:** `full` · `until Heading` · `from Heading`

| PDF page | Span | File | Status |
| --- | --- | --- | --- |
| 11 | full | `introduction.md` | accepted |
| 12 | full | `introduction.md` | accepted |
| 13 | full | `architecture.md` | accepted |
| 14 | full | `hardware-layer.md` | accepted |
| 15 | until Z80 RAM Structure | `hardware-layer.md` | accepted |
| 15 | from Z80 RAM Structure | `z80-ram-structure.md` | accepted |
| 16 | full | `z80-ram-structure.md` | accepted |
| 17 | full | `z80-ram-structure.md` | accepted |
| 18 | full | `flash-rom-structure.md` | accepted |
| 19 | full | `flash-rom-structure.md` | accepted |
| 20 | full | `flash-rom-structure.md` | accepted |
| 21 | until System Development Environment | `flash-rom-structure.md` | accepted |
| 21 | from System Development Environment | `system-development-environment.md` | written |
| 22 | until System RAM Areas | `system-development-environment.md` | written |
| 22 | from System RAM Areas | `system-flags.md` | written |
| 23 | full | `system-flags.md` | written |
| 24 | full | `system-flags.md` | written |
| 25 | full | `system-flags.md` | written |
| 26 | full | `system-flags.md` | written |
| 27 | until OP1 through OP6 RAM Registers | `system-flags.md` | written |
| 27 | from OP1 through OP6 RAM Registers | `op1-through-op6-ram-registers.md` | written |
| 28 | until Safe RAM Locations for Application Use | `op1-through-op6-ram-registers.md` | written |
| 28 | from Safe RAM Locations for Application Use | `safe-ram-locations.md` | written |
| 29 | until System Variables Area | `safe-ram-locations.md` | written |
| 29 | from System Variables Area | `system-variables-area.md` | written |
| 30 | full | `system-variables-area.md` | written |
| 31 | full | `system-variables-area.md` | written |
| 32 | until User RAM | `system-variables-area.md` | written |
| 32 | from User RAM | `user-ram.md` | written |
| 33 | full | `user-ram.md` | written |
| 34 | full | `user-ram.md` | written |
| 35 | full | `user-ram.md` | written |
| 36 | until Variable Naming Conventions | `user-ram.md` | written |
| 36 | from Variable Naming Conventions | `variable-naming-conventions.md` | accepted |
| 37 | full | `variable-naming-conventions.md` | accepted |
| 38 | full | `variable-naming-conventions.md` | accepted |
| 39 | full | `variable-naming-conventions.md` | accepted |
| 40 | full | `variable-naming-conventions.md` | accepted |
| 41 | full | `variable-naming-conventions.md` | accepted |
| 42 | full | `variable-naming-conventions.md` | accepted |
| 43 | until Accessing User Variables Stored In RAM — (Unarchived) | `variable-naming-conventions.md` | accepted |
| 43 | from Accessing User Variables Stored In RAM — (Unarchived) | `accessing-user-variables.md` | written |
| 44 | full | `accessing-user-variables.md` | written |
| 45 | full | `accessing-user-variables.md` | written |
| 46 | until Creating Variables | `accessing-user-variables.md` | written |
| 46 | from Creating Variables | `creating-variables.md` | written |
| 47 | full | `creating-variables.md` | written |
| 48 | until Storing to Variables | `creating-variables.md` | written |
| 48 | from Storing to Variables | `storing-to-variables.md` | written |
| 49 | until Recalling Variables | `storing-to-variables.md` | written |
| 49 | from Recalling Variables | `recalling-variables.md` | written |
| 50 | until Deleting Variables | `recalling-variables.md` | written |
| 50 | from Deleting Variables | `deleting-variables.md` | none |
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
| `introduction.md` | 11–12 | | accepted |
| `architecture.md` | 13 | | accepted |
| `hardware-layer.md` | 14–15 | 15 until **Z80 RAM Structure**. Combined PDF H2 Hardware Layer with H3 Z80 CPU and Memory. | accepted |
| `z80-ram-structure.md` | 15–17 | 15 from **Z80 RAM Structure**. | accepted |
| `flash-rom-structure.md` | 18–21 | 21 until **System Development Environment**. | accepted |
| `system-development-environment.md` | 21–22 | 21 from **System Development Environment**. 22 until **System RAM Areas**. Combined H4 System Routines and RST Routines. | written |
| `system-flags.md` | 22–27 | 22 from **System RAM Areas**. 27 until **OP1 through OP6 RAM Registers**. Includes H4 intro + H5 System Flags + Table 2.1. | written |
| `op1-through-op6-ram-registers.md` | 27–28 | 27 from **OP1 through OP6 RAM Registers**. 28 until **Safe RAM Locations for Application Use**. | written |
| `safe-ram-locations.md` | 28–29 | 28 from **Safe RAM Locations for Application Use**. 29 until **System Variables Area**. | written |
| `system-variables-area.md` | 29–32 | 29 from **System Variables Area**. 32 until **User RAM**. | written |
| `user-ram.md` | 32–36 | 32 from **User RAM**. 36 until **Variable Naming Conventions**. | written |
| `variable-naming-conventions.md` | 36–43 | 36 from **Variable Naming Conventions**. 43 until **Accessing User Variables Stored In RAM — (Unarchived)**. | accepted |
| `accessing-user-variables.md` | 43–46 | 43 from **Accessing User Variables Stored In RAM — (Unarchived)**. 46 until **Creating Variables**. | written |
| `creating-variables.md` | 46–48 | 46 from **Creating Variables**. 48 until **Storing to Variables**. | written |
| `storing-to-variables.md` | 48–49 | 48 from **Storing to Variables**. 49 until **Recalling Variables**. | written |
| `recalling-variables.md` | 49–50 | 49 from **Recalling Variables**. 50 until **Deleting Variables**. | written |
| `deleting-variables.md` | 51–52 | 52 until **Archiving and Unarchiving**. Opening text is on PDF 50. Redo from scratch from PDF 50 (heading opens on 50). Proving-slice file is truncated. | accepted |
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

1. Re-review SDE cluster after table/split tweaks (still not accepted): `system-development-environment.md`, `system-flags.md`, `op1-through-op6-ram-registers.md`, `safe-ram-locations.md`, `system-variables-area.md`.
2. `variable-naming-conventions.md` accepted (PDF 36–43). `user-ram.md` is **written**, not accepted (subagent marked accepted by mistake). Accessing / Creating / Storing / Recalling are written, waiting for review.
3. Next conversion: redo **Deleting Variables** from PDF **50** (heading opens on 50; proving-slice file starts at 51 and is truncated). Stop at **Archiving and Unarchiving** (already accepted). Then redo **Floating Point Stack** from PDF 66 (proving-slice is truncated; Naming Convention 67; FPS System Routines 68 until Drivers Layer 73).
4. Character fonts (PDF 173–187) are ticket 24 — not this run.
