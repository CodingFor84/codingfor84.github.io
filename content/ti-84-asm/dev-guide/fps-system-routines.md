---
title: FPS System Routines
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "68-73"
printedPages: "58-63"
section: FPS System Routines
pageCoverage: "68 from heading FPS System Routines; 69-72 full; 73 until heading Drivers Layer"
flags:
  - "PDF 68 body starts at FPS System Routines; no Naming Convention leftover on this page"
  - "PDF 73 leftover Drivers Layer and Keyboard omitted"
  - "dump_table_grid found no boxed tables on 68-73 (header/footer rules only); hanging name|meaning lists rebuilt from page PNGs + XML"
  - "Routine tables grouped by visual clusters under each bullet (PushReal family, PushMCplx, PushOP, AllocFPS, PopReal family, PopMCplxO1, PopOP, DeallocFPS, then CpyToStack/CpyStack wrappers plus CpyTo*/CpyO*n*/CpyTo*n* families)"
  - "CpyTo1FPST–CpyTo1FPS11 joined across PDF 71-72 as one table"
  - "Green italic class heads (FPS Allocation Routines, FPS Deallocation Routines, Copy Data To and From Existing FPS Entries) shipped as H2 under H1 FPS System Routines"
  - "CpyToStack / CpyStack comment columns taken from XML left 189/278/294/359; opcodes at 4 spaces (PDF gutter is wider). Second listing pdftotext dropped a space on the byte-entry line; XML left matches the first listing"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped (headers/footers)"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
possibleTypos:
  - "Removes nine bytes from FPS then copies to OP6"
  - "the CopyToFPS routines"
  - "Otherwise pops nine bytes FPST"
  - "from a FPS entry"
  - "routine in your APP/ASM: vs APP/ASM."
---

# FPS System Routines

The OP registers are used extensively by the system’s FPS routines for input and output.

## FPS Allocation Routines

These routines are separated by either the size of the allocation or by a Data Type of a value, Real/Complex.

- Pushes nine bytes onto the FPS. For these routines, the word Real implies nine bytes.

  |-|-|
  | **`PushReal`** | Pushes nine bytes pointed to by `HL` onto the FPS. |
  | **`PushRealO1`** | Allocates nine bytes on FPS then `OP1` is copied to `FPST`. |
  | **`PushRealO2`** | Allocates nine bytes on FPS then `OP2` is copied to `FPST`. |
  | **`PushRealO3`** | Allocates nine bytes on FPS then `OP3` is copied to `FPST`. |
  | **`PushRealO4`** | Allocates nine bytes on FPS then `OP4` is copied to `FPST`. |
  | **`PushRealO5`** | Allocates nine bytes on FPS then `OP5` is copied to `FPST`. |
  | **`PushRealO6`** | Allocates nine bytes on FPS then `OP6` is copied to `FPST`. |

- Pushes a complex number from two consecutive OP registers onto the FPS.

  For these routines, the REAL part of the complex number is in the OP register specified and the IMAGINARY part is in the following OP register. Only nine bytes of each of the registers are pushed onto the FPS.

  |-|-|
  | **`PushMCplxO1`** | Pushes `OP1` onto FPS then pushes `OP2` onto FPS. `FPS1` = `OP1`, `FPST` = `OP2`. |
  | **`PushMCplxO3`** | Pushes `OP3` onto FPS then pushes `OP4` onto FPS. `FPS1` = `OP3`, `FPST` = `OP4`. |

- Checks the data type of a value in an OP register for either Real or Cplx, and pushes the value onto the FPS.

  These routines check the specified OP register’s data type byte, and if `CplxObj`, then pushes a complex number from the OP registers in the same way as the **`PushMCplx`** routines above. Otherwise, pushes nine bytes from the register specified onto the FPS.

  |-|-|
  | **`PushOP1`** | Pushes `OP1` or `OP1`/`OP2`, checks `OP1` = `CplxObj`. |
  | **`PushOP3`** | Pushes `OP3` or `OP3`/`OP4`, checks `OP3` = `CplxObj`. |
  | **`PushOP5`** | Pushes `OP5` or `OP5`/`OP6`, checks `OP5` = `CplxObj`. |

- Block allocates space on the FPS with no data transfer. This is done to preallocate space needed on the FPS in one step. To set the values, the **`CopyToFPS`** routines need to be used. They are described later in this section.

  |-|-|
  | **`AllocFPS`** | Allocates `HL` number of nine-byte entries. |
  | **`AllocFPS1`** | Allocates `HL` number of bytes, which must be a multiple of nine. |

## FPS Deallocation Routines

