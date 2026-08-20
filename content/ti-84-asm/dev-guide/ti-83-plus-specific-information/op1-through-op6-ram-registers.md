---
title: OP1 through OP6 RAM Registers
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "27-28"
printedPages: "17-18"
section: OP1 through OP6 RAM Registers
pageCoverage: "27 from heading OP1 through OP6 RAM Registers; 28 until heading Safe RAM Locations for Application Use"
flags:
  - "Tables 2.2–2.7 are routine-name grids. dump_table_grid split names across cells; rebuilt from page pictures + layout"
  - "Markdown tables (not HTML) so VitePress renders backticks. Empty cells kept."
possibleTypos:
  - "Each of these labels are equated"
---

# OP1 through OP6 RAM Registers

This area of RAM is used extensively by the TI-83 Plus system routines for such things as:

- Executing floating-point math
- Passing arguments to and from system routines
- Extracting elements out of lists or matrices
- Executing the parser
- Formatting numbers for display

There are six OP registers allocated — `OP1`, `OP2`, `OP3`, `OP4`, `OP5`, and `OP6`. Each of these labels are equated in the include file, `TI83plus.inc`.

Each of these OP registers is 11 bytes in length; they are allocated in contiguous RAM.

|-|-|
| `OP1` | 11 bytes |
| `OP2` | 11 bytes |
| `OP3` | 11 bytes |
| `OP4` | 11 bytes |
| `OP5` | 11 bytes |
| `OP6` | 11 bytes |

**Table 2.2: OP Registers**

The size of these registers was determined by the size of the TI-83 Plus floating-point number format and by the maximum size (nine bytes) of a variable name. The 10th and 11th bytes in each register are used by the floating-point math routines for extra precision.

Below are the Utility routines that manipulate the OP registers. See the System Routine Documentation for details.

|-|-|-|-|-|-|
| `OP1ToOP2` | `OP2ToOP1` | `OP3ToOP1` | `OP4ToOP1` | `OP5ToOP1` | `OP6ToOP1` |
| `OP1ToOP3` | `OP2ToOP3` | `OP3ToOP2` | `OP4ToOP2` | `OP5ToOP2` | `OP6ToOP2` |
| `OP1ToOP4` | `OP2ToOP4` | `OP3ToOP4` | `OP4ToOP3` | `OP5ToOP3` | `OP6ToOP5` |
| `OP1ToOP5` | `OP2ToOP5` | `OP3ToOP5` | `OP4ToOP5` | `OP5ToOP4` |  |
| `OP1ToOP6` | `OP2ToOP6` |  | `OP4ToOP6` | `OP5ToOP6` |  |

**Table 2.3: Transfer one OP register to another (11 byte operation)**


|-|-|-|-|-|
| `OP1ExOP2` | `OP1ExOP3` | `OP1ExOP4` | `OP1ExOP5` | `OP1ExOP6` |
| `OP2ExOP4` | `OP2ExOP5` | `OP2ExOP6` | `OP5ExOP6` |  |

**Table 2.4: Exchange one OP register with another (11 byte operation)**


|-|-|-|-|-|
| `OP1Set0` | `OP1Set4` | `OP2Set3` | `OP2Set8` | `OP3Set2` |
| `OP1Set1` | `OP2Set0` | `OP2Set4` | `OP2SetA` | `OP4Set0` |
| `OP1Set2` | `OP2Set1` | `OP2Set5` | `OP3Set0` | `OP4Set1` |
| `OP1Set3` | `OP2Set2` | `OP2Set60` | `OP3Set1` | `OP5Set0` |
| `SetXXOP1` | `SetXXOP2` | `SetXXXXOP2` |  |  |

**Table 2.5: Load a floating-point value into an OP register (9 byte operation)**


|-|-|-|-|-|
| `CkInt` | `CkOdd` | `CkOP1FPO` | `CkOP1Pos` | `CkOP1Real` |
| `CkOP2FPO` | `CkOP2Pos` | `CkOP2Real` | `ClrOP1S` | `ClrOP2S` |
| `InvOP1S` | `InvOP2S` | `CpOP1OP2` | `ConvOP1` |  |

**Table 2.6: Miscellaneous floating-point utility routines in OP registers**


|-|-|-|-|
| `ZeroOP1` | `ZeroOP2` | `ZeroOP3` | `ZeroOP` |

**Table 2.7: Set an OP register to all zeros (11 byte operation)**

The OP registers are also used as inputs and outputs for floating-point and complex number math. See Floating Point and Complex Math sections.
