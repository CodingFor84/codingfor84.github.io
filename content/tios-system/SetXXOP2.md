# SetXXOP2

Sets OP2 equal to a floating-point integer between 0 and 99.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | ACC = integer value to set OP2 equal to
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP2 = floating-point integer between 0 – 99
Registers destroyed: | All
RAM used:            | OP2

No error checking is done for invalid input.

### Example

Set OP2 = 75.

```asm
LD           A,75
B_CALL       SetXXOP2          ; OP2 = floating point 75
```
