---
title: Floating Point Stack (FPS)
chapterNumber: 2
sourcePages: "57-64"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Floating Point Stack (FPS)

The Floating Point Stack (FPS) is a TI-83 Plus system RAM structure that begins at the end of the variable data storage area and grows toward the Symbol Table storage area. The stack grows and shrinks in size in multiples of nine bytes ONLY. This entry size is the size of a floating-point number.

This does not mean that only floating-point numbers may be pushed onto the stack. The content of the nine bytes, in most cases, can be random data. The only exception is when system routines are used to manipulate the Floating Point Stack expecting data type information to be stored in the entry to be placed on, removed from, copied to, or copied from the FPS.

Many of the TI-83 Plus system routines will use the FPS for argument passing and temporary storage during computations.

![Fig. 2.7: Floating Point Stack Structure](../images/fig-2-7-fps.png)  <!-- render page ~66-67 and crop as needed -->

## Naming Convention

The following abbreviations are used when dealing with the Floating Point Stack.

- FPS = Floating Point Stack
- FPST = Floating Point Stack Top. This is the last nine bytes of the FPS.
- FPS1 = Floating Point Stack minus 1 entry. This is the second to last nine bytes of the FPS. Each previous nine bytes would continue this scheme FPS2, FPS3 ... FPSn.

For example, assume the FPS is empty, (FPS) = (FPSBASE) and OP1 = floating-point value 1, and OP2 = floating-point value 2.

```asm
B_CALL     PushRealO1    ; pushed 9 bytes of OP1 -> FPST
;
B_CALL     PushRealO2    ; OP2 -> FPST, FPST -> FPS1
```

RAM would look similar to this depending on fpBase value.

```
         Address
         (fpBase)-----> 9C00 80h 10h 00 00 00 00 00 00 00 (1.00000000) FPS1
                              9C09 80h 20h 00 00 00 00 00 00 00 (2.00000000) FPST
         (FPS)---------> 9C12
```

## General Use Rules

The following are some general use rules when manipulating the FPS.

- The FPS can be used by applications at anytime.
- The only time that the FPS cannot be allocated or deallocated to is during a system edit input session.
- Any allocations (pushes) to the FPS are the responsibility of the routine that made the allocation. Some system routines will take arguments that have been put onto the FPS and will remove them.
- Not cleaning the FPS properly could cause system lockups during application execution or after the application is exited.
- If the system’s error context is invoked, (e.g., ERR:DOMAIN), the FPS will be reset.
- If an attempt is made to allocate space on the FPS with insufficient free RAM available, a system error is generated.

These system errors can be avoided in the same manner as creating variables are, with the use of an error handler invoked before the allocation is attempted. See the section on Error Handlers later in Chapter 2.

## FPS System Routines

The OP registers are used extensively by the system’s FPS routines for input and output.

### FPS Allocation Routines

These routines are separated by either the size of the allocation or by a Data Type of a value, Real/Complex.

- Pushes nine bytes onto the FPS. For these routines, the word Real implies nine bytes.

  PushReal         Pushes nine bytes pointed to by HL onto the FPS.
  PushRealO1       Allocates nine bytes on FPS then OP1 is copied to FPST.
  PushRealO2       Allocates nine bytes on FPS then OP2 is copied to FPST.
  PushRealO3       Allocates nine bytes on FPS then OP3 is copied to FPST.
  PushRealO4       Allocates nine bytes on FPS then OP4 is copied to FPST.
  PushRealO5       Allocates nine bytes on FPS then OP5 is copied to FPST.
  PushRealO6       Allocates nine bytes on FPS then OP6 is copied to FPST.

- Pushes a complex number from two consecutive OP registers onto the FPS. For these routines, the REAL part of the complex number is in the OP register specified and the IMAGINARY part is in the following OP register. Only nine bytes of each of the registers are pushed onto the FPS.

  PushMCplxO1      Pushes OP1 onto FPS then pushes OP2 onto FPS. FPS1 = OP1, FPST = OP2.
  PushMCplxO3      Pushes OP3 onto FPS then pushes OP4 onto FPS. FPS1 = OP3, FPST = OP4.

