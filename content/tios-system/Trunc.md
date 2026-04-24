# Trunc

Truncates the fractional portion of a floating-point number returning the integer portion with no rounding.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = Trunc (OP1)
Registers destroyed: | All
RAM used:            | OP1 – OP2

### Example

Trunc(1.5) = 1
