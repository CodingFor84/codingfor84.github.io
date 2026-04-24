# Round

Rounds a floating-point number to a specified number of decimal places. This will round the digits following the decimal point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | D = number of decimal places to round to, 0 – 9
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number to round <br> (fmtDigits) = current fix value <br> 0ffh = floating, no rounding will be done <br> Otherwise, the value is the number of decimal digits to round to, 0 – 9
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = input rounded to at maximum of 10 mantissa digits
Registers destroyed: | All
RAM used:            | OP1

See [`RnFx`](RnFx) and [`RndGuard`](RndGuard) routines.
