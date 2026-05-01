# Xitof

In the current graph window converts an `X` pixel coordinate to the floating-point value of `X` for that pixel.

The graph must be up to date for this routine to return correct values.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `ACC` = `X` pixel value, 0 - 94, 0 = left most pixel column <br> `HL` = pointer to location to return floating-point value
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Floating-point value representing `X` pixel coordinate returned at input `HL` to <br> `HL` + 8.
Registers destroyed: | ALL
RAM used:            | `OP1`, `OP2`, `OP3`

The bottom row of pixels is not used. Graph is up to date.