- Pops nine bytes off of the FPS. For these routines, the word Real implies nine bytes.

  |-|-|
  | **`PopReal`** | Removes nine bytes off of the FPS and writes to RAM pointed to by `DE`. |
  | **`PopRealO1`** | Removes nine bytes from FPS then copies to `OP1`. |
  | **`PopRealO2`** | Removes nine bytes from FPS then copies to `OP2`. |
  | **`PopRealO3`** | Removes nine bytes from FPS then copies to `OP3`. |
  | **`PopRealO4`** | Removes nine bytes from FPS then copies to `OP4`. |
  | **`PopRealO5`** | Removes nine bytes from FPS then copies to `OP5`. |
  | **`PopRealO6`** | Removes nine bytes from FPS then copies to `OP6` |

- Pops a complex number, or two nine-byte entries, off of the FPS into two consecutive OP registers.

  For this routine, the first nine-bytes removed from the FPS are written to the OP register following the one specified, and the preceding nine bytes are written to the OP register.

  |-|-|
  | **`PopMCplxO1`** | Removes nine bytes from FPS then copies to `OP2` and removes next nine bytes from FPS then copies to `OP1`. |

- Checks the data type of a value in `FPST` for either Real or Cplx, and pops the value into one or two OP registers.

  These routines check `FPST` entry’s data type byte, and if `CplxObj`, then pops `FPST` and `FPS1` entries into the specified OP registers. Otherwise pops nine bytes `FPST` into the specified OP register.

  |-|-|
  | **`PopOP1`** | Removes nine or 18 bytes from the FPS placing them into `OP1`/`OP2`. |
  | **`PopOP3`** | Removes nine or 18 bytes from the FPS placing them into `OP3`/`OP4`. |
  | **`PopOP5`** | Removes nine or 18 bytes from the FPS placing them into `OP5`/`OP6`. |

- Block deallocates entries from FPS with no data transfer.

  These routines remove entries starting at `FPST` by modifying the value of the pointer `FPS`.

  |-|-|
  | **`DeallocFPS`** | Removes `HL` number of nine byte entries from the FPS. |
  | **`DeallocFPS1`** | Removes `DE` number of bytes from the FPS, this must be a multiple of nine. |

## Copy Data To and From Existing FPS Entries

- Accesses entries on the FPS by using the RAM pointers `FPS` and `FPSBASE`, which define the boundaries of the FPS.
- Copies nine bytes from RAM to an FPS entry.

  |-|-|
  | **`CpyToStack`** | If this routine is to be used, it is recommended that you create this routine in your APP/ASM: |

  ```asm
  ;
  ; input: C = offset from (FPS) to start of 9
  ;          byte entry to write to. max = 252
  ;
  ;            ex: C = 9 -> FPST
  ;                    18 -> FPS1
  ;
  ;          DE = pointer to 9 bytes of RAM to copy to FPS
  ;
  ;
  CpyToFPS:
      LD      HL,(FPS)
      B_CALL  CpyToStack
  ```

  |-|-|
  | **`CpyToFPST`** | Copies nine bytes at `DE` to `FPST`. |
  | **`CpyToFPS1`** | Copies nine bytes at `DE` to `FPS1`. |
  | **`CpyToFPS2`** | Copies nine bytes at `DE` to `FPS2`. |
  | **`CpyToFPS3`** | Copies nine bytes at `DE` to `FPS3`. |


  |-|-|
  | **`CpyO1ToFPST`** | Copies nine bytes in `OP1` to `FPST`. |
  | **`CpyO1ToFPS1`** | Copies nine bytes in `OP1` to `FPS1`. |
  | **`CpyO1ToFPS2`** | Copies nine bytes in `OP1` to `FPS2`. |
  | **`CpyO1ToFPS3`** | Copies nine bytes in `OP1` to `FPS3`. |
  | **`CpyO1ToFPS4`** | Copies nine bytes in `OP1` to `FPS4`. |
  | **`CpyO1ToFPS5`** | Copies nine bytes in `OP1` to `FPS5`. |
  | **`CpyO1ToFPS6`** | Copies nine bytes in `OP1` to `FPS6`. |
  | **`CpyO1ToFPS7`** | Copies nine bytes in `OP1` to `FPS7`. |


  |-|-|
  | **`CpyO2ToFPST`** | Copies nine bytes in `OP2` to `FPST`. |
  | **`CpyO2ToFPS1`** | Copies nine bytes in `OP2` to `FPS1`. |
  | **`CpyO2ToFPS2`** | Copies nine bytes in `OP2` to `FPS2`. |
  | **`CpyO2ToFPS3`** | Copies nine bytes in `OP2` to `FPS3`. |
  | **`CpyO2ToFPS4`** | Copies nine bytes in `OP2` to `FPS4`. |


  |-|-|
  | **`CpyO3ToFPST`** | Copies nine bytes in `OP3` to `FPST`. |
  | **`CpyO3ToFPS1`** | Copies nine bytes in `OP3` to `FPS1`. |
  | **`CpyO3ToFPS2`** | Copies nine bytes in `OP3` to `FPS2`. |
  | **`CpyO3ToFPS3`** | Copies nine bytes in `OP3` to `FPS3`. |


  |-|-|
  | **`CpyO5ToFPS1`** | Copies nine bytes in `OP5` to `FPS1`. |
  | **`CpyO5ToFPS3`** | Copies nine bytes in `OP5` to `FPS3`. |


  |-|-|
  | **`CpyO6ToFPST`** | Copies nine bytes in `OP6` to `FPST`. |
  | **`CpyO6ToFPS2`** | Copies nine bytes in `OP6` to `FPS2`. |

