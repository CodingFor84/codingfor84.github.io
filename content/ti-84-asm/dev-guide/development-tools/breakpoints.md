---
title: Breakpoints
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "152-153"
printedPages: "141-142"
section: Breakpoints
pageCoverage: "152 from heading Breakpoints; 153 full"
flags:
  - "PDF 152 leftover above Breakpoints is empty Getting Started body (getting-started.md until Breakpoints)."
  - "CPU View Window is not on PDF 153 (TOC/outline: PDF 154). The sentence after the Trace Options screenshot is not under that heading; included here. Page 153 is full for this file."
  - "Address Watch screenshot sits on PDF 153 above Trace Options; it belongs with Address Watch Points (prose on 152)."
  - "dump_table_grid found no boxed tables on 152-153 (header/footer rules only)."
  - "pdfimages: p152 Edit Breakpoints 528x301 trimmed 327x301; p153 Address Watch 622x384 trimmed 377x358; p153 Trace Options 526x286 trimmed 276x231. No Fig. N captions; short alts only."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "Debug/Breakpoint drop down menu"
  - "each of other views"
---

# Breakpoints

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ debugging and breakpoints, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

Setting breakpoints is available via the manual setup dialog box from the (Debug/Breakpoint drop down menu). To remove breakpoints, select the breakpoint and press the Remove button.

![Edit Breakpoints dialog](images/p152-edit-breakpoints.png)

## Address Watch Points

Address watch points will notify you if an address in RAM or Flash has been read from, written to, or accessed.

![Address Watch dialog](images/p153-address-watch.png)

## Trace Options

This dialog box presents options to be considered in performing a trace such as page, and address ranges.

![Trace Options dialog](images/p153-trace-options.png)

Let us now look at the CPU View first, then we will present each of other views with details of each.
