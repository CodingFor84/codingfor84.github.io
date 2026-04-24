# HorizCmd

Displays the current graph screen and draws a horizontal line at X = OP1. Same as TI-83 Plus instruction Horizontal.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1 if current graph is dirty, and needs to be <br> redrawn <br> = 0 if graph buffer is up to date and is copied to <br> the screen. <br> bufferOnly, (IY + plotFlag3) = 1 if draw to the backup buffer plotSScreen, not <br> to the display
    --- Others:      | OP1 = X value to draw the horizontal line at.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current graph and the line are drawn to the screen and the graph backup <br> buffer, plotSScreen. <br> FPST = name of equation drawn, this must be cleaned by the calling routine.
Registers destroyed: | All
RAM used:            | OP1 – OP6

### Example

Draw a horizontal line at X = 3 on the graph screen.

```asm
B_CALL      OP1Set3          ; OP1 = 3
;
B_CALL      HorizCmd         ; draw the line
;
```
