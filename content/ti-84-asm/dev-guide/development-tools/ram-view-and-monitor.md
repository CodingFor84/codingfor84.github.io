---
title: RAM View Window
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "157-158"
printedPages: "146-147"
section: RAM View Window
pageCoverage: "157 from heading RAM View Window; 158 full"
flags:
  - "PDF 157 leftover above this file is the Flash Monitor screenshot. It belongs to disassembly-and-flash.md and is not in this file."
  - "PDF 159 was extracted only to locate the stop heading Memory Map Window. That heading, body, Memory Map screenshot, and Calculator Simulator Window are not in this file."
  - "Two teal size-27 heads combined: live H1 is RAM View Window; RAM Monitor Window is H2."
  - "RAM Monitor body is flush-left in pdftotext/XML (left 108, same as the heading). Page picture confirms one full-width paragraph, not a second column."
  - "dump_table_grid found no boxed tables on 157-159 (header/footer rules only)."
  - "pdfimages: four indexed bitmaps. This file owns p157 Ram (526x286 trim to 476x284) and p158 Ram Monitor (526x305 trim to 495x305). p157 Flash Monitor (526x306) belongs to the previous file. p159 Memory Map (528x247) belongs to the next file."
  - "Canvases were 526 px wide. --trim removed the white field; chrome is flush."
  - "No Fig. N captions; short alts only."
  - "XML double spaces after some periods collapsed to one (pdftotext has one space)."
  - "00 / 11 / 99 / FF shipped in backticks."
  - "check_extract on 157-158 will be low because of Flash Monitor leftover on 157."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "pressing enter"
  - "both read from, and written to"
---

# RAM View Window

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ RAM inspection and debugging, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

Displays the entire contents of RAM. This is the Edit/View screen. The ASCII representation of data is in a column on the right. The Start Address edit box is used to view addresses by entering the desired page/address and pressing enter. Right clicking in the window allows you to toggle between physical addressing and logical addressing modes.

![Ram view](images/p157-ram-view.png)

## RAM Monitor Window

The RAM monitor notifies you if a location in RAM has been read from, written to, or both. The Start Address edit box is used to view addresses by entering the desired page/address and pressing enter. Right clicking in the window allows you to toggle between physical addressing and logical addressing modes, and to clear the monitor. If a location has not been accessed, it will contain `00`. When the location has been read from, it will contain `11`. If the location has been written to, it will contain `99`. If the location has been both read from, and written to since the monitor was cleared, then it will contain `FF`. Selecting View, then Clear RAM Monitor resets all locations to `00`.

![Ram Monitor](images/p158-ram-monitor.png)
