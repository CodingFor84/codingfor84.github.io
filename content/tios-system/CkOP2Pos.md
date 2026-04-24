# CkOP2Pos

Tests floating-point number in OP2 to be positive.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (OP2) = sign byte of floating-point number in OP2
Outputs:             ||
    --- Registers:   | ACC bit 7 = sign bit
    --- Flags:       | If OP2 > 0, then Z = 1; otherwise, Z = 0.
    --- Others:      | None
Registers destroyed: | A
RAM used:            | None

### Example

```asm
B_CALL          CkOP2Pos
```
