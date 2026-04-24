# ZmUsr

Recalls the window settings stored by the last ZoomSto command. See the ZoomRcl selection in the TI-83 Plus ZOOM/MEMORY menu.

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
