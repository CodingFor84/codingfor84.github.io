# CLineS

Draws a line between two points specified by graph coordinates. The line is plotted according to the current window settings `Xmin`, `Xmax`, `Ymin`, `Ymax`.

The points do not need to lie within the current window settings this routine will clip the line to the screen edges if any portion of the line goes through the current window settings.

This routine should only be used to draw lines in reference to the window settings.

[ILine](ILine) can be used to draw lines by defining points with pixel coordinates, which will be a faster draw.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `FPS2` -- Y1-coordinate <br> `FPS3` -- X1-coordinate <br> `FPST` -- Y2-coordinate <br> `FPS1` -- X2-coordinate
    --- Flags:       | `plotLoc`, (`IY` + `plotFlags`)     = 1 to draw to the display only <br> = 0 to draw to display and `plotSScreen` buffer <br> bufferOnly, (`IY` + plotFlag3) = 1 to draw to `plotSScreen` buffer only <br> G-T and HORIZ split screen modes will affect how this routine maps the <br> coordinates specified. To avoid this turn off the split screen modes. <br> See [ForceFullScreen](ForceFullScreen). <br> `grfSplit`, (`IY` + `sGrFlags`)         = 1 if horizontal split mode set <br> `vertSplit`, (`IY` + `sGrFlags`)        = 1 if graph-table split mode set <br> `grfSplitOverride`, (`IY` + `sGrFlags`) = 1 to ignore split modes
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP6`

This routine does not copy the graph buffer to the screen or invoke a regraph if needed. Use [PDspGrph](PDspGrph) to make sure the graph in the screen is valid.

### Example

```asm
                              ; Draw a line between
                              ; the points (1.5,3)
                              ; & (4,6):
    LD HL,Point_1             ; point to (1.5,3) in
                              ; ROM
    B_CALL Mov9OP1OP2         ; OP1 = 1.5 OP2 = 3
    B_CALL PushMCplxO1        ; push OP1 and then
                              ; OP2 onto the FPS

    LD HL,Point_2             ; point to (4,6) in
                              ; ROM
    B_CALL Mov9OP1OP2         ; OP1 = 4 OP2 = 6
    B_CALL PushMCplxO1        ; push OP1 and then
                              ; OP2 onto the FPS

    B_CALL CLineS             ; draw the line
    RET
Point_1:
    DB 0,80h,15h,0,0,0,0,0,0  ; 1.5
    DB 0,80h,30h,0,0,0,0,0,0  ; 3
Point_2:
    DB 0,80h,40h,0,0,0,0,0,0  ; 4
    DB 0,80h,60h,0,0,0,0,0,0  ; 6
```
