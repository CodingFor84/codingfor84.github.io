# RndGuard

Rounds a floating-point number to 10 mantissa digits. The exponent value has no effect on this routine.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number to round to 10 mantissa digits <br> (fmtDigits) = current fix value <br> 0ffh = floating, no rounding will be done <br> Otherwise, the value is the number of decimal <br> Digits to round to, 0 – 9
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = input floating point rounded to 10 mantissas digits
Registers destroyed: | All
RAM used:            | OP1

See the [`RnFx`](RnFx) and [`Round`](Round) routines.
