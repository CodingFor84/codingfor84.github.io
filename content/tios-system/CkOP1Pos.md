# CkOP1Pos

Tests floating-point number in OP1 to be positive.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (OP1) = sign byte of floating-point number in OP1
Outputs:             ||
    --- Registers:   | ACC bit 7 = sign bit
    --- Flags:       | If OP1 > 0, Z = 1; otherwise, Z = 0.
    --- Others:      | None
Registers destroyed: | A
RAM used:            | None

### Example

```asm
B_CALL         CkOP1Pos
```
