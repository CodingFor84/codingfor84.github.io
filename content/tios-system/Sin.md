# Sin

Computes the sine and cosine of a floating point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | Current angle mode <br> OP1 = floating point
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = sine (floating point) <br> OP2 = cosine (floating point)
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3, OP4, OP5

### Example

```asm
B_CALL          Sin
```
