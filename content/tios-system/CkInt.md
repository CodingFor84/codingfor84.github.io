# CkInt

Tests floating-point number to be an integer.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | HL = pointer to the exponent of the number to check
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | Z = 1 if integer, Z = 0 if noninteger
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All
RAM used:            | OP1 – OP5

If exponent of OP1 > 13 then it is considered to be an integer.
