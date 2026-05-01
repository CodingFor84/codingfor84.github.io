# GrBufCpy

Copies the graph backup buffer `plotSScreen` to the display.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (winBtm) should be = 8
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Graph buffer sent to display.
Registers destroyed: | ALL

Both vertical and horizontal split setting will affect what is copied to the screen. 

See also: [ForceFullScreen](ForceFullScreen), [RestoreDisp](RestoreDisp)
