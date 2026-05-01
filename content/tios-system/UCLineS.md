# UCLineS

Draws a WHITE line between two points specified by graph coordinates.

The line is plotted according to the current window settings `Xmin`, `Xmax`, `Ymin`, `Ymax`.

The points do not need to lie within the current window settings. This routine will clip the line to the screen edges if any portion of the line goes through the current window settings.

This routine should only be used to draw lines in reference to the window settings.

[ILine](ILine) can be used to draw lines by defining points with pixel coordinates, which will be a faster draw.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `FPS2` -- Y1 Coordinate <br> `FPS3` -- X1 Coordinate <br> `FPS1` -- Y2 Coordinate <br> `FPST` -- X2 Coordinate
    --- Flags:       | `plotLoc`, (`IY` + `plotFlags`)     = 1 to draw to the display only <br> = 0 to draw to the display and the `plotSScreen` <br> buffer <br> bufferOnly, (`IY` + plotFlag3) = 1 to draw to the `plotSScreen` buffer only <br> G-T and HORIZ split screen modes will affect how this routine maps the <br> coordinates specified. To avoid this, turn off the split screen modes. See the <br> [ForceFullScreen](ForceFullScreen) routine. <br> `grfSplit`, (`IY` + `sGrFlags`)       = 1 if horizontal split mode set <br> `vertSplit`, (`IY` + `sGrFlags`)      = 1 if graph-table split mode set <br> `grfSplitOverride`, (`IY` + `sGrFlags`) = 1 to ignore split modes
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP6`

This routine does not copy the graph buffer to the screen or invoke a regraph if needed. Use [PDspGrph](PDspGrph) to make sure the graph in the screen is valid.

### Example

For a code example, see the [CLineS](CLineS) routine.
