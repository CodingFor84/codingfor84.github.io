# CkPosInt

Tests floating-point number in OP1 to be a positive integer.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | OP1 = floating-point number
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | If OP1 is a positive integer, then Z = 1.
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All
RAM used:            | None

### Example

```asm
B_CALL       CkPosInt     ; check OP1 = positive integer
JR           Z,PosInt     ; jump if positive integer
```
