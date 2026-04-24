# SetTblGraphDraw

Sets the current graph to dirty to cause a complete regraph the next time the graph needs to be displayed. Also marks the table of values as dirty, unless a graph is currently being graphed.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | smartGraph_inv, (IY + smartFlags) is set to invalidate smart graph <br> reTable, (IY + tblFlags) is set to dirty the table, if not graphing <br> graphDraw, (IY + graphFlags) is set to dirty the graph
    --- Others:      | None
Registers destroyed: | None
