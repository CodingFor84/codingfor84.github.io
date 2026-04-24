# Plus1

Floating point addition of one to OP1.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point result OP1 + 1
Registers destroyed: | All
RAM used:            | OP1, OP2

### Example

```asm
B_CALL      Plus1
```
