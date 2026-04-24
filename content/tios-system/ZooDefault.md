# ZooDefault

Changes the window settings back to the default settings of (-10,10) for both X and Y ranges. The same ZStandard under the ZOOM menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current window settings
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | New windows settings set to X: -10 to 10, Y: -10 to 10
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
