# Disp

Checks if graph screen is in the display. If it is, restores the text shadow to the screen.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | shiftFlags, textFlags
    --- Others:      | curRow, curCol, winTop
Registers destroyed: | All

This is intended to be used when an application uses both the home screen
and the graph screen.
Using this routine allows the application to switch between the home screen
and the graph screen without having to rebuild the home screen.
When switching to the graph screen, all of the text previously written to the
home screen should have been also written to the text shadow.
The plotLoc flag should be set when switching to the graph screen.
