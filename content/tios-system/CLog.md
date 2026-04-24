# CLog

Computes the base 10 log of a complex number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex result
Registers destroyed: | All
RAM used:            | OP1 – OP6

### Example

```asm
B_CALL      CLog
```
