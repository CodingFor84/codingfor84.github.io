---
title: Run (Busy) Indicator
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "101-102"
printedPages: "91-92"
section: Run (Busy) Indicator
pageCoverage: "101 from heading Run (Busy) Indicator; 102 until heading APD (Automatic Power Down)"
flags:
  - "PDF 101 body starts at heading Run (Busy) Indicator; no Graphing leftover on this page"
  - "PDF 102 leftover APD (Automatic Power Down) omitted (heading at top of the page; no Run Indicator body on 102)"
  - "dump_table_grid found no boxed tables on 101-102 (header/footer rules only); RunIndicOff / RunIndicOn shipped as a headerless two-column Markdown table from the page picture"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "XML bold space between If the Pause indicator and is used is a Distiller artifact; not kept as bold"
  - "Example of common usage is black Arial bold body (size 17), not a teal heading; kept as a bold run-in"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
---

# Run (Busy) Indicator

The run indicator is used by the TI-83 Plus to indicate that the calculator is busy while computing. It is normally turned off while waiting for input from a user. When an application is first started, the run indicator will most likely be running.

Applications have the option of using the indicator or not.

The indicator is updated by the interrupt handler, so if it is to be used, interrupts need to be enabled.

|-|-|
| **`RunIndicOff`** | Disables the run indicator located in the upper right corner of the display. |
| **`RunIndicOn`** | Enables the run indicator located in the upper right corner of the display. |

There are two choices for the appearance of the run indicator:

- A short solid line that circles around from top to bottom — this is the default indicator.
- A long dashed line that circles around from top to bottom — this is the Pause indicator for the TI-83 Plus.

To use the Pause indicator, execute the following code before turning the run indicator on:

```asm
    LD      A,busyPause
    LD      (indicBusy),A
```

If the Pause indicator is used, an application needs to set the default indicator back:

```asm
    LD      A,busyNormal
    LD      (indicBusy),A
```

**Example of common usage:**

```asm
    EI
    B_CALL  RunIndicOn      ; indicator on
    B_CALL  GetKey          ; wait for a key
    B_CALL  RunIndicOff     ; indicator off
```
