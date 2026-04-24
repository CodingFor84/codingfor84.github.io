# ZmSquare

Changes the window settings in either the X or Y direction such that –X = –Y. Doing this operation will make a circle drawn have the shape of a circle instead of an ellipse. See the ZSquare selection in the TI-83 Plus ZOOM menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | Current window settings are moved to ZPrevious. <br> New windows settings set.
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
