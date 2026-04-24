# CFrac

Returns the fractional part of both the real and imaginary components of a complex number.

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

### Example

```asm
B_CALL      CFrac
```
