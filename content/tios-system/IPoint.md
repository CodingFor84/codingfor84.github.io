# IPoint

Executes one of the following pixel operations without displaying the current graph screen: Turn Off Turn On Change (invert) Test Copy

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | B = pixel row address -- 0...94 (95 if full screen) see above <br> C = Y Coordinate of first point -- 1(0)...63 (64 if full screen) <br> D = Function to perform <br> 0 -- Turn point off <br> 1 -- Turn point on <br> 2 -- Invert point (XOR operation) <br> 3 -- Test point <br> 4 -- Copy a point from buffer to the display
    --- Flags:       | fullScrnDraw, (IY + apiFlg4) = 1 to use column 95 and row 0 <br> plotLoc, (IY + plotFlags) = 1 to draw to the display only <br> plotLoc, (IY + plotFlags) = 0 to draw to display and buffer <br> bufferOnly, (IY + plotFlag3) = 1 to draw to buffer only
    --- Others:      | (0,0), (row,col) <br> The system does not normally draw in the last column, and the bottom row of <br> the screen, column 95 and row 0. <br> This routine can be made to use column 95 and row 0 by setting the flag: <br> fullScrnDraw, (IY + apiFlg4) <br> The pixels are addressed with the lower left corner of the display being pixel <br> None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | For option 3 (test) <br> Z = 1 for point off <br> Z = 0 for point on
    --- Others:      | None
Registers destroyed: | None, except for option 3 (test) then all.

The test option always tests the buffer not the display. This means that in
order to use the test option the pixel tested must have been written to the
graph buffer.
If the buffer is specified then the contents of the buffer are used to draw/copy,
not what is in the screen.
G-T and HORIZ split screen modes will affect how this routine maps the
coordinates specified. To avoid this turn off the split screen modes. See
[`ForceFullScreen`](ForceFullScreen).
If G-T mode is set then this routine will turn on pixels if the display byte
containing the center column of pixels is accessed. This is done to keep the
center line in G-T drawn.

### Example

Turn on the point specified by pixel coordinates at (5,10).

```asm
LD            BC,5*256+10
LD            D,1            ; point on cmd
;
B_CALL        IPoint         ; turn on the point
;
```
