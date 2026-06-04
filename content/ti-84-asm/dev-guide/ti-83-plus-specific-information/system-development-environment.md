---
title: System Development Environment
chapterNumber: 2
sourcePages: "11-19"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# System Development Environment

## Overview

All TI-83 Plus applications are developed in Z80 assembly language. Chapter 3 contains more specific information and examples. This section provides in-depth information about the use of System RAM, User RAM, Floating Point Stack, etc. (see Fig. 2.4).

## System Routines

Entry points for a set of TI-83 Plus system routines are provided in the TI-83 Plus System Routine Documentation (separate document). A list of entry point equated labels is provided in the file, TI83plus.inc. Later in this chapter, source code examples are included with detailed explanations of how to access system routines.

To access these system routines use the Z80 RST instruction. Two macro-instructions (macro) are provided for simplification. Each of these macros uses three bytes of code space.

```asm
B_CALL  label

; expands conceptually to:
RST     rBR_CALL
DW      label
```

```asm
B_JUMP  label

; expands conceptually to:
CALL    BRT_JUMP0
DW      label
```

## RST Routines

The Z80 restart instruction, RST, can be used in place of B_CALL for some entry points. Using the RST instruction only takes one byte of ROM space as opposed to three bytes for a B_CALL. There are five routines set to use this method of access. These were chosen because of high-frequency use in the operating system.

- `RST  rMov9ToOP1`            used instead of  `B_CALL`           `Mov9ToOP1`
- `RST  rFindSym`              used instead of  `B_CALL`           `FindSym`
- `RST  rPushRealO1`           used instead of  `B_CALL`           `PushRealO1`
- `RST  rOP1ToOP2`             used instead of  `B_CALL`           `OP1ToOP2`
- `RST  rFPAdd`                used instead of  `B_CALL`           `FPAdd`

Details on these routines can be found in this chapter or in the System Routine Documentation.

## System RAM Areas

The details about system RAM follow.

### OP1 through OP6 RAM Registers

This area of RAM is used extensively by the TI-83 Plus system routines for such things as:

- Executing floating-point math
- Passing arguments to and from system routines
- Extracting elements out of lists or matrices
- Executing the parser
- Formatting numbers for display

There are six OP registers allocated -- OP1, OP2, OP3, OP4, OP5, and OP6. Each of these labels are equated in the include file, TI83plus.inc.

Each of these OP registers is 11 bytes in length; they are allocated in contiguous RAM.

### Safe RAM Locations for Application Use

If the amount of RAM an application needs is not too great, use safe pieces of RAM that exist in the System RAM area. These are chunks of RAM that are not used by system routines except under rare circumstances. They are, therefore, available as scratch RAM for the application.

saveSScreen             This is 768 bytes used by the system code only if the calculator automatically powers down (APD). This RAM is safe to use as long as an APD cannot occur. See the Keyboard and Automatic Power Down (APD) sections.

**Note:** the detailed flag tables and register tables from the source are kept in later pages so they can be reviewed as a single block instead of being split awkwardly by the source page breaks.
