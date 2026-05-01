# InvOP1SC

Used to negate a complex number in `OP1`/`OP2` by negating both `OP1` and `OP2`. If `OP1` or `OP2` = 0, then that OP register is set positive.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = two floating-point numbers that make up a complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = -(`OP1`), unless 0 then it is set to positive <br> `OP2` = -(`OP2`), unless 0 then it is set to positive
Registers destroyed: | `A`
