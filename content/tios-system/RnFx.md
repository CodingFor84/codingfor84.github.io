# RnFx

Rounds a floating-point number to the current FIX setting for the calculator. This will round the digits following the decimal point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number to round
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = input rounded to at maximum of 10 mantissa digits <br> (fmtDigits) = current fix value <br> 0ffh = floating, no rounding will be done <br> Otherwise, the value is the number of decimal <br> Digits to round to, 0 – 9
Registers destroyed: | All
RAM used:            | OP1

See [`Round`](Round) and [`RndGuard`](RndGuard) routines.
