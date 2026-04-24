# Chk_Batt_Low

Check for low battery. Return Z = 1 if battery is low.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | Z = 1 if battery is low. <br> Z = 0 if battery is not low.
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

An application should check the battery condition before attempting to
archive a variable. There is a risk of corrupting the archive if the attempt
fails due to low batteries.

### Example

Archive variable whose name is in OP1 if batteries are not low:

```asm
B_CALL          Chk_Batt_Low   ; check battery level
RET             Z              ; ret if low batteries
;
B_CALL          ChkFindSym
RET             C              ; return if variable does not exist
LD              A,B            ; get archived status
OR              A              ; if non zero then it is archived
; already
RET             NZ             ; ret if archived
AppOnErr        errorHand      ; install error handler
;
B_CALL          Arc_Unarc      ; archives the variable
;
AppOffErr                      ; remove error handler
errorHand:
RET
```
