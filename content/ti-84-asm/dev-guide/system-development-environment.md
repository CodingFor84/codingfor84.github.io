---
title: System Development Environment
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "21-22"
printedPages: "11-12"
section: System Development Environment
pageCoverage: "21 from heading System Development Environment; 22 until heading System RAM Areas"
flags:
  - "Combined PDF H3 System Development Environment with H4 System Routines and H4 RST Routines; next file starts at System RAM Areas"
---

# System Development Environment

All TI-83 Plus applications are developed in Z80 assembly language. Chapter 3 contains more specific information and examples. This section provides in-depth information about the use of System RAM, User RAM, Floating Point Stack, etc. (see Fig. 2.4).

## System Routines

Entry points for a set of TI-83 Plus system routines are provided in the TI-83 Plus System Routine Documentation (separate document). A list of entry point equated labels is provided in the file, `TI83plus.inc`. Later in this chapter, source code examples are included with detailed explanations of how to access system routines.

::: info TI-84+ / TI-84+ SE note
The TI-83 Plus stops at OS 1.19, while monochrome TI-84+ and TI-84+ SE models ship with OS 2.21–2.55MP. Those OS releases keep TI-83 Plus `B_CALL` compatibility while adding `OpenLib(` / `ExecLib`, MathPrint, and extra `B_CALL` routines for USB, the Real-Time Clock, MathPrint, and `SetExSpeed`.
:::

To access these system routines use the Z80 RST instruction. Two macro-instructions (macro) are provided for simplification. Each of these macros uses three bytes of code space.

If your assembler does not support macro calls, substitute:

```asm
    B_CALL  label
```

with

```asm
    RST     rBR_CALL
    DW      label
```

And:

```asm
    B_JUMP  label
```

with

```asm
    CALL    BRT_JUMP0
    DW      label
```

The following section is a detailed explanation of the various RAM areas shown in Fig. 2.4.

## RST Routines

The Z80 restart instruction, RST, can be used in place of `B_CALL` for some entry points. Using the RST instruction only takes one byte of ROM space as opposed to three bytes for a `B_CALL`. There are five routines set to use this method of access. These were chosen because of high-frequency use in the operating system.

- `RST rMov9ToOP1` used instead of `B_CALL Mov9ToOP1`
- `RST rFindSym` used instead of `B_CALL FindSym`
- `RST rPushRealO1` used instead of `B_CALL PushRealO1`
- `RST rOP1ToOP2` used instead of `B_CALL OP1ToOP2`
- `RST rFPAdd` used instead of `B_CALL FPAdd`

Details on these routines can be found in this chapter or in the System Routine Documentation.
