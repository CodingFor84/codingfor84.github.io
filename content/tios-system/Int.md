# Int

Rounds a floating-point number to an integer.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number to round
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = Int (OP1)
Registers destroyed: | All
RAM used:            | OP1

The mantissa sign of the input has no affect on the result.

### Example

```asm
B_CALL         Int
```
