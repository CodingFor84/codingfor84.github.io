# SqRoot

Returns the square root of OP1.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number, must be positive
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Error if OP1 is negative, else OP1 = Sqrt(OP1)
Registers destroyed: | All
RAM used:            | OP1 – OP3

See section on Error Handlers.
