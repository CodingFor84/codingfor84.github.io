---
title: System RAM and System Variables
chapterNumber: 2
sourcePages: "13-22"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# System RAM and System Variables

## System Flags

This area of RAM is used for bit flags. The TI-83 Plus accesses these flags through the Z80's IY register. The IY register is set to the start of this flag area and does not change, resulting in easy bit manipulation.

```asm
SET trigDeg,(IY+trigFlags)  ; set to degree angle mode
```

trigFlags is the byte offset from the start of the flag area.

Some system flags that an application might use are listed in Table 2.1, along with information needed to support basic ASM programming on the TI-83 Plus.

The values for these symbols are located in the include file, TI83plus.inc.

## Table 2.1: System Flags

| Flag Name | IY Offset | Equate Description | Comments |
| --- | --- | --- | --- |
| trigDeg | trigFlags | 0 = radian angle mode<br>1 = degree angle mode |  |
| plotLoc | plotFlags | 0 = write to display and buffer<br>1 = write to display only | Determines whether the graph line and point routines draw to the display or to the graph backup buffer, `plotSScreen`. |
| plotDisp | plotFlags | 0 = graph screen not in display<br>1 = graph in display |  |
| grfFuncM | grfModeFlags | 1 = function graph mode |  |
| grfPolarM | grfModeFlags | 1 = polar graph mode |  |
| grfParamM | grfModeFlags | 1 = parametric graph mode |  |
| grfRecurM | grfModeFlags | 1 = sequence graph mode |  |
| graphDraw | graphFlags | 0 = graph is up to date<br>1 = graph needs to be updated |  |
| grfDot | grfDBFlags | 0 = graph connected draw mode<br>1 = graph dot draw mode |  |
| grfSimul | grfDBFlags | 0 = sequential graph draw mode<br>1 = simultaneous graph draw mode |  |
| grfGrid | grfDBFlags | 0 = graph mode grid off<br>1 = graph mode grid on |  |
| grfPolar | grfDBFlags | 0 = graph — rectangular coordinates<br>1 = graph — polar coordinates |  |
| grfNoCoord | grfDBFlags | 0 = graph coordinates off<br>1 = graph coordinates on |  |
| grfNoAxis | grfDBFlags | 0 = graph draw axis<br>1 = graph no axis |  |
| grfLabel | grfDBFlags | 0 = graph labels off<br>1 = graph labels on |  |
| textEraseBelow | textFlags | 1 = erase line below small font when writing small font | Deals with displaying small variable font characters, when set the pixels below the character displayed are cleared. See routines `VPutMap` and `VPutS`. |
| textInverse | textFlags | 1 = write in reverse video | Affects both the normal 5–7 font and the small variable width font. |
| onInterrupt | onFlags | 1 = [ON] key interrupt occurred | The [ON] key is interrupt driven, but it does not automatically stop execution. Flag is set by the interrupt handler when the [ON] key is pressed. An application must poll (test) this flag to implement the [ON] key press as a break. |
| statsValid | statFlags | 1 = stat results are valid |  |
| fmtExponent | fmtFlags | 1 = scientific display mode | Resetting signifies NORMAL mode setting. |
| fmtEng | fmtFlags | 1 = engineering display mode | Resetting signifies NORMAL mode setting. |
| fmtReal | fmtFlags | 1 = real math mode | See Comment 1 below. |
| fmtRect | fmtFlags | 1 = rect complex math mode | See Comment 1 below. |
| fmtPolar | fmtFlags | 1 = polar complex math mode | See Comment 1 below. |
| curAble | curFlags | 1 = cursor flash enabled |  |
| curOn | curFlags | 1 = cursor is showing |  |
| curLock | curFlags | 1 = cursor is locked off |  |
| appTextSave | appFlags | 1 = save characters written in `textShadow` | Places a copy of the character, normal font only, written to the display into the `textShadow` buffer. |
| appAutoScroll | appFlags | 1 = auto-scroll text on last line | Causes the screen to automatically scroll when the normal font is written to the display and goes beyond the last row of the current window. |
| indicRun | indicFlags | 1 = run indicator is enabled<br>0 = run indicator is disabled | Controls the run indicator that is displayed in the upper right corner of the display. See Run Indicator section. |
| comFailed | getSendFlg | 1 = com failed<br>0 = com did not fail |  |
| apdRunning | apdFlags | 1 = APD is running<br>0 = APD is not running |  |
| indicOnly | indicFlags | 1 = only update run indicator | Sets the interrupt handler to update the run indicator, but not to process keys. It is useful when executing I/O link port operations for speed. |
| shift2nd | shiftFlags | 1 = second key pressed |  |
| shiftAlpha | shiftFlags | 1 = alpha mode |  |
| shiftLwrAlpha | shiftFlags | 1 = lower case, shift alpha set also |  |
| shiftALock | shiftFlags | 1 = alpha lock, shift alpha set also |  |
| grfSplit | sGrFlags | 1 = horizontal graph split mode |  |
| vertSplit | sGrFlags | 1 = vertical graph split mode |  |
| textWrite | sGrFlags | 1 = small font writes to buffer<br>0 = small font writes to display | Use when writing small font characters. Determines if the character will be written to the display or to the graph backup buffer location in the graph backup buffer, `plotSScreen`. Useful for building a screen in RAM and then displaying it in its entirety at once. |
| fullScrnDraw | apiFlg4 | 1 = allows draws to use column 95 and row 0 |  |
| bufferOnly | plotFlg3 | 1 = draw to graph buffer only | Causes all of the graph line and point routines (pixel coordinates as inputs) to be drawn to the graph backup buffer instead of to the display. |
| fracDrawLFont | fontFlags | 1 = draw large font in UserPutMap | Enables the normal font to be drawn using the small font coordinate system. See section on Display in the System Routine Documentation. |
| customFont | fontFlags | 1 = draw custom characters | Allows an application to have the small font routines display a font defined by an application. See section on Display in the System Routine Documentation. |
| lwrCaseActive | appLwrCaseFlag | 1 = enable lower case in GetKey loop | Causes the GetKey routine to recognize lower case alpha key presses. When set, the key sequence [ALPHA][ALPHA] causes lower case alpha mode to be set. |
| asm_Flag1_0 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_1 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_2 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_3 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_4 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_5 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_6 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag1_7 | asm_Flag1 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_0 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_1 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_2 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_3 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_4 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_5 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_6 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag2_7 | asm_Flag2 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_0 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_1 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_2 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_3 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_4 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_5 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_6 | asm_Flag3 | available for ASM programming | See Comment 2 below. |
| asm_Flag3_7 | asm_Flag3 | available for ASM programming | See Comment 2 below. |

