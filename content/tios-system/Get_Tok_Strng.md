# Get_Tok_Strng

Copy a token's string to OP3 and return the number of characters in the string.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = pointer to either a one or two byte token
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | A = number of characters in the token's string <br> BC = also contains the number of characters in the token's string <br> HL = address of OP3, location the string was copied to
    --- Flags:       | None
    --- Others:      | String copied to RAM, starting at OP3
Registers destroyed: | All
RAM used:            | OP3 – OP3 + (length of string)

### Example

Find the number of characters in the `Sin(` token string.

```asm
LD          A,tSin          ; Sin( token
LD          (OP1),A
LD          HL,OP1          ; pointer to token
;
B_CALL      Get_Tok_Strng   ;
```
