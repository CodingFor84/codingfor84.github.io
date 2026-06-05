---
title: Symbol Table Structure
chapterNumber: 2
sourcePages: "52-57"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Symbol Table Structure

This structure contains an entry for each variable that is created. It contains information about a variable’s type, name, and location in RAM or in the archive. The Symbol Table begins in high memory at the end of the hardware stack and grows towards low memory (backwards).

![Fig. 2.6: Symbol Table Structure](../images/fig-2-6-symbol-table.png)

The Symbol Table is divided into two sections by data type.

- The first byte of the Symbol Table for Real, Cplx, Mat, Pict, GDB, and EQU is at address `symTable` and ends at address `(progPtr-1)`.
- The first byte of the Symbol Table for Prog’s, List, AppVar and Group is at address `(progPtr)` and ends at `(pTemp-1)`.

`symTable` is a fixed address and never changes.

`(progPtr)` and `(pTemp)` are not fixed addresses.

For example, load the current start address of the Program/List/AppVar/Group Symbol Table into register HL:

```asm
LD       HL,(progPtr)
```

The Symbol Table is split by the structure of the entries. Each entry is written from high memory to low memory (backwards).

## Program, AppVar, Group Entry Format

Table 2.13: Program, AppVar, Group

(Each entry has variable name (8 chars max), NL, Page, DAH, DAL, Ver, T2, T etc.)

## Lists Entry Format

Table 2.14: Lists

(Starts with F, variable name 5 chars max, tVarLst 5Dh, NL, Page etc.)

## Real, Cplx, Mat, EQU, GDB, Pict Entry Format

Table 2.15: Real, Cplx, Mat, EQU, GDB, Pict

(00, second token, first token of name, Page, DAH, DAL, Ver, T2, T)

- **T = object type** where the bits indicate the type (see also the object type table in Variable Naming Conventions).

There is also an example "Table 2.16: Formula Example" showing how a formula is stored in the symbol table entry.

The Symbol Table entries for archived variables point into the archive (ROM page + offset) instead of RAM address.

See the System Routine Documentation and TI83plus.inc for the equates like `symTable`, `progPtr`, `pTemp`, and the exact field meanings.

For full details on walking or searching the symbol table, refer to routines like `FindSym`, `ChkFindSym`, and related archive access routines.
