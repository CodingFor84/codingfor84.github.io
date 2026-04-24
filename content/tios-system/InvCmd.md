# InvCmd

Displays the current graph screen and draws a function along the Y-axis. The equation is evaluated with respect to X, but the value of X will range between Ymin and Ymax, and the result of each evaluation will be the X coordinate, and the Y coordinate will be the value of X. It is the same as switching X and Y, and having Y be the independent variable. But it is important to write the expression in terms of X. Same as TI-83 Plus instruction DrawInv.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | graphDraw, (IY + graphFlags) = 1 if current graph is dirty and needs to be <br> redrawn <br> = 0 if graph buffer is up to date and is copied <br> to the screen <br> bufferOnly, (IY + plotFlag3) = 1 if draw to the backup buffer plotSScreen, not <br> to the display
    --- Others:      | FPST = name of equation to evaluate and draw
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current graph and function are drawn to the screen and the graph backup <br> buffer, plotSScreen. <br> FPST = name of equation drawn, this must be cleaned by the calling routine.
Registers destroyed: | All
RAM used:            | OP1 – OP6

Errors can be generated during the draw -- see Error Handlers section.
See section on Floating Point Stack.

### Example

Draw Y1 on the graph screen along the Y-axis.

```asm
LD          HL,Y1name
B_CALL      Mov9ToOP1     ; OP1 = Y1
B_CALL      PushRealO1    ; push Y1 into FPST
;
B_CALL      InvCmd        ; draw
;
B_CALL      PopRealO1     ; clean Y1 off of FPS
;
```
