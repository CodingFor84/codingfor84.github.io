# CRecip

Computes the reciprocal of a complex number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = input complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = resulting complex number
Registers destroyed: | All
RAM used:            | OP1 – OP4

### Example

```asm
B_CALL     CRecip
```
