# DrawCirc2

Draws a circle given the center and the radius, relative to the current window settings. The current graph screen is not put into the display by this routine. This icircle routine is one of two available, and is the faster of the two.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | plotLoc, (IY + plotFlags) = 1 to draw to the display only <br> plotLoc, (IY + plotFlags) = 0 to draw to display and buffer <br> bufferOnly, (IY + plotFlag3) = 1 to draw to buffer only
    --- Others:      | FPST = radius, a floating-point number <br> FPS1 = Y value of center, a floating-point number <br> FPS2 = X value of center, a floating-point number <br> The center specified is with respect to the current window settings.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Circle is drawn either to the display, the buffer, or both. <br> Inputs are removed from the Floating Point Stack.
Registers destroyed: | All

If a zoom square is not done before using this routine the output circle will
most likely not look circular but skewed in either the X or Y axis direction.
See [`CircCmd`](CircCmd). See Floating Point Stack section.

### Example

Execute a zoom standard and then draw a circle at (0,0) with radius 3.

```asm
B_CALL                ZooDefault    ; standard window
B_CALL                PDspGrph      ; get current graph to the
; display
;
B_CALL                OP1Set0       ; OP1 = 0
RST                   rPushRealO1
RST                   rPushRealO1   ; (0,0) pushed onto FPS
;
B_CALL                OP1Set3       ; radius is 3
RST                   rPushRealO1   ; 3 pushed onto FPS
;
AppOnErr              circerr       ; set up error handler
;
B_CALL                DrawCirc2     ;
;
AppOffErr                           ; remove no error

RET

;
;          come here if error
;
Circerr:
;
```
