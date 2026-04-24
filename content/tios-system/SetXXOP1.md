# SetXXOP1

Sets OP1 equal to a floating-point integer between 0 and 99.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | ACC = integer value to set OP1 equal to
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point integer between 0 – 99
Registers destroyed: | All
RAM used:            | OP1

No error checking is done for invalid input.

### Example

Set OP1 = 75.

```asm
LD           A,75
B_CALL       SetXXOP1          ; OP1 = floating point 75
```
