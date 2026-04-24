# PutTokString

Displays the string for a token at the current cursor location.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | DE = token value. If a one-byte token then D = 0, E = token.
    --- Flags:       | None
    --- Others:      | (curRow) = home screen row to display in, 0 - 7 <br> (curCol) = home screen column to display in, 0 - 5
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | String displayed with wrapping.
Registers destroyed: | All

### Example

Display the string for the Sin( token at the current cursor location:

```asm
LD           D,0
LD           E,tSin           ; DE = token
;
B_CALL       PutTokString     ; get its string and display
; it.
;
```
