# CXrootY

Returns the complex root of a complex number, y^(1/x).

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = second argument (y) <br> FPS1/FPST = first argument (x)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex result second_argument^(1/(first_argument))
Registers destroyed: | All
RAM used:            | OP1 – OP6

First argument is removed from the FPS (Floating Point Stack).

### Example

See [`CSub`](CSub).
