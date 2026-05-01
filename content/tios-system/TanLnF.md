# TanLnF

Draws the tangent line for given equation at a given point.

The equation itself is not drawn only the tangent line.

The graph screen is not displayed -- it is assumed to be displayed already.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `FPST` = equation name, `X` is the independent variable <br> Variable `X` = `X` coordinate of point <br> `OP1` = `Y` coordinate of point, a floating-point number <br> Window settings for the current graph are used
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Tangent line drawn to the display. <br> Equation name removed from the FPS.
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP6`

See section on the Floating Point Stack in Chapter 2.
