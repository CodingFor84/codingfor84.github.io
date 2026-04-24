# SinCosRad

Computes the sine and cosine of a floating point and radian mode is forced.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = sine (floating point) <br> OP2 = cosine (floating point)
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3, OP4, OP5

### Example

```asm
B_CALL         SinCosRad
```