**Comment 1:** Controls the mode setting: REAL a + bi re^θi located on the mode screen.

**Comment 2:** Used by applications to provide easy bit flag implementation. Once an application completes, flag will most likely be changed by another application. It will not hold its state.

## OP1 through OP6 RAM Registers

This area of RAM is used extensively by the TI-83 Plus system routines for such things as:

- Executing floating-point math
- Passing arguments to and from system routines
- Extracting elements out of lists or matrices
- Executing the parser
- Formatting numbers for display

There are six OP registers allocated -- OP1, OP2, OP3, OP4, OP5, and OP6. Each of these labels are equated in the include file, TI83plus.inc.

Each of these OP registers is 11 bytes in length; they are allocated in contiguous RAM.

The size of these registers was determined by the size of the TI-83 Plus floating-point number format and by the maximum size (nine bytes) of a variable name. The 10th and 11th bytes in each register are used by the floating-point math routines for extra precision.

| Register | Size | Use |
| --- | --- | --- |
| OP1 | 11 bytes | General working register and primary floating-point input/output |
| OP2 | 11 bytes | Secondary working register |
| OP3 | 11 bytes | Additional working register |
| OP4 | 11 bytes | Additional working register |
| OP5 | 11 bytes | Additional working register |
| OP6 | 11 bytes | Additional working register |

Below are the Utility routines that manipulate the OP registers. See the System Routine Documentation for details.

OP1ToOP2                    OP2ToOP1  OP3ToOP1  OP4ToOP1  OP5ToOP1  OP6ToOP1
OP1ToOP3                    OP2ToOP3  OP3ToOP2  OP4ToOP2  OP5ToOP2  OP6ToOP2
OP1ToOP4                    OP2ToOP4  OP3ToOP4  OP4ToOP3  OP5ToOP3  OP6ToOP5
OP1ToOP5                    OP2ToOP5  OP3ToOP5  OP4ToOP5  OP5ToOP4
OP1ToOP6                    OP2ToOP6            OP4ToOP6  OP5ToOP6

Table 2.3: Transfer one OP register to another (11 byte operation)

OP1ExOP2 OP1ExOP3 OP1ExOP4 OP1ExOP5 OP1ExOP6
OP2ExOP4 OP2ExOP5 OP2ExOP6 OP5ExOP6

Table 2.4: Exchange one OP register with another (11 byte operation)

OP1Set0                 OP1Set4   OP2Set3     OP2Set8           OP3Set2
OP1Set1                 OP2Set0   OP2Set4     OP2SetA           OP4Set0

OP1Set2                 OP2Set1   OP2Set5     OP3Set0           OP4Set1

OP1Set3                 OP2Set2   OP2Set60    OP3Set1           OP5Set0
SetXXOP1                SetXXOP2
                                  SetXXXXOP2

Table 2.5: Load a floating-point value into an OP register (9 byte operation)

`CkInt`                   `CkOdd`     `CkOP1FPO` `CkOP1Pos`             `CkOP1Real`

`CkOP2FPO`                `CkOP2Pos`  `CkOP2Real`   `ClrOP1S`           `ClrOP2S`
`InvOP1S`                 `InvOP2S`   `CpOP1OP2`    `ConvOP1`

Table 2.6: Miscellaneous floating-point utility routines in OP registers

ZeroOP1                 ZeroOP2   ZeroOP3     ZeroOP

Table 2.7: Set an OP register to all zeros (11 byte operation)

