# SinHCosH

Computes the hyperbolic sine and cosine of a floating point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = hyperbolic sine (floating point) <br> OP2 = hyperbolic cosine (floating point)
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3, OP4, OP5

### Example

```asm
B_CALL         SinHCosH
```
