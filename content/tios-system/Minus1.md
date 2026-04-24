# Minus1

Floating point subtraction of one from OP1.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point result OP1 - 1
Registers destroyed: | All
RAM used:            | OP1, OP2

### Example

```asm
B_CALL       Minus1
```
