# YftoI

In the current graph window, converts a floating-point value to an `Y` pixel coordinate.

This is used by the graphing routines to plot points in the current graph.

The graph must be up to date for this routine to return correct values.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `HL` = pointer to floating-point number representing the `Y` coordinate
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `ACC` = `Y` pixel value, 1 - 62, 1 = next to last row of pixels from bottom
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL
RAM used:            | `OP1`, `OP2`, `OP3`

The bottom row of pixels is not used. Graph is up to date.
