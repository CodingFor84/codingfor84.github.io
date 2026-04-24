# FPSub

Floating point subtraction of OP1 and OP2.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number, argument one <br> OP2 = floating-point number, argument two
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating point result OP1  OP2
Registers destroyed: | All
RAM used:            | OP1, OP2

### Example

```asm
B_CALL        FPSub
```
