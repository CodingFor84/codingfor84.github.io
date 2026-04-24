# DelVar

Deletes a variable stored in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = pointer to start of symbol table entry of variable <br> DE = pointer to start of data storage of variable <br> B = 0 if variable resides in RAM else it is the page in the archive it is stored
    --- Flags:       | None
    --- Others:      | It is common to call one of these routines and then call DelVar immediately <br> after. <br> All of the inputs for this routine are the outputs of [`FindSym`](FindSym) and [`ChkFindSym`](ChkFindSym). <br> None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

OP1 – OP6 are preserved.
Variable's symbol entry and data are deleted.
Graph is marked dirty if variable was used during graphing.
All global memory pointers are adjusted.
Error if the variable resides in the archive.

### Example

```asm
; Delete the variable 'A' if it exists
LD     HL,AName
RST    rMov9ToOP1           ; OP1 = variable a
;
B_CALL FindSym              ; look up
JR     C, Deleted           ; jump if variable is not
; created
;
B_CALL DelVar
Deleted:
AName:
DB     RealObj,'A',0,0
```
