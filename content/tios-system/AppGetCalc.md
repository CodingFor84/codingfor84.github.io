# AppGetCalc

Executes the basic GetCalc command to retrieve a variable from another TI-83 Plus or a TI-83.

--|--
Category:            | IO
Inputs:              ||
    --- Registers:   | `OP1` = name of variable to attempt to retrieve
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `comFailed`, (`IY` + `getSendFlg`) = 0 if variable received <br> `comFailed`, (`IY` + `getSendFlg`) = 1 if variable not received <br> Variable updated or created if received
Registers destroyed: | ALL

Variables can be received from both an TI-83 Plus and a TI-83.

### Example

```asm
    B_CALL AnsName                 ; OP1 = Ans
                                   ; variable name
    B_CALL AppGetCalc              ; attempt to get
                                   ; Ans
    BIT comFailed,(IY+getSendFlg)  ; did it work?
    JP NZ,GetFailed                ; jump if no
```
