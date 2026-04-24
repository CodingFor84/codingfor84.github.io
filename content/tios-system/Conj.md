# Conj

Computes the complex conjugate of a real complex number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = real complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP2 = -OP2, negate imaginary <br> Set OP1/OP2 = current complex mode
Registers destroyed: | All

No error checking. Sets Ans to the current complex mode.
