# AbsO1O2Cp

Compares `Abs(OP1)` to `Abs(OP2)`.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = floating point <br> `OP2` = floating point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       |  `Z` = 1: `Abs(OP1)` = `Abs(OP2)` <br>  `Z` = 0, `CA` (carry) = 1: `Abs(OP1)` < `Abs(OP2)` <br>  `Z` = 0, `CA` (carry) = 0: `Abs(OP1)` >= `Abs(OP2)`
    --- Others:      | `OP1` = `Abs(OP1)` <br> `OP2` = `Abs(OP2)`
Registers destroyed: | `A`, `BC`, `DE`, `HL`

