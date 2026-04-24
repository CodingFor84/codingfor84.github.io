# CkOP1FP0

Tests floating-point number in OP1 to be 0.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Z = 1: OP1 = 0 <br> Z = 0: OP1 <> 0
    --- Others:      | None
Registers destroyed: | A
RAM used:            | None

### Example

```asm
B_CALL          CkOP1FP0
```