- Checks the data type of a value in an OP register for either Real or Cplx, and pushes the value onto the FPS. These routines check the specified OP register’s data type byte, and if CplxObj, then pushes a complex number from the OP registers in the same way as the PushMCplx routines above. Otherwise, pushes nine bytes from the register specified onto the FPS.

  PushOP1          Pushes OP1 or OP1/OP2, checks OP1 = CplxObj.
  PushOP3          Pushes OP3 or OP3/OP4, checks OP3 = CplxObj.
  PushOP5          Pushes OP5 or OP5/OP6, checks OP5 = CplxObj.

- Block allocates space on the FPS with no data transfer. This is done to preallocate space needed on the FPS in one step. To set the values, the CopyToFPS routines need to be used (described later).

  AllocFPS          Allocates HL number of nine-byte entries.
  AllocFPS1         Allocates HL number of bytes, which must be a multiple of nine.

### FPS Deallocation Routines

- Pops nine bytes off of the FPS. For these routines, the word Real implies nine bytes.

  PopReal           Removes nine bytes off of the FPS and writes to RAM pointed to by DE.
  PopRealO1         Removes nine bytes from FPS then copies to OP1.
  PopRealO2         Removes nine bytes from FPS then copies to OP2.
  PopRealO3         Removes nine bytes from FPS then copies to OP3.
  PopRealO4         Removes nine bytes from FPS then copies to OP4.
  PopRealO5         Removes nine bytes from FPS then copies to OP5.
  PopRealO6         Removes nine bytes from FPS then copies to OP6.

- Pops a complex number, or two nine-byte entries, off of the FPS into two consecutive OP registers. For this routine, the first nine-bytes removed from the FPS are written to the OP register following the one specified, and the preceding nine bytes are written to the OP register.

  PopMCplxO1        Removes nine bytes from FPS then copies to OP2 and removes next nine bytes from FPS then copies to OP1.

- Checks the data type of a value in FPST for either Real or Cplx, and pops the value into one or two OP registers. These routines check FPST entry’s data type byte, and if CplxObj, then pops FPST and FPS1 entries into the specified OP registers. Otherwise pops nine bytes FPST into the specified OP register.

  PopOP1          Removes nine or 18 bytes from the FPS placing them into OP1/OP2.
  PopOP3          Removes nine or 18 bytes from the FPS placing them into OP3/OP4.
  PopOP5          Removes nine or 18 bytes from the FPS placing them into OP5/OP6.

- Block deallocates entries from FPS with no data transfer. These routines remove entries starting at FPST by modifying the value of the pointer FPS.

  DeallocFPS       Removes HL number of nine byte entries from the FPS.
  DeallocFPS1      Removes DE number of bytes from the FPS, this must be a multiple of nine.

### Copy Data To and From Existing FPS Entries

- Accesses entries on the FPS by using the RAM pointers FPS and FPSBASE, which define the boundaries of the FPS.

