---
title: Disassembly View Window
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "155-157"
printedPages: "144-146"
section: Disassembly View Window
pageCoverage: "155 from heading Disassembly View Window; 156 full; 157 until heading RAM View Window"
flags:
  - "PDF 155 leftover above this file is the CPU View Window tail (Half Carry through Interrupts). It belongs to cpu-view-window.md and is not in this file."
  - "PDF 157 leftover from RAM View Window (heading, body, and Ram screenshot) is not in this file. Flash Monitor screenshot on 157 is in this file."
  - "Three teal size-27 heads combined: live H1 is Disassembly View Window; Flash View Window and Flash Monitor Window are H2."
  - "Flash Monitor body is flush-left in pdftotext/XML (left 108, same as the heading). Page picture confirms one full-width paragraph, not a second column."
  - "dump_table_grid found no boxed tables on 155-157 (header/footer rules only). CPU View hanging name|meaning on 155 is leftover, not this file."
  - "pdfimages: four indexed bitmaps. This file owns p155 Disassembly (526x307 trim to 483x283), p156 Flash (526x308 trim to 513x308), p157 Flash Monitor (526x306 trim to 496x306). p157 Ram (526x286) sits under RAM View Window and is not copied here."
  - "Canvases were 526 px wide (not 528). --trim still removed the white field; chrome is flush."
  - "No Fig. N captions; short alts only."
  - "XML double spaces after some periods collapsed to one (pdftotext has one space)."
  - "00 / 11 / 99 / FF shipped in backticks."
  - "check_extract on 155-157 will be low because of CPU View leftover on 155 and RAM View leftover on 157."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "pressing enter"
  - "both read from, and written to"
---

# Disassembly View Window

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ disassembly and Flash inspection, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

Contains the address, byte code, and instructions of the disassembled code. Breakpoints can be set and cleared from this screen by use of the right mouse click. This window is automatically invoked when the Debugger STOP key is pressed.

![Disassembly view](images/p155-disassembly.png)

## Flash View Window

Displays the entire contents of Flash memory. This is the Edit/View screen. The ASCII representation of data is in a column on the right. The Start Address edit box is used to view addresses by entering the desired page/address and pressing enter. Right clicking in the window allows you to toggle between physical addressing and logical addressing modes.

![Flash view](images/p156-flash-view.png)

## Flash Monitor Window

The Flash monitor notifies you if a location in Flash ROM has been read from, written to, or both. The Start Address edit box is used to view addresses by entering the desired page/address and pressing enter. Right clicking in the window allows you to toggle between physical addressing and logical addressing modes, and to clear the monitor. If a location has not been accessed, it will contain `00`. When the location has been read from, it will contain `11`. If the location has been written to, it will contain `99`. If the location has been both read from, and written to since the monitor was cleared, then it will contain `FF`. Selecting View, then Clear Flash Monitor resets all locations to `00`.

![Flash Monitor](images/p157-flash-monitor.png)
