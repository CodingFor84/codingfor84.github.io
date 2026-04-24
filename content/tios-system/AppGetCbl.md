# AppGetCbl

Executes the basic GetCbl command to retrieve data from a CBL/CBL2 or CBR device.

--|--
Category:            | IO
Inputs:              ||
    --- Registers:   | OP1 = name of variable to attempt to retrieve
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | comFailed, (IY + getSendFlg) = 0 if variable received <br> comFailed, (IY + getSendFlg) = 1 if variable not received <br> Variable updated or created if received
Registers destroyed: | All

### Example

```asm
LD           HL,L1name
RST          rMov9ToOP1                      ; OP1 = L1 variable
; name
B_CALL       AppGetCbl                       ; attempt to get
; data
BIT          comFailed,(IY+getSendFlg)       ; did it work?
JP           NZ,GetFailed                    ; jump if no
L1name:     DB           ListObj,tVarLst,tL1,0,0
```
