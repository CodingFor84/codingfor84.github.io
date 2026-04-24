# CkOdd

Tests if a floating-point number is odd or even.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | HL = pointer to exponent of number to check
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | If even, then Z = 1. If odd, then Z = 0.
    --- Others:      | None
Registers destroyed: | All
RAM used:            | None

If exponent of OP1 > 13, then it is considered to be an even.
If 0 < Abs(OP1) < 1, then it is considered odd, negative exponent.

### Example

Test a floating-point number in OP1 for add/even.

```asm
LD           HL,OP1+1
B_CALL       CkOdd
JP           Z,Is_Even
```
