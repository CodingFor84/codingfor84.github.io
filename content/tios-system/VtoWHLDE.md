# VtoWHLDE

In the current graph window converts a pixel point to its corresponding `X` and `Y` values, floating-point numbers.

The graph must be up to date for this routine to return correct values.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `B` = `X` pixel value, 0 - 94, 0 = left most pixel column <br> `C` = `Y` pixel value, 1 - 62, 1 = next to last row of pixels from bottom
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = floating-point value representing `X` pixel coordinate <br> `OP4` = floating-point value representing `Y` pixel coordinate
Registers destroyed: | ALL
RAM used:            | `OP1`, `OP2`, `OP3`, `OP4`

The bottom row of pixels is not used. Graph is up to date.
