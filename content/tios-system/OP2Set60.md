# OP2Set60

Sets value of OP(x) to floating point (value).

--|--
Category:            | Math Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP(x) = floating-point value
Registers destroyed: | A, HL

Combinations Available:
Value         0      1       2  3      4          5     60
Register
OP1           X      X       X  X      X
OP2           X      X       X  X      X          X     X
OP3           X      X       X
OP4           X      X
OP5           X

### Example

```asm
B_CALL      OP2Set5
```
