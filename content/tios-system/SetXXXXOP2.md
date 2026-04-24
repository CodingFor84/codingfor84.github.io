# SetXXXXOP2

Sets OP2 equal to a floating-point integer between 0 and 65535.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = integer value to set OP2 equal to
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP2 = floating-point integer between 0 – 65535
Registers destroyed: | All
RAM used:            | OP2

### Example

Set OP2 = 7523.

```asm
LD           HL,7523
B_CALL       SetXXXXOP2      ; OP2 = floating point 7523
```
