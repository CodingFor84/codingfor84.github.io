# CpOP4OP3

Compares floating-point values in `OP4` and `OP3`.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP4` = floating-point value <br> `OP3` = floating-point value
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `Z` = 1: `OP4` = `OP3` <br> `Z` = 0, `CA` (carry) = 1: `OP4` < `OP3` <br> `Z` = 0, `CA` (carry) = 0: `OP4` >= `OP3`
    --- Others:      | None
Registers destroyed: | `A`, `BC`, `DE`, `HL`
RAM used:            | `OP1`, `OP2`

`OP4` and `OP3` are preserved.
