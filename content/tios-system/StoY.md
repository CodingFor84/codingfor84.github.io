# StoY

Stores OP1[,OP2] to user variable Y.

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

See [`RclY`](RclY) to recall contents of Y.

### Example

```asm
;
; This sets Y to 2:
B_CALL     OP1Set2
B_CALL     StoY            ; INIT Y = 2
RET
```
