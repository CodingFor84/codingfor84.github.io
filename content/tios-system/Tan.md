# Tan

Computes the tangent of a floating point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current angle mode <br> OP1 = floating point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = tangent (floating point)
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3, OP4, OP5

### Example

```asm
B_CALL         Tan
```
