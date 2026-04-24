# ZmPrev

Changes the window settings back to the settings before the last zoom command was executed, if one was. See the ZPrevious selection in TI-83 Plus ZOOM/MEMORY menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | If ZPrevious values exist they are copied to the current window settings.
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
