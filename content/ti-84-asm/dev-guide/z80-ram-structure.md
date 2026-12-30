---
title: Z80 RAM Structure
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "15-17"
printedPages: "5-7"
section: Z80 RAM Structure
pageCoverage: "15 from heading Z80 RAM Structure; 16-17 full"
flags:
  - "Fig. 2.4 crop --bbox 100,318,380,385 includes the legend"
possibleTypos:
  - "never overlaps"
  - "Z80 Stack Pointers (SP) register"
  - "sufficient for applications needs"
---

# Z80 RAM Structure

The TI-83 Plus has 32K bytes of RAM. The system code partitions the RAM into a number of areas, which it uses to maintain different types of information. Applications that need RAM must reuse some of the RAM not currently in use by the system code. They must request an allocation from the system code User RAM area. Fig. 2.4 shows how RAM is partitioned.

::: info TI-84+ / TI-84+ SE note
Monochrome TI-84+ and TI-84+ SE calculators include 128 KB of physical RAM (8 × 16 KB pages) on earlier hardware revisions or 48 KB (3 × 16 KB pages) on later revisions. TI-OS still maps 32 KB into logical addresses `8000h`–`FFFFh` at any time using this same layout, leaving ~24 KB of User RAM.
:::

![Fig. 2.4: TI-83 Plus RAM Structure](images/fig-2-4-ti-83-plus-ram-structure.svg)

Fig. 2.4 shows the addresses of Z80 logical address space. RAM is always mapped into the 32K space beginning at logical address from `8000h` to `FFFFh`. The areas (System RAM and Hardware Stack) at each end of RAM are fixed size. All other areas are dynamic. The positions of the areas in RAM with respect to each other never changes and never overlaps; however, their sizes grow and shrink and boundaries move as the calculator operates. The area labeled Free RAM is a leftover area. As the other areas grow, they push into the Free RAM area making it smaller. As the other areas shrink, the Free RAM area gets larger.

Following is a brief overview of each of these areas in RAM.

## System RAM

This area contains system preallocated RAM structures.

- System Flags (Modes, Indicators)
- System Variables (for example, `Xmin`, `Ymin`…)
- `OP1` through `OP6` RAM Registers
- Memory Pointers
- Safe RAM Locations for Applications Use
- State Monitor Control RAM
- Graph Backup Screen — bit image
- Utility Backup Screens (two) — bit image
- Text Backup Screen

## User RAM

Variables created by the calculator user are stored in User RAM. Each variable stored in User RAM has a Symbol Table entry associated with it.

## Temporary RAM

This area is used during equation parsing and execution. It contains the data for the temporary variables that are created during parser execution. Some applications may need to perform *housekeeping* of this area if they invoke the equation parser and if temporary variables are returned as a result.

## Floating Point Stack

This area is used during equation parsing and execution. It provides temporary storage outside the User RAM area.

## Free RAM

This is the RAM that is currently not in use. The arrows in Fig. 2.4 show that the structures below and above Free RAM grow toward it.

::: info Note:
Applications should never use this area. Information about which RAM areas are available for applications will be provided, as well as how to create variables for long-term storage of data.
:::

## Operator Stack

This area of RAM is used by the system code for math expression evaluation and equation parsing (execution). No detailed description of this RAM area is provided since applications do not use the Operator Stack.

## Symbol Table

This area of RAM is used to keep track of all of the variables, resident in both RAM and Flash ROM. The names, data types, pointers to the data, and where the variables reside in RAM or in Flash ROM (archived) are stored in the Symbol Table.

## Hardware Stack

This is the area to which the Z80 Stack Pointers (`SP`) register points. This stack area is 400 bytes. The Hardware Stack starts at address `FFFFh` and it grows from high to low memory.

There are no safeguards against overflowing the stack and corrupting other RAM areas. The amount of space allocated for the stack should be sufficient for applications needs. Applications should avoid the use of recursive routines that can easily and quickly overflow the Hardware Stack. The Hardware Stack should not be used for saving large amounts of data. Using the Hardware Stack to save register values upon entry to routines should not cause problems.

None of the TI-83 Plus system routines use recursion that will overflow the Hardware Stack.
