# CAbs

Computes the magnitude of a complex number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating point result, a real number
Registers destroyed: | All
RAM used:            | OP1 – OP4

[`SqRoot`](SqRoot)(OP1^2 + OP2^2).

### Example

```asm
B_CALL      CAbs
```
