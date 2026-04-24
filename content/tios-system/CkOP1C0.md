# CkOP1C0

Tests a complex number in OP1/OP2 to be (0,0).

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | If (0,0), then Z = 1; otherwise, Z = 0.
    --- Others:      | None
Registers destroyed: | A

### Example

```asm
B_CALL             CkOP1C0
```
