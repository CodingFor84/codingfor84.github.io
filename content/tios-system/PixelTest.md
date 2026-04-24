# PixelTest

Tests a pixel in the graph buffer specified by pixel coordinates without copying the graph to the display.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | FPST = Pixel coordinate's column value, a floating-point number <br> (0 – 94) in full screen and horizontal split <br> (0 – 46) in vertical split <br> FPS1 = Pixel coordinate's row value, a floating-point number <br> (0 – 62) in full screen <br> (0 – 30) in horizontal split <br> (0 – 50) in vertical split <br> See Floating Point Stack section. <br> Pixel coordinate (0,0), (row,col), is the upper left most pixel. <br> None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Z = 1 for point off <br> Z = 0 for point on
    --- Others:      | None
Registers destroyed: | All

### Example

Test on the point specified by pixel coordinates at (5,10).

```asm
LD        BC,5*256+10
;
B_CALL    PixelTest      ; test the point
;
```
