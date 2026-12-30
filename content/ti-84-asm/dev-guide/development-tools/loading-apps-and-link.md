---
title: Loading Applications and RAM Files
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "164-165"
printedPages: "153-154"
section: Loading Applications and RAM Files
pageCoverage: "164 full; 165 full"
flags:
  - "PDF 164 starts at heading Loading Applications and RAM Files (first body after header). OP Table Window is on PDF 163, not 164 — no OP Table leftover on this page."
  - "PDF 166 leftover from heading Key Press Recording and Playback is not in this file (that heading is the first body on 166). pdfPages is 164-165 only."
  - "Two teal size-27 heads: live H1 is Loading Applications and RAM Files; Link Settings is H2."
  - "dump_table_grid found no boxed tables on 164-166 (header/footer rules only)."
  - "pdfimages: five indexed bitmaps. This file owns p164 Load Application (526x286 trim to 428x266), p164 Load File (526x286 trim to 428x266), p165 Link Settings (335x275, already flush). p166 Keypress Recording (526x266) and Keypress Playing Setup (526x223) sit under Key Press Recording and Playback and are not copied here."
  - "Canvases were 526 px wide on 164. --trim flushed the white field; chrome is flush. Link Settings was already tight."
  - "No Fig. N captions; short alts only."
  - "XML double spaces after some periods collapsed to one (pdftotext has one space). Distiller extra space after TI-83 Plus in the footer was stripped with the footer."
  - "Enable simulator to calculator link is a checkbox label in the screenshot but XML body text is the same ArialMT as the rest of the paragraph (not bold, not mono). Left plain — not backticks or bold."
  - "Ellipses kept as in the XML: Load/Application... (three dots) vs Load/RAM File… (U+2026). Layout dumped Load/RAM File. (one period) — ignored."
  - "TM kept on TI-GRAPH LINK™ / TI Connect™ in the troubleshooting list and the follow-on sentence (layout showed T). First mention TI-GRAPH LINK cable has no TM, matching the PDF."
  - "Loading Applications body lines are indented in XML (left 162 vs heading 108). Shipped as normal paragraphs, not a list or code block."
  - "Troubleshooting link errors: is body text (not a heading), then a numbered list. Wrapped lines start at the item text column (3 spaces)."
  - "check_extract on 164-165 should be high. A 164-166 run would be low because of Key Press leftover on 166. No OP Table leftover on 164."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "send and receive data to an external device"
---

# Loading Applications and RAM Files

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger and serial COM-port `TI-GRAPH LINK` cable setup. Use `ti84emu`, WabbitEmu, or TilEm2 to load `.8xp`/`.8xk` files during testing, and TI Connect CE over USB to transfer files to a real TI-84+.
:::

Selecting the Load/Application... menu item allows you to load an Application.

![Load Application dialog](images/p164-load-application.png)

Selecting the Load/RAM File… menu item allows you to load a RAM file.

![Load File dialog](images/p164-load-file.png)

## Link Settings

The Link Settings dialog box allows you to configure communications settings. Selecting Enable simulator to calculator link will allow you to send and receive data to an external device (calculator, CBL, CBL2, CBR, etc.) through the TI-GRAPH LINK cable.

![Link Settings dialog](images/p165-link-settings.png)

Troubleshooting link errors:

1. Make sure that the cable is firmly connected to both the serial port and the external device.
2. Make sure that the serial port is enabled, and that the COM port is not in use by another device.
3. Close any conflicting software programs (TI-GRAPH LINK™, TI Connect™ software, some personal organizer software, etc.).

For more information, refer to the TI-GRAPH LINK™ or TI Connect™ documentation.
