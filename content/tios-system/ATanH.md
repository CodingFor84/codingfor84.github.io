# ATanH

Computes the inverse hyperbolic tangent of a floating point.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = inverse hyperbolic tangent (floating point)
Registers destroyed: | All
RAM used:            | OP1, OP2, OP3, OP4, OP5

Initial input rules:

-   If floating point = 0, then output = 0.
-   If the absolute value of input is greater than 1 then domain
error.
-   FOR |OP1| <.7 Use Cordic; otherwise, use Logs.
