# FPSquare

Floating point square of OP1.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point result OP1  OP1 <br> OP2 = input OP1
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3

### Example

```asm
B_CALL          FPSquare
```
