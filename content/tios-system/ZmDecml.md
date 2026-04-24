# ZmDecml

Changes the window settings such that (0,0) is in the center of the display and X and Y = 0.1. See the ZDecimal selection in the TI-83 Plus ZOOM menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current window settings.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | Current window settings are moved to ZPrevious. New windows settings set to <br> X: -4.7 to 4.7, Y: -3.1 to 3.1
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
