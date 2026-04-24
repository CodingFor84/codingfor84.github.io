# ConvOP1

Converts a floating-point number in OP1 to a two-byte hexadecimal number in DE.

--|--
Category:            | Miscellaneous
Inputs:              ||
    --- Registers:   | OP1 = floating-point number
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | A = LSB hex value <br> DE = entire hex value <br> If OP1 exponent > 3 error
    --- Flags:       | None
    --- Others:      | None
