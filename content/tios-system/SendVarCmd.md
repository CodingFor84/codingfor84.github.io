# SendVarCmd

Attempts to send a variable whose name is in OP1 to CBL/CBL2 or CBR device.

--|--
Category:            | IO
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 contains name of variable to send.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | ComFailed, (IY+getSendFlg) = 1 if send failed. <br> ComFailed, (IY+getSendFlg) = 0 if successful.
    --- Others:      | OP1 is left intact.
Registers destroyed: | All

No system error is generated if link is not successful.

### Example

Check status of Channel 1 on CBL2.

```asm
LD           HL,L1name
RST          rMov9ToOP1                   ; OP1 = L1 name
RST          rFindSym                     ; Look up L1
JR           C, CreateIt                  ; jump if it doesn't
; exist
B_CALL       DelVarArc                    ; delete L1
CreateIt:
LD           HL, 3                        ; 3 elements in L1
B_CALL       CreateRList                  ; L1 created
INC          DE
INC          DE                           ; move past size bytes
LD           HL, Command8
LD           BC, 27
LDIR                                      ; L1 = {8,1,0}
B_CALL       Op4ToOp1                     ; OP1 = L1 name
B_CALL       SendVarCmd                   ; send L1 to CBL2
BIT          comFailed,(IY+getSendFlg)    ; did it work?
JP           NZ, SendFailed               ; no, jump
B_CALL       AppGetCbl                    ; attempt to get L1
BIT          comFailed,(IY+getSendFlg)    ; did it work?
JP           NZ,GetFailed                 ; jump if no
L1name:
DB           ListObj,tVarLst,tL1,0,0
Command8:
DB           00h, 80h, 80h, 00h, 00h,     00h, 00h, 00h, 00h
DB           00h, 80h, 10h, 00h, 00h,     00h, 00h, 00h, 00h
DB           00h, 80h, 00h, 00h, 00h,     00h, 00h, 00h, 00h
```