- Copies nine bytes from RAM to an FPS entry.

  If the following routine is to be used, it is recommended that you create this routine in your APP/ASM:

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
               LD          HL,(FPS)
               B_CALL      CpyToStack
  ```

  CpyToFPST          Copies nine bytes at DE to FPST.
  CpyToFPS1          Copies nine bytes at DE to FPS1.
  CpyToFPS2          Copies nine bytes at DE to FPS2.
  CpyToFPS3          Copies nine bytes at DE to FPS3.

  CpyO1ToFPST        Copies nine bytes in OP1 to FPST.
  CpyO1ToFPS1        Copies nine bytes in OP1 to FPS1.
  CpyO1ToFPS2        Copies nine bytes in OP1 to FPS2.
  CpyO1ToFPS3        Copies nine bytes in OP1 to FPS3.
  CpyO1ToFPS4        Copies nine bytes in OP1 to FPS4.
  CpyO1ToFPS5        Copies nine bytes in OP1 to FPS5.
  CpyO1ToFPS6        Copies nine bytes in OP1 to FPS6.
  CpyO1ToFPS7        Copies nine bytes in OP1 to FPS7.

  CpyO2ToFPST       Copies nine bytes in OP2 to FPST.
  CpyO2ToFPS1       Copies nine bytes in OP2 to FPS1.
  CpyO2ToFPS2       Copies nine bytes in OP2 to FPS2.
  CpyO2ToFPS3       Copies nine bytes in OP2 to FPS3.
  CpyO2ToFPS4       Copies nine bytes in OP2 to FPS4.

  CpyO3ToFPST       Copies nine bytes in OP3 to FPST.
  CpyO3ToFPS1       Copies nine bytes in OP3 to FPS1.
  CpyO3ToFPS2       Copies nine bytes in OP3 to FPS2.
  CpyO3ToFPS3       Copies nine bytes in OP3 to FPS3.

  CpyO5ToFPS1       Copies nine bytes in OP5 to FPS1.
  CpyO5ToFPS3       Copies nine bytes in OP5 to FPS3.

  CpyO6ToFPST       Copies nine bytes in OP6 to FPST.
  CpyO6ToFPS2       Copies nine bytes in OP6 to FPS2.

- Copies nine bytes from a FPS entry to RAM.

  If the following routine is to be used, it is recommended that you create this routine in your APP/ASM:

  ```asm
  ;
  ; input: C = offset from (FPS) to start of 9
  ;         byte entry to copy. max = 252
  ;
  ;           ex: C = 9 -> FPST
  ;                   18 -> FPS1
  ;
  ;         DE = pointer to 9 bytes of RAM to copy to
  ;
  ;
  CpyfrFPS:
              LD          HL,(FPS)
              B_CALL      CpyStack
  ```

  CpyFPST           Copies nine bytes from FPST to DE.
  CpyFPS1           Copies nine bytes from FPS1 to DE.
  CpyFPS2           Copies nine bytes from FPS2 to DE.
  CpyFPS3           Copies nine bytes from FPS3 to DE.

  CpyTo1FPST        Copies FPST to OP1.
  CpyTo1FPS1        Copies FPS1 to OP1.

  CpyTo1FPS2      Copies FPS2 to OP1.

  CpyTo1FPS3      Copies FPS3 to OP1.

  CpyTo1FPS4      Copies FPS4 to OP1.

  CpyTo1FPS5      Copies FPS5 to OP1.

  CpyTo1FPS6      Copies FPS6 to OP1.

  CpyTo1FPS7      Copies FPS7 to OP1.

  CpyTo1FPS8      Copies FPS8 to OP1.

  CpyTo1FPS9      Copies FPS9 to OP1.

  CpyTo1FPS10     Copies FPS10 to OP1.

  CpyTo1FPS11     Copies FPS11 to OP1.

  CpyTo2FPST      Copies FPST to OP2.

  CpyTo2FPS1      Copies FPS1 to OP2.

  CpyTo2FPS2      Copies FPS2 to OP2.

  CpyTo2FPS3      Copies FPS3 to OP2.

  CpyTo2FPS4      Copies FPS4 to OP2.

  CpyTo2FPS5      Copies FPS5 to OP2.

  CpyTo2FPS6      Copies FPS6 to OP2.

  CpyTo2FPS7      Copies FPS7 to OP2.

  CpyTo2FPS8      Copies FPS8 to OP2.

  CpyTo3FPST      Copies FPST to OP3.

  CpyTo3FPS1      Copies FPS1 to OP3.

  CpyTo3FPS2      Copies FPS2 to OP3.

  CpyTo4FPST      Copies FPST to OP4.

  CpyTo5FPST      Copies FPST to OP5.

  CpyTo6FPST      Copies FPST to OP6.

  CpyTo6FPS2      Copies FPS2 to OP6.

  CpyTo6FPS3      Copies FPS3 to OP6.

See the System Routine Documentation for exact inputs/outputs, side effects, and any additional details (e.g. on OP registers or error conditions). The include file TI83plus.inc contains the equates for the FPS pointers (FPS, FPSBASE, etc.) and routine names.
