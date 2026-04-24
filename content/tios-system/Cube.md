# Cube

Computes the cube of a floating-point number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = OP1^3
Registers destroyed: | A, BC, DE, HL
RAM used:            | OP1 – OP3

### Example

```asm
B_CALL      Cube
```
