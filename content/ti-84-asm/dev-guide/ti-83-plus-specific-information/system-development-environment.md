---
title: System Development Environment
chapterNumber: 2
sourcePages: "11-12"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# System Development Environment

All TI-83 Plus applications are developed in Z80 assembly language. Chapter 3 contains more specific information and examples. This section provides in-depth information about the use of System RAM, User RAM, Floating Point Stack, etc. (see Fig. 2.4).

## System Routines

Entry points for a set of TI-83 Plus system routines are provided in the TI-83 Plus System Routine Documentation (separate document). A list of entry point equated labels is provided in the file, TI83plus.inc. Later in this chapter, source code examples are included with detailed explanations of how to access system routines.

To access these system routines use the Z80 RST instruction. Two macro-instructions (macro) are provided for simplification. Each of these macros uses three bytes of code space.

If your assembler does not support macro calls, substitute:

```asm
B_CALL  label
```
with:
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

## RST Routines

The Z80 restart instruction, RST, can be used in place of B_CALL for some entry points. Using the RST instruction only takes one byte of ROM space as opposed to three bytes for a B_CALL. There are five routines set to use this method of access. These were chosen because of high-frequency use in the operating system.

- `RST  rMov9ToOP1`            used instead of  `B_CALL Mov9ToOP1`
- `RST  rFindSym`              used instead of  `B_CALL FindSym`
- `RST  rPushRealO1`           used instead of  `B_CALL PushRealO1`
- `RST  rOP1ToOP2`             used instead of  `B_CALL OP1ToOP2`
- `RST  rFPAdd`                used instead of  `B_CALL FPAdd`

Details on these routines can be found in this chapter or in the System Routine Documentation.

## System RAM Areas

The details about system RAM follow. See the "System RAM and System Variables" page for System Flags (Table 2.1), the OP registers, and safe RAM locations for applications.
