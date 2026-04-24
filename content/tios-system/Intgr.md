# Intgr

Returns the integer.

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
Registers destroyed: | A, BC, DE, HL

If OP1 is an integer, then result = OP1. Otherwise,
for positive numbers, returns the same as [`Trunc`](Trunc) (OP1);
for negative numbers, returns the [`Trunc`](Trunc) (OP1 - 1).
