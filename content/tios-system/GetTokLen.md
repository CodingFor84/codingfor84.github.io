# GetTokLen

Return the number of characters in a token's string.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | DE = pointer to either a one or two byte token
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | A = number of characters in the token's string <br> HL = address of string in Flash ROM.
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

### Example

Find the number of characters in the `Sin(` token string.

```asm
LD           DE,tSin      ; Sin( token
B_CALL       GetTokLen    ; ACC = 4, the length of `Sin(`

;
```
