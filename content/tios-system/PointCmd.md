# PointCmd

Displays the current graph screen and executes one of the following point operations: Turn Off Turn On Change (invert) The point is defined by graph coordinates with respect to the current range settings. The point does not need to be on the screen, and if it is not, then nothing will be drawn. Same as TI-83 Plus instructions Pt-On(, Pt-Off(, Pt-Change(.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | ACC = point command <br> 0 = On <br> 1 = Off <br> 2 = Change
    --- Flags:       | graphDraw, (IY + graphFlags) = 1 if current graph is dirty and needs to be <br> redrawn <br> = 0 if graph buffer is up to date and is copied to <br> the screen <br> bufferOnly, (IY + plotFlag3) = 1 if draw to the backup buffer plotSScreen, not <br> to the display
    --- Others:      | Bit 5 of RAM location (OP1 + 2) MUST = 0 <br> FPST = Y coordinate of the point, a floating-point number <br> FPS1 = X coordinate of the point, a floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current graph and point operation are drawn to the screen and the graph <br> backup buffer plotSScreen. <br> Inputs are removed from the Floating Point Stack.
Registers destroyed: | All
RAM used:            | OP1 – OP6

Errors can be generated during the draw. See Error Handlers section. See
[`CPoint`](CPoint), [`CPointS`](CPointS), and [`IPoint`](IPoint) for point commands without graphing.

### Example

Invert point at coordinate (1.5,2)

```asm
LD           HL,fp_1p5       ;
B_CALL       Mov9ToOP1       ; OP1 = X coordinate, 1.5
B_CALL       PushRealO1      ; to FPS
;
B_CALL       OP1Set2         ; OP1 = Y coordinate, 2, resets
; bit 5 (OP1 + 2)
B_CALL       PushRealO1      ; to FPS
;
LD           A,2             ; command to invert
B_CALL       PointCmd        ; copy graph to screen and
; invert point
;
```
