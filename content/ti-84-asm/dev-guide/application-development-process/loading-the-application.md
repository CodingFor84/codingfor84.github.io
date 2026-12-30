---
title: Loading the Application into the Simulator
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "141-142"
printedPages: "129-130"
section: Loading the Application into the Simulator
pageCoverage: "141 from heading Loading the Application into the Simulator; 142 full"
flags:
  - "Starts at Loading the Application into the Simulator on PDF 141. creating-multiple-page-application.md owns 141 until that heading (Building the Application ended on 140; 141 body is this heading)."
  - "Stopped before Debugging the Application on PDF 143 (debugging-the-application.md, accepted)."
  - "dump_table_grid found no boxed tables on 141-142 (header/footer rules only)."
  - "pdfimages 141-142: two 528x531 RGB calculator shots on a Word canvas; trimmed flush 244x531."
  - "Keycap font Œ (U+0152) -> APPS; ‘ (U+2018) -> CLEAR; Arial bold 2 -> kbd 2."
  - "settings.md and content/.vitepress/config.ts were not updated (explicit instruction)."
possibleTypos:
  - "Application three will be titled Hello"
---

# Loading the Application into the Simulator

::: warning Superseded TI-83 Plus SDK workflow
This page comes from the original TI-83 Plus Developer Guide and describes loading `.hex` files into the retired Windows TI Flash Debugger. Load signed `.8xk` Flash Apps or `.8xp` RAM programs directly into `ti84emu`, WabbitEmu, or TilEm2 instead.
:::

1. Start the TI Flash Debugger.
2. Select File, and then New, then TI-83 Plus.
3. Select Debug, and then Go. The TI-83 Plus calculator will be displayed.
4. Click on the <kbd>APPS</kbd> key of the calculator.

   ![Calculator APPLICATIONS menu](images/p141-calculator-apps.png)

Next:

1. Click the <kbd>CLEAR</kbd> button on the calculator.
2. On the Debugger menu select Debug, and then Stop.
3. Select Load, and then Application.
4. In the Load Application dialog box, double click on the file `C:\mydemo\mydemo.hex`.
5. Select Debug, and then Go.
6. Click on the <kbd>APPS</kbd> key on the calculator. Application three will be titled **Hello**.

   ![Calculator after loading the Hello application](images/p142-load-application.png)

Next:

1. Click the <kbd>2</kbd> key on the calculator to run the Hello application. Hello will appear on the screen.
2. Click on any key of the calculator to quit the Hello application.
