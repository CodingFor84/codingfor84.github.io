---
title: Debugging the Application
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "143-146"
printedPages: "131-134"
section: Debugging the Application
pageCoverage: "143-145 full; 146 until heading Signing the Application"
possibleTypos:
  - "at x4080"
  - "C:\\Mydemo\\mydemo.83d vs C:\\mydemo\\mydemo.hex"
---

# Debugging the Application

::: warning Superseded TI-83 Plus SDK workflow
This page comes from the original TI-83 Plus Developer Guide and describes debugging in the retired Windows TI Flash Debugger. Use WabbitEmu, TilEm2, or `ti84emu` to step through code, inspect RAM, and set breakpoints on monochrome TI-84+.
:::

In the following steps we will demonstrate some of the debug capabilities. We will set a breakpoint at the start of our application and after the Hello string is copied to RAM. We will then modify the RAM copy of the string to HOWDY.

1. Select Debug, and then Stop.
2. Select View, and then Memory Map.

This view shows us that the Hello application is on page `0x15` of Flash.

![Memory Map view](images/p143-memory-map.png)

1. Select Debug, and then Breakpoints.
2. Update the Edit Breakpoints dialog box so that it looks like the following:

   ![Edit Breakpoints dialog](images/p143-edit-breakpoints.png)

::: info Note:
If we look at the hello.lst file we will see that **`StartApp`**: is located `0x80` bytes from the start of the page (at x4080).
:::

Next:

1. Click OK to exit the Edit Breakpoints dialog.
2. Select Debug, and then Go.
3. Click on the <kbd>APPS</kbd> key of the calculator. Note that the Status of the Debugger is Running.
4. Click on the <kbd>2</kbd> key of the calculator. The status of the Debugger will change to Halted when the breakpoint is reached.

   ![Debugger halted at the breakpoint](images/p144-breakpoint-halted.png)

Now:

1. Right Click on address line 4098 to bring up the breakpoints pop-up menu.
2. Select Set Breakpoint.
3. Select Debug, and then Go. The calculator display will be cleared and the disassembly view will be updated to indicate that it is stopped at address 4098.
4. Select View, and then RAM to bring up the RAM view. In the Start Address field enter `OP1`.

   ![RAM view](images/p145-ram-view.png)

Finally:

1. Change byte 18479 from 45 E to 4F O, 18480 from 4C L to 57 W, 18481 from 4C L to 44 D and 18482 from 4F O to 59 Y.
2. Select Debug, and then Go. The calculator will display HOWDY.
3. Click any key on the calculator to quit the application.
4. Select Debug, and then Stop.
5. Select Debug, and then Breakpoints to bring up the Edit Breakpoints dialog box. Disable the breakpoints by clicking on each of the check boxes in the breakpoint list.
6. Select Debug, and then Go.
7. Click the <kbd>APPS</kbd> key on the calculator.
8. Click the <kbd>2</kbd> key on the calculator. The Hello application will run and display Hello again.
9. Click any key on the calculator to quit the application.

Now we will modify Flash to change the original Hello string so that the change will persist between each execution of the application.

1. Select Debug, and then Stop.
2. Select View, and then Flash.
3. In the Start Address field enter `1540A3`. The application is on page `0x15`. If we look at the hello.lst file, we will see that the Hello string begins at offset `40A3`.
4. Change the byte at address `1540A3` to `0x53`, `1540A4` to `0x54`, `1540A5` to `0x41`, `1540A6` to `0x52` and `1540A7` to `0x53`.
5. Select Debug, and then Go.
6. Click the <kbd>APPS</kbd> key on the calculator.
7. Click the <kbd>2</kbd> key on the calculator.
8. The calculator will display STARS (as in the Dallas Stars, the 1999 Stanley Cup Champions) each time the application runs.
9. Select File, and then Close to close the debug session. A dialog box will appear asking if you want to save changes.
10. Click the Yes button.
11. The Save As dialog box will appear. Save debug session to `C:\Mydemo\mydemo.83d`.
12. Select File, and then Exit to exit the Debugger.
