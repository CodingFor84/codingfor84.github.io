# TanH

Computes the hyperbolic tangent of a floating point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = hyperbolic tangent (floating point)
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3, OP4, OP5

### Example

```asm
B_CALL          TanH
```
