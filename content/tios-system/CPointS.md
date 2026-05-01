# CPointS

Turns on, turns off or inverts a point in the display specified by graph coordinates. The point is plotted according to the current window settings: `Xmin`, `Xmax`, `Ymin`, `Ymax`.

This routine should only be used to draw points in reference to the window settings.

[IPoint](IPoint) can be used to draw points by defining points with pixel coordinates, which causes a faster draw.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `ACC` = what to do <br> 0: turn point off <br> 1: turn point on <br> 2: invert point
    --- Flags:       | G-T and HORIZ split screen modes will affect how this routine maps the <br> coordinates specified. To avoid this, turn off the split screen modes. <br> See [ForceFullScreen](ForceFullScreen). <br> `grfSplit`, (`IY` + `sGrFlags`)       = 1 if horizontal split mode set <br> `vertSplit`, (`IY` + `sGrFlags`)      = 1 if graph-table split mode set <br> `grfSplitOverride`, (`IY` + `sGrFlags`) = 1 to ignore split modes <br> `plotLoc`, (`IY` + `plotFlags`)       = 1 to draw to the display only <br> = 0 to draw to display and `plotSScreen` <br> buffer <br> bufferOnly, (`IY` + plotFlag3)    = 1 to draw to `plotSScreen` buffer only
    --- Others:      | `FPS1` -- `X` Coordinate of point <br> `FPST` -- `Y` Coordinate of point
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL

This routine does not copy the graph buffer to the screen or invoke a regraph if needed. Use [PDspGrph](PDspGrph) to make sure the graph in the screen is valid.

### Example

Draw a point in the graph window at coordinates (1.5,3)

```asm
    LD HL,Point_1             ; point to (1.5,3)
                              ; in ROM
    B_CALL Mov9OP1OP2         ; OP1 = 1.5 OP2 = 3
    B_CALL PushMCplxO1        ; push OP1 and then
                              ; OP2 onto the FPS

    LD A,1                    ; turn on
    B_CALL CPointS            ; draw the point
    RET
Point_1:
    DB 0,80H,15H,0,0,0,0,0,0  ; 1.5
    DB 0,80H,30H,0,0,0,0,0,0  ; 3
```
