# CircCmd

Displays the current graph screen and draws a circle on the graph screen given the center and the radius, relative to the current window settings.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | `useFastCirc`, (`IY` + plotFlag3) = 1 for fast circle routine that draws the circle in <br> sections simultaneously <br> `useFastCirc`, (`IY` + plotFlag3) = 0 for normal circle routine that draws in a <br> circular direction <br> bufferOnly, (`IY` + plotFlag3) = 1 if draw to the backup buffer `plotSScreen`, not <br> to the display
    --- Others:      | `FPST` = radius, a floating-point number <br> `FPS1` = `Y` value of center, a floating-point number <br> `FPS2` = `X` value of center, a floating-point number <br> The center specified is with respect to the current window settings.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current graph, and point operation are drawn to the screen and the graph <br> backup buffer, `plotSScreen`. <br> Inputs are removed from the Floating Point Stack.
Registers destroyed: | ALL

If a zoom square is not done before using this routine the output circle will most likely not look circular but skewed in either the `X` or `Y` axis direction. If `useFastCirc` is used, the flag must be reset by the caller.

### Example

Execute a zoom standard and then draw a circle at (0,0) with radius 3 using the alternate fast circle draw.

```asm
    B_CALL ZooDefault               ; standard window
    B_CALL OP1Set0                  ; OP1 = 0
    RST rPushRealO1
    RST rPushRealO1                 ; (0,0) pushed
                                    ; onto FPS

    B_CALL OP1Set3                  ; radius is 3
    RST rPushRealO1                 ; 3 pushed onto
                                    ; FPS

    SET useFastCirc,(IY+plotFlag3)  ; fast circle
                                    ; routine

    AppOnErr ClrFlag                ; set up error
                                    ; handler to clear
                                    ; fast circle flag

    B_CALL CircCmd

    AppOffErr                       ; remove no error

    RES useFastCirc,(IY+plotFlag3)  ; reset flag
    RET


                                    ; come here if error

ClrFlag:
    RES useFastCirc,(IY+plotFlag3)  ; reset flag

    B_JUMP JErrorNo                 ; continue on with
                                    ; system error
                                    ; handle
```
