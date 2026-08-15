---
source: sdk83pguide.pdf
pdfPages: "51-52"
printedPages: "41-42"
section: Deleting Variables
pageCoverage: "51 full; 52 until heading Archiving and Unarchiving"
possibleTypos:
  - "If the contents is non-zero (DelVar)"
  - "If the content is non-zero (DelVarArc)"
  - "MatAname in LD vs label MatAName:"
---

## Deleting Variables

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

return `CA` = 0 if successful, or
`CA` = 1 if it was archived or there was not enough free RAM to create it.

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
