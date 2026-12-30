---
title: Key Press Recording and Playback
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "166-167"
printedPages: "155-156"
section: Key Press Recording and Playback
pageCoverage: "166 full; 167 full"
flags:
  - "PDF 166 starts at Key Press Recording and Playback. No Link Settings leftover on this page (Link Settings ends on 165)."
  - "PDF 167 is the last Chapter 4 body page. Glossary starts on PDF 168 and is not in this file."
  - "Four teal size-27 heads: live H1 is Key Press Recording and Playback; Save/Display/Compare Calculator Screens, Terminating a Session, and Support in Writing Applications are H2."
  - "dump_table_grid on 166 found no boxed table (header/footer rules only). On 167 it clustered the two Note boxes plus the Terminating a Session heading as a 3-row 1-column 'table'. Those are note boxes and a heading, not a table. Shipped as ::: info Note: containers."
  - "pdfimages: three indexed 526-px-wide bitmaps. --trim flushed the Word canvas: p166 Keypress Recording 526x266 to 428x266; p166 Keypress Playing Setup 526x223 to 464x223; p167 Save As 526x286 to 428x266. No Fig. N captions; short alts only."
  - "XML leading space on the Key Press Playing Setup paragraph (left 108, same as the other 166 body) dropped as Distiller; page picture is flush left."
  - "XML double spaces after some periods collapsed to one. Distiller extra space after TI-83 Plus in the footer was stripped with the footer."
  - "Ellipses kept as in the PDF: Key Press Recording Setup... (three dots) vs Key Press Playing Setup… (U+2026)."
  - "Keypress.txt, *.dat, .83d, and <xyz>.clc in backticks. Body is ArialMT, not bold; menu names left as prose."
  - "Support resources: three hanging items (XML left 162). First two italic (font 9); third roman with a black URL (not a tagged link). Shipped as a Markdown list, no invented numbers; URL left as plain text."
  - "Terminating a Session and Support bodies are indented in XML (left 162 vs heading 108). Shipped as normal paragraphs / a list, not a code block."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "Compare Two Calculator Screen"
  - "TI-83 Plus Developer’s Guide (this book)"
---

# Key Press Recording and Playback

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger (along with retired TI developer links). For scripted key input and automated testing on monochrome TI-84+, use `ti84emu` (headless CLI) or WabbitEmu / TilEm2 instead.
:::

This option allows you to record a series of key presses and play them back at a specified rate.

Select Tools, then Start Key Press Recording to start recording. All key presses will be saved into a file named `Keypress.txt`. Select Tools, then End Key Press Recording to stop recording. Selecting Tools, then Key Press Recording Setup... allows you to save the key presses into a different file.

![Select Keypress Recording File dialog](images/p166-keypress-recording.png)

Selecting Tools, then Key Press Playing Setup… will bring up the Key Press Playing Setup dialog box. You can select between Automatic and Manual playback, choose a different keypress file, and select the time between key presses (Automatic mode).

![Keypress Playing Setup dialog](images/p166-keypress-playing-setup.png)

Select Tools, then Start Key Press Playing to start playing the key presses. When the end of the key press file is reached, a message will prompt you to either play the key presses again or stop.

Selecting the Mouse Cursor Tracking Enable option will put the mouse cursor on the keys as they are being played back.

## Save/Display/Compare Calculator Screens

Select Tools, then Save Current Calculator Screen to save the current calculator screen into a file (`*.dat`). Select Tools, then Display a Calculator Screen to display a saved calculator screen. Select Tools, then Compare Two Calculator Screen to compare two saved calculator screens.

::: info Note:
The Tools menu is also available by right-clicking on the calculator window.
:::

## Terminating a Session

Selecting Close from the File menu allows you to save the current debugging session.

::: info Note:
The default extension is `.83d`. This action also saves the `<xyz>.clc` file.
:::

![Save As dialog](images/p167-save-as.png)

## Support in Writing Applications

There are various sources for help in writing TI-83 Plus applications. A few of these resources include:

- *TI-83 Plus Developer’s Guide (this book).*
- *TI-83 Plus Graphing Calculator Guidebook*
- TI-83 Plus Tutorials @ http://education.ti.com/developer/deselect.html
