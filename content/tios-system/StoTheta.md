# StoTheta

Stores OP1[,OP2] to user variable Theta.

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

Note that there is not a RclTheta routine, but one can be made by:
B_CALL [`ThetaName`](ThetaName)       ; set OP1 to Theta name
B_CALL [`RclVarSym`](RclVarSym)       ; do recall

### Example

```asm
;
; This sets Theta to 2...
B_CALL OP1Set2
B_CALL StoTheta        ; INIT Theta = 2
RET
```
