# StoR

Stores OP1[,OP2] -> user variable R.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = real value to store <br> or <br> OP1/OP2 = complex value to store
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Sets chkDelPtr3 = system table pointer <br> Sets chkDelPtr1 = data pointer
Registers destroyed: | All
RAM used:            | OP1, OP2, OP4

Note that there is not a RclR routine, but one can be made by:
B_CALL    [`RName`](RName)         ; set OP1 to R name
B_CALL    [`RclVarSym`](RclVarSym)     ; do recall

### Example

```asm
; This sets R to 1:
B_CALL    OP1Set1
B_CALL    StoR          ; INIT R = 1
RET
```
