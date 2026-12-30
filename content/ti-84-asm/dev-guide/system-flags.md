---
title: System Flags
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "22-27"
printedPages: "12-17"
section: System RAM Areas
pageCoverage: "22 from heading System RAM Areas; 23-26 full; 27 until heading OP1 through OP6 RAM Registers"
flags:
  - "dump_table_grid on PDF 23–26 only sees IY Offset + Equate Description (2 columns). Table 2.1 is 4 columns (Flag Name, IY Offset, Equate Description, Comments). Rebuilt from page pictures + XML"
  - "Table 2.1 continues across PDF 23–26; one table. Comment 1 sits under the PDF 24 chunk and Comment 2 under PDF 26; both follow the combined table"
  - "PDF uses a custom-font glyph between 5 and 7 in “5×7 font” (XML empty, font JHDAMP+TT10B0o00)"
  - "Keycap font JHDAOF+TT10B2o00: É = ON, ƒ = ALPHA (human named 2026-08-20)"
possibleTypos:
  - "shifLwrAlpha"
---

# System RAM Areas

The details about system RAM follow.

## System Flags

This area of RAM is used for bit flags. The TI-83 Plus accesses these flags through the Z80’s `IY` register. The `IY` register is set to the start of this flag area and does not change, resulting in easy bit manipulation.

**Example:**

```asm
    SET     trigDeg,(IY+trigFlags)        ; set to degree angle mode
```

`trigFlags` is the byte offset from the start of the flag area.

Some system flags that an application might use are listed in Table 2.1, along with information needed to support basic ASM programming on the TI-83 Plus.

The values for these symbols are located in the include file, `TI83plus.inc`.

::: info TI-84+ / TI-84+ SE note
OS 2.21–2.55MP on monochrome TI-84+ and TI-84+ SE calculators adds extra flag bytes beyond Table 2.1, including `extraHookFlags` (`$3E`) and MathPrint mode flags.
:::

