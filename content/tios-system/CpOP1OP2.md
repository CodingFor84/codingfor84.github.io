# CpOP1OP2

Compares floating-point values in `OP1` and `OP2`.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = floating-point value <br> `OP2` = floating-point value
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `Z` = 1: `OP1` = `OP2` <br> `Z` = 0, `CA` (carry) = 1: `OP1` < `OP2` <br> `Z` = 0, `CA` (carry) = 0: `OP1` >= `OP2`
    --- Others:      | None
Registers destroyed: | `A`, `BC`, `DE`, `HL`

`OP1` and `OP2` are preserved.