The OP registers are also used as inputs and outputs for floating-point and complex number math. See Floating Point and Complex Math sections. 

## Safe RAM Locations for Application Use

If the amount of RAM an application needs is not too great, use safe pieces of RAM that exist in the System RAM area. These are chunks of RAM that are not used by system routines except under rare circumstances. They are, therefore, available as scratch RAM for the application.

| Location | Size | Notes |
| --- | --- | --- |
| `saveSScreen` | 768 bytes | Safe unless APD may occur |
| `statVars` | 531 bytes | Used for statistical results |
| `appBackUpScreen` | 768 bytes | Intended for applications and ASM |
| `tempSwapArea` | 323 bytes | Used during Flash ROM loading |

::: warning
The RAM is safe to use only until the application exits. Data in any of these areas of RAM may be destroyed between successive executions of an application. Therefore, any data that must remain between executions cannot be kept in these areas. This RAM is only for the variables that can be discarded when the application exits. 
:::

## System Variables Area

This area of system RAM consists of pre-allocated variables needed by much of the TI-83 Plus built-in functionality. Because they are floating-point numbers these variables are all nine bytes. Because these variables are always needed, the system always keeps them around and never changes their addresses.

There are two classes of system variables -- those that you can store to and recall from, and those that are referred to as output only variables because the system routines can store to them.

### System Variables that are Both Input and Output

In general, these values should only be changed by system routines that applications can call. Modifying these variables directly, rather than modifying them through the appropriate system routine, could corrupt the state of the system. Most of these system variables have restrictions on what values are valid to store to them. Using the system routine to store to them guarantees that the proper checks are made on the values being stored to them.

### System Variable Characteristics

- There are no Symbol Table entries for system variables.
- These variables can be changed by the user, but cannot be deleted or renamed. For example, you can change `Xmax`, but you cannot delete it.
- These variables are initialized to a predetermined value upon reset.
- These variables always reside in RAM. For example, it is not possible to archive `Xmin`.

### Storing and Recalling System Variable Values

Since system variables are located at a fixed location in RAM, an application can access the contents of a system variable directly. This method is safe only when recalling a single system variable.

There is also a system routine that copies the contents of a system variable to `OP1`; the value in the accumulator determines what system variable is recalled. See `SysTok` values in Table 2.8.

`RclSysTok` Copies the contents of a system variable to `OP1`.

`StoSysTok` Stores the contents of `OP1`, if valid, to a system variable.

::: info Note
An application should not modify the contents of a system variable directly; it should always use this system routine.
:::

The system variable stored to is determined by the value in the accumulator.

Example: If you want to store -3 in `Xmin`:

            B_CALL     OP1Set3       ; Reg OP1 = Floating point 3
            B_CALL     InvOP1S       ; Negate FP number in OP1, OP1 = -3
            LD         A,XMINt       ; ACC = Xmin variable token value
            B_CALL     StoSysTok     ; store OP1 to Xmin,

Example: If you want to recall the contents of `Xmin` to `OP1`:

            LD         A,XMINt
            B_CALL     RclSysTok     ; OP1 = contents of Xmin, -3

Table 2.8 lists each system variable, its RAM address equate, and the token values used to access them with the routines above.

| Variable Name | RAM Equate | SysTok Value |
| --- | --- | --- |
| Xscl | Xscl | XSCLt |
| Yscl | Yscl | YSCLt |
| Xmin | Xmin | XMINt |
| Xmax | Xmax | XMAXt |
| Ymin | Ymin | YMINt |
| Ymax | Ymax | YMAXt |
| tMin | TMin | TMINt |
| tMax | TMax | TMAXt |
| θmin | ThetaMin | THETMINt |
| θmax | ThetaMax | THETMAXt |
| PlotStart | PlotStart | PLOTSTARTt |
| nMin | NMin | NMINt |
| nMax | NMax | NMAXt |
| deltaTbl | TblStep | TBLSTEPt |
| Tstep | Tstep | TSTEPt |
| θstep | ThetaStep | THETSTEPt |
| deltaX | DeltaX | DELTAXt |
| deltaY | DeltaY | DELTAYt |
| XFact | Xfact | XFACTt |
| YFact | Yfact | YFACTt |
| Xres | XresO | XRESt |
| PlotStep | PlotStep | PLOTSTEPt |
| N (TVM) | fin_N | FINNt |
| I% | fin_I | FINIt |
| PV | fin_PV | FINPVt |
| PMT | fin_PMT | FINPMTt |
| FV | fin_FV | FINFVt |
| C/Y | fin_CY | FINCYt |
| P/Y | fin_PY | FINPYt |

### System Variables that Are Output Only

These are the statistical output variables. They are stored to after executing either the 1-varstat, 2-varstat, or a regression command. The TI-83 Plus system considers these variables invalid if no statistical command was executed; therefore, values are not stored to them.

Recall these values using the following system routine.

-|-
`Rcl_StatVar` | Recalls a statistical result into `OP1`, if statistics are valid. The accumulator contains a token value of the statistical variable to recall.

The token values are contained in the include file, TI83plus.inc.
