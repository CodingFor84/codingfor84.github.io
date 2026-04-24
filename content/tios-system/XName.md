# XName

Constructs a name for real variable X in the format required by routine [`FindSym`](FindSym).

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = contains variable name for X in format required by routine [`FindSym`](FindSym)
Registers destroyed: | A, HL

This routine is used to prepare for a call to routine [`FindSym`](FindSym).
