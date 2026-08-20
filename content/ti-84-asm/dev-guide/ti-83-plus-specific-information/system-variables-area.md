---
title: System Variables Area
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "29-32"
printedPages: "19-22"
section: System Variables Area
pageCoverage: "29 from heading System Variables Area; 30-31 full; 32 until heading User RAM"
flags:
  - "dump_table_grid on PDF 31 merges Variable Name / RAM Equate / SysTok into the middle cell on most rows (θ rows put the name in column 0). Table 2.8 rebuilt from page pictures + layout"
  - "Green subheads are H2; purple underlined System Variable Characteristics is H3"
possibleTypos:
  - "store OP1 to Xmin,"
---

# System Variables Area

This area of system RAM consists of preallocated variables needed by much of the TI-83 Plus built-in functionality. Because they are floating-point numbers these variables are all nine bytes. Because these variables are always needed, the system always keeps them around and never changes their addresses.

There are two classes of system variables — those that you can store to and recall from, and those that are referred to as output only variables because the system routines can store to them.

## System Variables that are Both Input and Output

In general, these values should only be changed by system routines that applications can call. Modifying these variables directly, rather than modifying them through the appropriate system routine, could corrupt the state of the system. Most of these system variables have restrictions on what values are valid to store to them. Using the system routine to store to them guarantees that the proper checks are made on the values being stored to them.

### System Variable Characteristics

- There are no Symbol Table entries for system variables.
- These variables can be changed by the user, but cannot be deleted or renamed. For example, you can change `Xmax`, but you cannot delete it.
- These variables are initialized to a predetermined value upon reset.
- These variables always reside in RAM. For example, it is not possible to archive `Xmin`.

## Storing and Recalling System Variable Values

Since system variables are located at a fixed location in RAM, an application can access the contents of a system variable directly. This method is safe only when recalling a single system variable.

There is also a system routine that copies the contents of a system variable to `OP1`; the value in the accumulator determines what system variable is recalled. See **SysTok** values in Table 2.8.

|-|-|
| **`RclSysTok`** | Copies the contents of a system variable to `OP1`. |


|-|-|
| **`StoSysTok`** | Stores the contents of `OP1`, if valid, to a system variable. |

::: info Note:
An application should not modify the contents of a system variable directly; it should always use this system routine.
:::

The system variable stored to is determined by the value in the accumulator.

**Example:** If you want to store -3 in `Xmin`:

```asm
    B_CALL  OP1Set3             ; Reg OP1 = Floating point 3
    B_CALL  InvOP1S             ; Negate FP number in OP1, OP1 = -3
    LD      A,XMINt             ; ACC = Xmin variable token value
    B_CALL  StoSysTok           ; store OP1 to Xmin,
```

**Example:** If you want to recall the contents of `Xmin` to `OP1`:

```asm
    LD      A,XMINt
    B_CALL  RclSysTok           ; OP1 = contents of Xmin, -3
```

Table 2.8 lists each system variable, its RAM address equate, and the token values used to access them with the routines above.

| Variable Name | RAM Equate | SysTok Value |
| --- | --- | --- |
| `Xscl` | `Xscl` | `XSCLt` |
| `Yscl` | `Yscl` | `YSCLt` |
| `Xmin` | `Xmin` | `XMINt` |
| `Xmax` | `Xmax` | `XMAXt` |
| `Ymin` | `Ymin` | `YMINt` |
| `Ymax` | `Ymax` | `YMAXt` |
| `tMin` | `TMin` | `TMINt` |
| `tMax` | `TMax` | `TMAXt` |
| `θmin` | `ThetaMin` | `THETMINt` |
| `θmax` | `ThetaMax` | `THETMAXt` |
| `PlotStart` | `PlotStart` | `PLOTSTARTt` |
| `nMin` | `NMin` | `NMINt` |
| `nMax` | `NMax` | `NMAXt` |
| `deltaTbl` | `TblStep` | `TBLSTEPt` |
| `Tstep` | `Tstep` | `TSTEPt` |
| `θstep` | `ThetaStep` | `THETSTEPt` |
| `deltaX` | `DeltaX` | `DELTAXt` |
| `deltaY` | `DeltaY` | `DELTAYt` |
| `XFact` | `Xfact` | `XFACTt` |
| `YFact` | `Yfact` | `YFACTt` |
| `Xres` | `XresO` | `XRESt` |
| `PlotStep` | `PlotStep` | `PLOTSTEPt` |
| `N (TVM)` | `fin_N` | `FINNt` |
| `I%` | `fin_I` | `FINIt` |
| `PV` | `fin_PV` | `FINPVt` |
| `PMT` | `fin_PMT` | `FINPMTt` |
| `FV` | `fin_FV` | `FINFVt` |
| `C/Y` | `fin_CY` | `FINCYt` |
| `P/Y` | `fin_PY` | `FINPYt` |

**Table 2.8: Variable Name, RAM Equate, and SysTok Value**

## System Variables that Are Output Only

These are the statistical output variables. They are stored to after executing either the 1-varstat, 2-varstat, or a regression command. The TI-83 Plus system considers these variables invalid if no statistical command was executed; therefore, values are not stored to them.

Recall these values using the following system routine.

|-|-|
| **`Rcl_StatVar`** | Recalls a statistical result into `OP1`, if statistics are valid. The accumulator contains a token value of the statistical variable to recall. |

The token values are contained in the include file, `TI83plus.inc`.
