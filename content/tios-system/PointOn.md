# PointOn

Turns on a point specified by its pixel coordinates.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | X = column <br> Y = row <br> B -- X Coordinate of first point -- 0...94 (95) see above <br> C -- Y Coordinate of first point -- 1(0)...63
    --- Flags:       | fullScrnDraw, (IY + apiFlg4)  = 1 to use column 95 and row 0 <br> plotLoc, (IY + plotFlags)     = 1 to draw to the display only <br> = 0 to draw to display and plotSScreen buffer <br> bufferOnly, (IY + plotFlag3)  = 1 to draw to plotSScreen buffer only
    --- Others:      | coordinates (0,0). <br> The system graphing routines do not normally draw in the last column and the <br> bottom row of the screen, column 95 and row 0. <br> This routine can be made to use column 95 and row 0 by setting the flag: <br> fullScrnDraw, (IY + apiFlg4) <br> The graph window is defined with the lower left corner of the display to be pixel <br> None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | D

If the buffer is specified, then the contents of the buffer are used to draw the
point.
G-T and HORIZ split-screen modes affect how this routine maps the
coordinates specified. To avoid this, turn off the split-screen modes.
See [`ForceFullScreen`](ForceFullScreen).

### Example

Turn on the point specified by pixel coordinates at (5,10):

```asm
LD           BC,5*256+10
;
B_CALL       PointOn            ; turn on the point
```
