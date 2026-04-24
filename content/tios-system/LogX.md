# LogX

Returns log base 10 of a floating-point number in OP1.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number, must be positive
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Error if OP1 is negative <br> Else OP1 = Log(OP1)
Registers destroyed: | All
RAM used:            | OP1 – OP5

A system error can be generated. See section on Error Handlers.

### Example

See LnX.
