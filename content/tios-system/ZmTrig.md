# ZmTrig

Changes the window settings to preset values that are appropriate for trigonometrical function graphs. See the ZTrig selection in the TI-83 Plus ZOOM menu.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current window settings
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1, dirty the graph
    --- Others:      | Current window settings are moved to ZPrevious. <br> New windows settings set to X: -(47/24) * pi, Y: (47/24) * pi <br> If the current angle mode setting is radians, then those values are used. If the <br> current angle mode setting is degrees, then those values are converted from <br> radians to degrees.
Registers destroyed: | All

The graph is marked dirty for redrawing, but the graph is not redrawn.
