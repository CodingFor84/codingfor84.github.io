# HTimesL

Multiplies the `H` register &times; the `L` register.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | `H`, `L`     
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = product of `(original H) × (original L)`
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | `B`, `DE`
Restriction:         |    H cannot be 0.  <br> If H is 0, performs 256 * L. <br> Cannot overflow if `H` > 0.
