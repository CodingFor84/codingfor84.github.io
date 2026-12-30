---
title: IO Buffer Window
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "163"
printedPages: "152"
section: IO Buffer Window
pageCoverage: "163 from heading IO Buffer Window"
flags:
  - "PDF 163 leftover above IO Buffer Window is the Trace Log view/save paragraph. It belongs to symbol-table-and-trace-log.md and is not in this file."
  - "PDF 164 was extracted only to locate the stop heading Loading Applications and RAM Files. That heading, both load paragraphs, and both load dialogs are not in this file. pdfPages does not include 164."
  - "Body heading is IO Buffer Window (TOC says IO Log Window). Shipped the body heading. Not renamed."
  - "Two teal size-27 heads: live H1 is IO Buffer Window; OP Table Window is H2."
  - "OP Table body is flush-left in pdftotext/XML (left 108, same as the heading). Page picture confirms one full-width paragraph, not a second column. IO Buffer body is indented (left 162 vs heading 108). Shipped as a normal paragraph, not a list or code block."
  - "dump_table_grid found no boxed tables on 163-164 (header/footer rules only)."
  - "pdfimages: four indexed bitmaps. This file owns p163 IO Buffer (526x337 trim to 309x337) and p163 OP Table (786x142 trim to 786x134). p164 Load Application (526x286) and Load File (526x286) sit under Loading Applications and RAM Files and are not copied here."
  - "IO Buffer canvas was 526 px wide. --trim flushed the white field; chrome is flush. OP Table had little side padding; --trim dropped 8 px of bottom canvas."
  - "No Fig. N captions; short alts only."
  - "XML double spaces after some periods collapsed to one (pdftotext has one space). Distiller extra space after TI-83 Plus in the footer was stripped with the footer."
  - "[Save As..] keeps two dots and square brackets as in the PDF body (screenshot button is Save As…). Not kbd (not the keycap font); plain like Trace Log."
  - "OP1 – OP6 shipped in backticks (en dash with spaces, as in the PDF)."
  - "check_extract on 163 will be low because of the Trace Log leftover. 164 Loading leftover is out of pdfPages."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "Save As.."
  - "save [Save As..] the contents of the trace buffer"
---

# IO Buffer Window

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ I/O and OP-register inspection, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

Displays all data sent or received through the input/output port.

![IO Buffer window](images/p163-io-buffer.png)

From the IO Buffer dialog box, the developer can save [Save As..] the contents of the trace buffer. Using the [Clear] button, the buffer is cleared.

## OP Table Window

Displays the contents of the `OP1` – `OP6` RAM registers. If a register contains a floating point number or variable name, the data type is shown and the register’s contents are decoded and displayed.

![OP Table window](images/p163-op-table.png)
