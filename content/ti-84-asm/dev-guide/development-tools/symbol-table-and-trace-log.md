---
title: Symbol Table
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "161-163"
printedPages: "150-152"
section: Symbol Table
pageCoverage: "161 from heading Symbol Table; 162 full; 163 until heading IO Buffer Window"
flags:
  - "PDF 161 leftover above Symbol Table is the Calculator Simulator note (Note: Shift key mapping is not supported.). It belongs to memory-map-and-calculator.md and is not in this file."
  - "PDF 163 leftover from heading IO Buffer Window through OP Table Window is not in this file. Body heading is IO Buffer Window (TOC says IO Log Window); this file stops at the body heading and does not rename it."
  - "Two teal size-27 heads: live H1 is Symbol Table; Trace Log Window is H2."
  - "dump_table_grid found no boxed tables on 161-163 (header/footer rules only). Trace Options field list on 162 is hanging name|meaning, rebuilt from the page picture + XML as one headerless Markdown table (not glued layout lines). End is its own row (XML top 611, left 335 under Address Range Start)."
  - "pdfimages: five indexed bitmaps. This file owns p161 Symbol Table (526x308 trim to 496x308), p162 Trace Log (526x296 trim to 509x296), p162 Trace Options (526x286 trim to 276x231). p163 IO Buffer (526x337) and OP Table (786x142) sit under later headings and are not copied here."
  - "Canvases were 526 px wide (not 528). --trim flushed the white field; chrome is flush."
  - "No Fig. N captions; short alts only."
  - "XML double spaces after some periods collapsed to one (pdftotext has one space). Distiller extra space after TI-83 Plus in the footer was stripped with the footer."
  - "[Save As..] keeps two dots and square brackets as in the PDF body (screenshot button is Save As…). Not kbd (not the keycap font); plain like other debugger dialog buttons (Yes, Remove)."
  - "0x00 and PC shipped in backticks."
  - "Trace Log body is indented in XML (left 162 vs heading 108). Shipped as a normal paragraph, not a list or code block."
  - "check_extract on 161-163 will be low because of the Calculator note leftover on 161 and IO Buffer / OP Table leftover on 163."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "Save As.."
  - "The page of Flash or RAM that should be traced"
  - "If tracing is enabled, the value of the PC is between the Start and End address and the current page equals the Page specified, the current instruction is added"
  - "developer definable"
---

# Symbol Table

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ symbol and execution inspection, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

Displays information about all variables in the symbol table. The symbol table window shows the variable type, version, data area start address, page the variable is located on (`0x00` if the variable resides in RAM), and the name of the variable. Double-clicking on an entry will bring you to that entry’s data storage area.

![Symbol Table window](images/p161-symbol-table.png)

## Trace Log Window

Displays the output of a trace — the execution of instructions within a developer definable address space.

![Trace Log dialog](images/p162-trace-log.png)

The Trace Options dialog box is used to define this address space as indicated earlier:

|-|-|
| Enable Tracing | If checked, tracing is enabled. |
| Page | The page of Flash or RAM that should be traced |
| Address Range Start | The start of the address space to trace. |
| End | The end of the address space to trace. |

![Trace Options dialog](images/p162-trace-options.png)

Here is how it works:

If tracing is enabled, the value of the `PC` is between the Start and End address and the current page equals the Page specified, the current instruction is added to the trace log buffer.

The developer can view the contents of the trace buffer by bringing up the Trace Log dialog box. The trace log buffer is a circular buffer and can hold up to 4K of instructions. From the Trace Log dialog box, the developer can save [Save As..] the contents of the trace buffer. Using the [Clear] button, the buffer is cleared.
