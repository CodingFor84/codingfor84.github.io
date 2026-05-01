# Min

Computes the minimum of two floating-point numbers.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = floating-point number argument one <br> `OP2` = floating-point number argument two
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = minimum (`OP1`, `OP2`) <br> `OP2` = intact <br> `OP3` = argument one <br> `OP4` = argument two
Registers destroyed: | `A`, `BC`, `DE`, `HL`
RAM used:            | `OP1` - `OP4`
