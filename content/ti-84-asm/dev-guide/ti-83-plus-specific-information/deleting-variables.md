---
title: Deleting Variables
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "50-52"
printedPages: "40-42"
section: Deleting Variables
pageCoverage: "50 from heading Deleting Variables; 51 full; 52 until heading Archiving and Unarchiving"
flags:
  - "PDF 50 leftover Recalling Variables (Example: Recall C listing) omitted"
  - "PDF 52 leftover Archiving and Unarchiving omitted (already accepted)"
  - "dump_table_grid found no boxed tables on 50-52; drawn rules on 51-52 are Note boxes; DelVar block shipped as a headerless two-column Markdown table from the page picture"
  - "Common inputs hanging list shipped as a headerless table at the last bullet’s text column"
  - "For example / Create_MatA listing sit at body left (XML 162), so they end the list; DelVar table and both notes stay under the last bullet (XML 189)"
  - "Symbol bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
inTextPageRefs:
  - "See the Create0Equ routine for further information."
possibleTypos:
  - "If the contents is non-zero (DelVar)"
  - "If the content is non-zero (DelVarArc)"
  - "MatAname in LD vs label MatAName:"
---

# Deleting Variables

- Any variable that has an entry in the Symbol Table can be deleted, even if the data is archived.
- Preallocated system variables located in system RAM, such as `Xmin`, cannot be deleted.
- There are some system variables that also reside in user RAM. They are created in the same way as user variables and have Symbol Table entries. All of these system variables are spelled with an illegal first character so that they are excluded from any menus that show the current variables that exist.

  Some of these variables include `#` and `!` which are two program variables used for home screen entry and the first level of last entry. None of these variables should be deleted.
- The graph equations should not be deleted without immediately recreating them. The TI-83 Plus system will crash if these equations are not created.

  If an application wants to free the RAM used by a graph equation, it can delete the equation and **immediately** recreate the equation with a size of 0 bytes. See the **`Create0Equ`** routine for further information.
- When a variable is deleted, its Symbol Table entry and its data structure are removed from RAM. If the data was archived, only the Symbol Table entry is removed from RAM and the archive space made available. Deleting an archived variable will not free much RAM space for other uses.

  There are no holes left in RAM when a variable is deleted. Both the user memory and Symbol Table are immediately compressed, and all of the freed RAM now becomes part of the free RAM area.
- There are three routines for deleting variables — **`DelVar`**, **`DelVarArc`**, and **`DelVarNoArc`**. The difference between them is how an archived variable is handled.

  |-|-|
  | Common inputs: | `HL` = pointer to the variable’s Symbol Table entry <br> `DE` = pointer to the variable’s data structure |

  ::: info Note:
  These inputs are output from a successful Symbol Table search, such as **`FindSym`**.
  :::

  |-|-|
  | **`DelVar`** | Error if the variable is archived. This routine checks the contents of the `b` register to be non-zero. If the contents is non-zero, it assumes the variable is archived and generates a system error. Otherwise, delete it from RAM. The `b` register is set by any of the Symbol Table search routines to reflect whether or not a variable is archived. |
  | **`DelVarArc`** | Delete the variable if archived or unarchived. This routine checks the contents of the `b` register to be non-zero. If the content is non-zero, then it assumes the variable is archived and deletes it from the archive. Otherwise, it deletes it from RAM. The `b` register is set by any of the Symbol Table search routines to reflect whether or not a variable is archived. |
  | **`DelVarNoArc`** | Assumes the variable is not archived and deletes it from RAM. This routine does not check the contents of the `b` register and assumes the pointers input are RAM pointers, not pointers into the archive space. Only use this routine if you are absolutely sure that the variable resides in RAM. |

  ::: info Note:
  **`OP1`** through **`OP6`** are kept intact.
  :::

For example, if matrix `[A]` exists and is not archived, delete it and recreate it with a dimension of five rows and three columns.

| Return value |  |
|--------------|-------------|
| `CA` = 0 | Successful |
| `CA` = 1 | Archived or not enough free RAM |  

```asm
Create_MatA:
    LD      HL,MatAname
    B_CALL  Mov9ToOP1       ; OP1 = name
    B_CALL  FindSym         ; look up
    JR      C,CreateIt      ; jump if it does not exist
;
    LD      A,B
    OR      A               ; archived?
    JR      NZ,Failed       ; jump if it is archived
;
    B_CALL  DelVarNoArc     ; delete it, it is not archived
CreateIt:
    AppOnErr Failed         ; install error handler
;
    LD      HL,5*256+3      ; dim wanted 5x3
    B_CALL  CreateRMat      ; ret from call if no mem error
;
    AppOffErr               ; remove error handler
;
    OR      A               ; CA = 0 if successful
    RET
MatAName:
    DB      MatObj, tVarMat, tMatA, 0
;
; control comes here if memory error during create
;
Failed:
    SCF                     ; CA = 1 if not successful
    RET
```