| Flag Name | IY Offset | Equate Description | Comments |
| --- | --- | --- | --- |
| **`trigDeg`** | `trigFlags` | 0 = radian angle mode<br>1 = degree angle mode |  |
| **`plotLoc`** | `plotFlags` | 0 = write to display and buffer<br>1 = write to display only | Determines whether the graph line and point routines draw to the display or to the graph backup buffer, ***`plotSScreen`***. |
| **`plotDisp`** | `plotFlags` | 0 = graph screen not in display<br>1 = graph in display |  |
| **`grfFuncM`** | `grfModeFlags` | 1 = function graph mode |  |
| **`grfPolarM`** | `grfModeFlags` | 1 = polar graph mode |  |
| **`grfParamM`** | `grfModeFlags` | 1 = parametric graph mode |  |
| **`grfRecurM`** | `grfModeFlags` | 1 = sequence graph mode |  |
| **`graphDraw`** | `graphFlags` | 0 = graph is up to date<br>1 = graph needs to be updated |  |
| **`grfDot`** | `grfDBFlags` | 0 = graph connected draw mode<br>1 = graph dot draw mode |  |
| **`grfSimul`** | `grfDBFlags` | 0 = sequential graph draw mode<br>1 = simultaneous graph draw mode |  |
| **`grfGrid`** | `grfDBFlags` | 0 = graph mode grid off<br>1 = graph mode grid on |  |
| **`grfPolar`** | `grfDBFlags` | 0 = graph — rectangular coordinates<br>1 = graph — polar coordinates |  |
| **`grfNoCoord`** | `grfDBFlags` | 0 = graph coordinates off<br>1 = graph coordinates on |  |
| **`grfNoAxis`** | `grfDBFlags` | 0 = graph draw axis<br>1 = graph no axis |  |
| **`grfLabel`** | `grfDBFlags` | 0 = graph labels off<br>1 = graph labels on |  |
| **`textEraseBelow`** | `textFlags` | 1 = erase line below small font when writing small font | Deals with displaying small variable font characters, when set the pixels below the character displayed are cleared. See routines **`VPutMap`** and **`VPutS`**. |
| **`textInverse`** | `textFlags` | 1 = write in reverse video | Affects both the normal 5×7 font and the small variable width font. |
| **`onInterrupt`** | `onFlags` | 1 = <kbd>ON</kbd> key interrupt occurred | The <kbd>ON</kbd> key is interrupt driven, but it does not automatically stop execution. Flag is set by the interrupt handler when the <kbd>ON</kbd> key is pressed. An application must poll (test) this flag to implement the <kbd>ON</kbd> key press as a *break*. |
| **`statsValid`** | `statFlags` | 1 = stat results are valid |  |
| **`fmtExponent`** | `fmtFlags` | 1 = scientific display mode | Resetting signifies NORMAL mode setting. |
| **`fmtEng`** | `fmtFlags` | 1 = engineering display mode | Resetting signifies NORMAL mode setting. |
| **`fmtReal`** | `fmtFlags` | 1 = real math mode | See Comment 1 below. |
| **`fmtRect`** | `fmtFlags` | 1 = rect complex math mode | See Comment 1 below. |
| **`fmtPolar`** | `fmtFlags` | 1 = polar complex math mode | See Comment 1 below. |
| **`curAble`** | `curFlags` | 1 = cursor flash enabled |  |
| **`curOn`** | `curFlags` | 1 = cursor is showing |  |
| **`curLock`** | `curFlags` | 1 = cursor is locked off |  |
| **`appTextSave`** | `appFlags` | 1 = save characters written in ***`textShadow`*** | Places a copy of the character, normal font only, written to the display into the ***`textShadow`*** buffer. |
| **`appAutoScroll`** | `appFlags` | 1 = auto-scroll text on last line | Causes the screen to automatically scroll when the normal font is written to the display and goes beyond the last row of the screen. |
| **`indicRun`** | `indicFlags` | 1 = run indicator is enabled<br>0 = run indicator is disabled | Controls the run indicator that is displayed in the upper right corner of the display. See Run Indicator section. |
| **`comFailed`** | `getSendFlg` | 1 = com failed<br>0 = com did not fail |  |
| **`apdRunning`** | `apdFlags` | 1 = APD™ is running<br>0 = APD™ is not running |  |
| **`indicOnly`** | `indicFlags` | 1 = only update run indicator | Sets the interrupt handler to update the run indicator, but not to process APD, blink the cursor, or scan for keys. It is useful when executing I/O link port operations for speed. |
| **`shift2nd`** | `shiftFlags` | 1 = second key pressed |  |
| **`shiftAlpha`** | `shiftFlags` | 1 = alpha mode |  |
| **`shifLwrAlpha`** | `shiftFlags` | 1 = lower case, shift alpha set also |  |
| **`shiftALock`** | `shiftFlags` | 1 = alpha lock, shift alpha set also |  |
| **`grfSplit`** | `sGrFlags` | 1 = horizontal graph split mode |  |
| **`vertSplit`** | `sGrFlags` | 1 = vertical graph split mode |  |
| **`textWrite`** | `sGrFlags` | 1 = small font writes to buffer<br>0 = small font writes to display | Use when writing small font characters. Determines if the character will be written to the display or to the corresponding location in the graph backup buffer, ***`plotSScreen`***. Useful for building a screen in RAM and then displaying it in its entirety at once. |
| **`fullScrnDraw`** | `apiFlag4` | 1 = allows draws to use column 95 and row 0 |  |
| **`bufferOnly`** | `plotFlag3` | 1 = draw to graph buffer only | Causes all of the graph line and point routines (pixel coordinates as inputs) to be drawn to the graph backup buffer instead of to the display. |
| **`fracDrawLFont`** | `fontFlags` | 1 = draw large font in `UserPutMap` | Enables the normal font to be drawn using the small font coordinate system. See section on Display in the System Routine Documentation. |
| **`customFont`** | `fontFlags` | 1 = draw custom characters | Allows an application to have the small font routines display a font defined by an application. See section on Display in the System Routine Documentation. |
| **`lwrCaseActive`** | `appLwrCaseFlag` | 1 = enable lower case in **`GetKey`** loop | Causes the **`GetKey`** routine to recognize lower case alpha key presses. When set, the key sequence <kbd>ALPHA</kbd><kbd>ALPHA</kbd> causes lower case alpha mode to be set. |
| **`asm_Flag1_0`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_1`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_2`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_3`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_4`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_5`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_6`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag1_7`** | `asm_Flag1` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_0`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_1`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_2`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_3`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_4`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_5`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_6`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag2_7`** | `asm_Flag2` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_0`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_1`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_2`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_3`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_4`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_5`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_6`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |
| **`asm_Flag3_7`** | `asm_Flag3` | available for ASM programming | See Comment 2 below. |

[Table 2.1: System Flags]

**Comment 1:** Controls the mode setting: REAL a + bi re^θi located on the mode screen.

**Comment 2:** Used by applications to provide easy bit flag implementation. Once an application completes, flag will most likely be changed by another application. It will not hold its state.
