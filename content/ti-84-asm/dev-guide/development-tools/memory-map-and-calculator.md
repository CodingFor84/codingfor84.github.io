---
title: Memory Map Window
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "159-161"
printedPages: "148-150"
section: Memory Map Window
pageCoverage: "159 full; 160 full; 161 until heading Symbol Table"
flags:
  - "PDF 159 starts at Memory Map Window. No RAM Monitor leftover on this page (RAM Monitor is PDF 158)."
  - "PDF 161 leftover from Symbol Table (heading, body, screenshot) and Trace Log Window is not in this file."
  - "Two teal size-27 heads combined: live H1 is Memory Map Window; Calculator Simulator Window is H2."
  - "dump_table_grid found no boxed tables on 159-161 (header/footer rules plus the Note box on 161). No hanging name|meaning tables."
  - "PDF 160 list: two bullets. Nested prose under the second bullet (four paragraphs about 83pkeymap.cfg / 83pkeys.cfg / pckeys.cfg) starts at that item’s text column (2). Soft wraps joined."
  - "Note box on PDF 161 is page-level after the list (XML Note left 167 vs nested prose left 189; full-width box above Symbol Table). Not indented under the keyboard-mapping bullet."
  - "pdfimages: three bitmaps. This file owns p159 Memory Map (528x247 indexed, trim to 339x247) and p160 calculator (256x551 RGB, trim to 244x551). p161 Symbol Table 526x308 sits under Symbol Table and is not copied here."
  - "No Fig. N captions; short alts only."
  - "XML double spaces after some periods collapsed to one (pdftotext has one space)."
  - "check_extract on 159-161 will be low because of Symbol Table + Trace Log leftover on 161. 159 has no leftover."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "The 83pkeys.cfg file. contains"
---

# Memory Map Window

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ memory mapping inspection and emulation, use WabbitEmu, TilEm2, or `ti84emu` instead.
:::

Shows which pages of Flash and RAM are currently mapped in the Z80 address space.

![Memory Map window](images/p159-memory-map.png)

## Calculator Simulator Window

The following screen shot contains an active simulated TI-83 Plus calculator. The latest operating system is included during the installation of the simulator. Selecting **Go** from the Debug menu activates the calculator simulator with the operating system operational. When a new release of the operating system is produced, it will be available from the TI web site for download and installation.

![Calculator Simulator window](images/p160-calculator.png)

The input to the TI-83 Plus calculator window can be done in two ways:

- Pressing the simulated keys with the mouse cursor and seeing the results on the screen.
- Using the computer keyboard keys and seeing the results on the screen. This method is provided via three configuration files that are included in the SDK — `83pkeymap.cfg`, `83pkeys.cfg`, and `pckeys.cfg`.

  The `83pkeymap.cfg` file contains the mappings from the PC keys to the TI-83 Plus keys.

  The `83pkeys.cfg` file. contains the TI-83 Plus keyboard keys with their values.

  The `pckeys.cfg` file contains the PC keyboard keys with their hex values.

  While all three files are viewable and editable in various editors including Notepad, the only file that should be edited by the developer is the `83pkeymap.cfg` file.

::: info Note:
Shift key mapping is not supported.
:::
