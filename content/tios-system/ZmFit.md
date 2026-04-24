# ZmFit

Changes the window settings such that the minimum and maximum Y value for all selected functions fit in the graph window. The same ZoomFit under the ZOOM menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current window settings
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | Current window settings are moved to ZPrevious. <br> New windows settings set so that all selected functions Y values fit in the <br> display when regraphed.
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
