# LineCmd

Displays the current graph screen and draws a line defined by two points. These points are graph coordinates with respect to the current range settings. They do not have to be points on the screen. If they are not on the screen the line will still be drawn if it passes through the screen with the current range settings. Same as TI-83 Plus instruction Line(.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1 if current graph is dirty and needs to be <br> redrawn <br> = 0 if graph buffer is up to date and is copied to <br> the screen <br> bufferOnly, (IY + plotFlag3) = 1 if draw to the backup buffer plotSScreen, not <br> to the display
    --- Others:      | points (X1, Y1) (X2, Y2), all are floating-point numbers <br> FPST = Y2 COORDINATE <br> FPS1 = X2 COORDINATE <br> FPS2 = Y1 COORDINATE <br> FPS3 = X1 COORDINATE <br> See Floating Point Stack section.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current graph and line are drawn to the screen and the graph backup buffer, <br> plotSScreen. <br> Inputs are removed from the Floating Point Stack.
Registers destroyed: | All
RAM used:            | OP1 – OP6

Errors can be generated during the draw. See Error Handlers section. See
[`CLine`](CLine) and [`ILine`](ILine) to draw lines without graphing. See section on Floating Point
Stack.

### Example

Draw a line on the current graph screen between (1,2) and (3,4)

```asm
B_CALL       OP1Set1         ; OP1 = X1
B_CALL       PushRealO1      ; to FPS
;
B_CALL       Plus1           ; OP1 = OP1 + 1, = Y1
B_CALL       PushRealO1      ; to FPS
;
B_CALL       Plus1           ; OP1 = OP1 + 1, = X2
B_CALL       PushRealO1      ; to FPS
;
B_CALL       Plus1           ; OP1 = OP1 + 1, = Y2
B_CALL       PushRealO1      ; to FPS
;
B_CALL       LineCmd         ; copy graph to screen and
; draw line
;
```
