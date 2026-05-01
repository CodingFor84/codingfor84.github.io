# XftoI

In the current graph window, converts a floating-point value to an `X` pixel coordinate.

This is used by the graphing routines to plot points in the current graph.

The graph must be up to date for this routine to return correct values.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `HL` = pointer to floating-point number representing the `X` coordinate
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `ACC` = `X` pixel value, 0 - 94, 0 = left most pixel column
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL
RAM used:            | `OP1`, `OP2`, `OP3`

The right most column is not used. Graph is up to date.
