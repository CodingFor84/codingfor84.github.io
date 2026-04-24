# NZIf83Plus

Returns status if calculator is TI-83 Plus or not.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | NZ = status if TI-83 Plus <br> Z = status if TI-83 Plus Silver Edition
    --- Others:      | None
Registers destroyed: | None

This B_CALL is not available on TI-83 Plus version 1.12 or earlier. The
calling routine must check the software version before performing this
B_CALL. This routine is not as intrusive as [`GetSysInfo`](GetSysInfo) if all you need to
know is if the calculator is an earlier edition of TI-83 Plus.
See [`GetBaseVer`](GetBaseVer), [`GetSysInfo`](GetSysInfo)

### Example

Return NZ if running on TI-83 Plus

```asm
B_CALL        GetBaseVer            ; OS version in A, B
CP            1                     ; check major version
JR            C, MustBe83Plus       ; if 0.x, then < 1.13
JR            NZ, Above112          ; if 2.x, then > 1.12
LD            A, B                  ; major version = 1
CP            13                    ; check minor version
JR            NC, above112          ; C if minor version < 13

MustBe83Plus:
RET

Above112:                                         ; later than 1.12
B_CALL        NZIf83Plus
RET
```
