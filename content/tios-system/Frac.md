# Frac

Returns the fractional part of a floating-point number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point result
Registers destroyed: | All
RAM used:            | OP1

No rounding; for example, Frac (1.5) = .5

### Example

```asm
B_CALL          Frac
```
