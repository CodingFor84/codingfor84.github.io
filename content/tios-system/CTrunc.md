# CTrunc

Returns the integer part of both the real and imaginary components of a complex number; no rounding is done.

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
RAM used:            | OP1, OP2

No rounding is done; for example, [`Trunc`](Trunc) (1.5 + 3i) returns 1 + 3i.

### Example

```asm
B_CALL       CTrunc
```
