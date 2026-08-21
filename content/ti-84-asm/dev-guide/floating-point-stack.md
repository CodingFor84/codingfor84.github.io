---
title: Floating Point Stack (FPS)
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "66-68"
printedPages: "56-58"
section: Floating Point Stack (FPS)
pageCoverage: "66 from heading Floating Point Stack (FPS); 67 full; 68 until heading FPS System Routines"
flags:
  - "PDF 66 starts at olive H3 Floating Point Stack (FPS); no Symbol Table leftover on this page"
  - "PDF 68 leftover FPS System Routines omitted (other file); that leftover will lower the check_extract word ratio"
  - "dump_table_grid on 66-68 found no boxed table (header/footer rules only; page 67 has a third horizontal rule under Address)"
  - "Fig. 2.7 is the pdfimages bitmap (570x413, SHA256 matches existing images/fig-2-7-ti-83-plus-system-ram.png). Caption is page text, not in the bitmap — kept as a markdown line. Not recropped"
  - "FPS/FPST/FPS1 expansions shipped as one headerless name|meaning table; first letters of each expansion are bold in the PDF"
  - "Address is Arial underlined (drawn rule). RAM dump is Arial, not Courier; shipped in a text fence so 9C00 / 9C09 / 9C12 line up. Proportional PDF spacing was not copied into monospace"
  - "Green italic General Use Rules is ### under ## Naming Convention (PDF H4 blue)"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped. XML double space after random data. collapsed to one"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
inTextPageRefs:
  - "See the section on Error Handlers later in Chapter 2."
possibleTypos:
  - "at anytime"
  - "These system errors can be avoided in the same manner as creating variables are"
  - "FPSBASE vs fpBase in the same example"
---

# Floating Point Stack (FPS)

The Floating Point Stack (`FPS`) is a TI-83 Plus system RAM structure that begins at the end of the variable data storage area and grows toward the Symbol Table storage area.

The stack grows and shrinks in size in multiples of nine bytes ONLY. This entry size is the size of a floating-point number.

This does not mean that only floating-point numbers may be pushed onto the stack. The content of the nine bytes, in most cases, can be random data. The only exception is when system routines are used to manipulate the Floating Point Stack expecting data type information to be stored in the entry to be placed on, removed from, copied to, or copied from the `FPS`.

Many of the TI-83 Plus system routines will use the `FPS` for argument passing and temporary storage during computations.

![Fig. 2.7: TI-83 Plus System RAM](images/fig-2-7-ti-83-plus-system-ram.png)

**Fig. 2.7:** TI-83 Plus System RAM {.caption}

## Naming Convention

The following abbreviations are used when dealing with the Floating Point Stack.

|-|-|
| **`FPS`** | **F**loating **P**oint **S**tack |
| **`FPST`** | **F**loating **P**oint **S**tack **T**op. This is the last nine bytes of the `FPS`. |
| **`FPS1`** | **F**loating **P**oint **S**tack minus **1** entry. This is the second to last nine bytes of the `FPS`. Each previous nine bytes would continue this scheme `FPS2`, `FPS3` ... `FPSn`. |

For example, assume the `FPS` is empty, (`FPS`) = (`FPSBASE`) and `OP1` = floating-point value 1, and `OP2` = floating-point value 2.

```asm
    B_CALL  PushRealO1      ; pushed 9 bytes of OP1 -> FPST
;
    B_CALL  PushRealO2      ; OP2 -> FPST, FPST -> FPS1
```

RAM would look similar to this depending on `fpBase` value.

```text
Address
(fpBase)------> 9C00  80h 10h 00 00 00 00 00 00 00  (1.00000000)  FPS1
                9C09  80h 20h 00 00 00 00 00 00 00  (2.00000000)  FPST
(FPS)---------> 9C12
```

### General Use Rules

The following are some general use rules when manipulating the `FPS`.

- The `FPS` can be used by applications at anytime.
- The only time that the `FPS` cannot be allocated or deallocated to is during a system edit input session.
- Any allocations (pushes) to the `FPS` are the responsibility of the routine that made the allocation. Some system routines will take arguments that have been put onto the `FPS` and will remove them.
- Not cleaning the `FPS` properly could cause system lockups during application execution or after the application is exited.
- If the system’s error context is invoked, (e.g., `ERR:DOMAIN`), the `FPS` will be reset.
- If an attempt is made to allocate space on the `FPS` with insufficient free RAM available, a system error is generated.

These system errors can be avoided in the same manner as creating variables are, with the use of an error handler invoked before the allocation is attempted. See the section on Error Handlers later in Chapter 2.
