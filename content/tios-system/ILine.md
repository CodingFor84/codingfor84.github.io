# ILine

Draws a line between two-pixel points defined by their pixel coordinates.

The line drawn can be on, off, or inverted.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `X` = column <br> `Y` = row <br> `B` -- `X` Coordinate of first point -- 0...94 (95) see above <br> `C` -- `Y` Coordinate of first point -- 1(0)...63 <br> `D` -- `X` Coordinate of second point -- 0...94 (95) <br> `E` -- `Y` Coordinate of second point -- 1(0)...63 <br> `H` -- Type of line to draw <br> 0 -- Set points to light, on-line <br> 1 -- Set points to dark <br> 2 -- Invert points (XOR operation)
    --- Flags:       | `fullScrnDraw`, (`IY` + apiFlg4) =    1 to use column 95 and row 0 <br> `plotLoc`, (`IY` + `plotFlags`)    = 1 to draw to the display only <br> = 0 to draw to display and `plotSScreen` buffer <br> bufferOnly, (`IY` + plotFlag3) = 1 to draw to `plotSScreen` buffer only
    --- Others:      | coordinates (0,0). <br> The system graphing routines do not normally draw in the last column and the <br> bottom row of the screen, column 95 and row 0. <br> This routine can be made to use column 95 and row 0 by setting the flag: <br> `fullScrnDraw`, (`IY` + apiFlg4) <br> The graph window is defined with the lower left corner of the display to be pixel <br> None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Line drawn where specified.
Registers destroyed: | ALL registers are preserved.

If the draw is going to the buffer, then the contents of the buffer are used to draw the line and copied to the screen. G-T and HORIZ split-screen modes affect how this routine maps the coordinates specified. To avoid this. turn off the split-screen modes. See [ForceFullScreen](ForceFullScreen). No clipping, `X`, `Y` points assumed to be defined on the screen.

### Example

Erase a line in the display only, between pixel coordinates (25,30) and (62,50).

```asm
    LD BC,25*256+30             ; 1st point, B=25,
                                ; C=30
    LD DE,62*256+50             ; 2nd point, D=62,
                                ; E=50

    SET plotLoc,(IY+plotFlags)  ; display only

    LD H,0                      ; signal turn pixels
                                ; off
    B_CALL ILine                ; draw the line
```
