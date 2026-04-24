# CYtoX

Raises a complex number to a complex power, y^x.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = second argument (x) <br> FPS1/FPST = first argument (y)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex result first_argument^(second_argument)
Registers destroyed: | All
RAM used:            | OP1 – OP6

First argument is removed from the FPS (Floating Point Stack).

### Example

See [`CSub`](CSub).
