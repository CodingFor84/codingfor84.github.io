# StoRand

Initializes random number seeds on OP1 value.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = real number 0e0 ... < 1E9
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = same value as unmodified input.
Registers destroyed: | All
RAM used:            | OP1, OP2, OP6

Storing a 0 to the seed will reinitialize the random number generator to its
original state from the factory.
The input value in OP1 must be a real number, but it does not have to fall
within the specified range. If it does not, it will be modified (exponent
reduced, sign changed, and truncated) to fit in the range.
