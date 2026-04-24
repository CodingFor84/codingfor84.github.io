# ZmInt

Changes the window settings such that –X and –Y = 1.0, given the coordinates in the center of the screen. The coordinates of the center of the screen are rounded to the closest integer before the window range is set. See the ZInteger selection in the TI-83 Plus ZOOM menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = X coordinate of new center of the screen, floating-point number <br> OP5 = Y coordinate of new center of the screen, floating-point number <br> Current window settings.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | Current window settings are moved to ZPrevious. <br> New windows settings set.
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
