# CkOP1Cplx

Tests value in OP1 for complex data type.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (OP1) = objects data type byte
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | If OP1 contains a complex number, then Z = 1; otherwise, Z = 0.
    --- Others:      | None
Registers destroyed: | A
RAM used:            | None

### Example

```asm
B_CALL         CkOP1Cplx
```