- Copies nine bytes from a FPS entry to RAM.

  |-|-|
  | **`CpyStack`** | If this routine is to be used, it is recommended that you create this routine in your APP/ASM. |

  ```asm
  ;
  ; input: C = offset from (FPS) to start of 9
  ;          byte entry to copy. max = 252
  ;
  ;            ex: C = 9 -> FPST
  ;                    18 -> FPS1
  ;
  ;          DE = pointer to 9 bytes of RAM to copy to
  ;
  ;
  CpyfrFPS:
      LD      HL,(FPS)
      B_CALL  CpyStack
  ```

  |-|-|
  | **`CpyFPST`** | Copies nine bytes from `FPST` to `DE`. |
  | **`CpyFPS1`** | Copies nine bytes from `FPS1` to `DE`. |
  | **`CpyFPS2`** | Copies nine bytes from `FPS2` to `DE`. |
  | **`CpyFPS3`** | Copies nine bytes from `FPS3` to `DE`. |


  |-|-|
  | **`CpyTo1FPST`** | Copies `FPST` to `OP1`. |
  | **`CpyTo1FPS1`** | Copies `FPS1` to `OP1`. |
  | **`CpyTo1FPS2`** | Copies `FPS2` to `OP1`. |
  | **`CpyTo1FPS3`** | Copies `FPS3` to `OP1`. |
  | **`CpyTo1FPS4`** | Copies `FPS4` to `OP1`. |
  | **`CpyTo1FPS5`** | Copies `FPS5` to `OP1`. |
  | **`CpyTo1FPS6`** | Copies `FPS6` to `OP1`. |
  | **`CpyTo1FPS7`** | Copies `FPS7` to `OP1`. |
  | **`CpyTo1FPS8`** | Copies `FPS8` to `OP1`. |
  | **`CpyTo1FPS9`** | Copies `FPS9` to `OP1`. |
  | **`CpyTo1FPS10`** | Copies `FPS10` to `OP1`. |
  | **`CpyTo1FPS11`** | Copies `FPS11` to `OP1`. |


  |-|-|
  | **`CpyTo2FPST`** | Copies `FPST` to `OP2`. |
  | **`CpyTo2FPS1`** | Copies `FPS1` to `OP2`. |
  | **`CpyTo2FPS2`** | Copies `FPS2` to `OP2`. |
  | **`CpyTo2FPS3`** | Copies `FPS3` to `OP2`. |
  | **`CpyTo2FPS4`** | Copies `FPS4` to `OP2`. |
  | **`CpyTo2FPS5`** | Copies `FPS5` to `OP2`. |
  | **`CpyTo2FPS6`** | Copies `FPS6` to `OP2`. |
  | **`CpyTo2FPS7`** | Copies `FPS7` to `OP2`. |
  | **`CpyTo2FPS8`** | Copies `FPS8` to `OP2`. |


  |-|-|
  | **`CpyTo3FPST`** | Copies `FPST` to `OP3`. |
  | **`CpyTo3FPS1`** | Copies `FPS1` to `OP3`. |
  | **`CpyTo3FPS2`** | Copies `FPS2` to `OP3`. |


  |-|-|
  | **`CpyTo4FPST`** | Copies `FPST` to `OP4`. |


  |-|-|
  | **`CpyTo5FPST`** | Copies `FPST` to `OP5`. |


  |-|-|
  | **`CpyTo6FPST`** | Copies `FPST` to `OP6`. |
  | **`CpyTo6FPS2`** | Copies `FPS2` to `OP6`. |
  | **`CpyTo6FPS3`** | Copies `FPS3` to `OP6`. |
