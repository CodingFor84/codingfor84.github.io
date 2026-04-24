# RclGDB2

Recalls graph database.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | A = tVarGDB
    --- Flags:       | None
    --- Others:      | OP1 = data base name <br> (chkDelPtr1) contains data pointer
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None

Acts exactly as the user controlled RclGDB command: Restores graph mode
stored in the GDB and replaces all equation variables with those stored in the
GDB and all range values with those stored in the GDB.

### Example

```asm
; Restore GDB2 if it exists:
B_CALL    ZeroOP1        ; zero out OP1
LD        HL,GDB2Name    ; name -> OP1
LD        DE,OP1
LD        BC,03
LDIR
B_CALL    FindSym        ; find & point to symbol.
RET       C              ; abort if does not exist.
B_CALL    RclGDB2        ; restore graph data base.
....
GDB2Name:
DB        GDBObj,tVarGDB,tGDB2  (008h,061h,001h)
```
