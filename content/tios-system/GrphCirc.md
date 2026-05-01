# GrphCirc

Draws a circle on the screen given the pixel coordinates of the center and a point on the circle.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | `useFastCirc`, (`IY` + plotFlag3) = 1 for fast circle routine that draws the circle in <br> sections simultaneously <br> `useFastCirc`, (`IY` + plotFlag3) = 0 for normal circle routine that draws in a <br> circular direction <br> `plotLoc`, (`IY` + `plotFlags`) = 1 to draw to the display only <br> `plotLoc`, (`IY` + `plotFlags`) = 0 to draw to display and buffer <br> bufferOnly, (`IY` + plotFlag3) = 1 to draw to buffer only.
    --- Others:      | Pixel coordinates for the center and a point on the circle. Coordinate (0,0) is <br> the pixel in the lower left corner of the display, (x,y). <br> (curGX2) = x coordinate of center <br> (curGY2) = y coordinate of center <br> (curGX) = x coordinate of point on the circle <br> (curGY) = y coordinate of point on the circle
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Circle drawn on the display.
Registers destroyed: | ALL

The graph screen does not have to be displayed. The current window settings have no affect. If `useFastCirc` is used, the flag must be reset by the caller. 

See also: [CircCmd](CircCmd), [DrawCirc2](DrawCirc2) routines
