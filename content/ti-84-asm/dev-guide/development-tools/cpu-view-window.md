---
title: CPU View Window
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "154-155"
printedPages: "143-144"
section: CPU View Window
pageCoverage: "154 full; 155 until heading Disassembly View Window"
flags:
  - "Assigned cut started at PDF 153 from heading CPU View Window, but that heading is on PDF 154 (printed 143). PDF 153 is Address Watch screenshot leftover, Trace Options, Trace Options screenshot, and the lead-in sentence. None of 153 is in this file."
  - "Lead-in 'Let us now look at the CPU View first, then we will present each of other views with details of each.' sits on PDF 153 under Trace Options, above the CPU View Window heading. Omitted."
  - "PDF 155 leftover from Disassembly View Window (prose + Disassembly screenshot) is not in this file."
  - "dump_table_grid found no boxed tables on 153-155 (header/footer rules only). Register list shipped as one headerless two-column Markdown table across 154-155."
  - "Reset Z80 registers and gate array output ports. is a row in that hanging list (XML left 162, same as IX / Tstate / Stack) and matches the CPU-window button; kept as a table row with an empty meaning cell. Screenshot button text is Reset Z80 registers and gatearray's output ports (not copied into the table)."
  - "pdfimages on 153-155: Address Watch 622x384 and Trace Options 526x286 belong to the previous file; Disassembly 526x307 belongs to the next file. CPU view 622x384 Word canvas trimmed to 526x255 (crop_figure.py --trim). No Fig. N caption; short alt only."
  - "Alternative-register apostrophes are U+2019 (A’F’ B’C’ D’E’ H’L’). Flag meanings use U+2014 em dash (Sign — flags)."
  - "XML glued some same-line cells (IX index / register; Carry Carry). Rebuilt from the page picture + layout."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "each of other views"
---

# CPU View Window

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ CPU inspection and debugging, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

![CPU View window](images/p154-cpu-view.png)

The CPU View displays several items of processor information.

|-|-|
| `IX` | index register |
| `IY` | index register |
| `SP` | stack pointer |
| `PC` | program counter |
| `AF` | accumulator/Flag register |
| `BC` | register |
| `DE` | register |
| `HL` | register |
| `A’F’` | alternative register |
| `B’C’` | alternative register |
| `D’E’` | alternative register |
| `H’L’` | alternative register |
| Sign | Sign — flags |
| Zero | Zero — flags |
| Parity/Overflow | Parity/Overflow flag |
| Half Carry | Half Carry |
| Carry | Carry |
| Add/Sub | Flag set if a subtraction operation occurred, otherwise is reset for any other operation. |
| Tstate | Time State — counts the number of time periods. |
| Reset Z80 registers and gate array output ports. |  |
| Stack | List the values currently pushed onto the stack. |
| Interrupts | Indicates if interrupts are enabled. |
