# CSub

Subtracts two complex numbers.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = second argument <br> `FPS1`/`FPST` = first argument
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = complex result (first argument) - (second argument)
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP3`

First argument is removed from the FPS (Floating Point Stack).

### Example

Assume that variable `X` and `Y` both have complex values. Recall the contents and subtract `Y` from X, such that `OP1`/`OP2` = `X` - `Y` 
```asm
    B_CALL RclX         ; OP1/OP2 = complex value of X


                        ; This next call pushes OP1 the real part of the complex #, onto FPST;
                        ; then pushes OP2, the imaginary part, onto the FPST which pushes the
                        ; real part to FPS1 position.

                        ; FPS1 = 1st argument real part
                        ; FPST = 1st argument imaginary part

    B_CALL PushMCplxO1  ; push 1st argument on FPS, X

    B_CALL RclY         ; OP1/OP2 = complex value of Y

    B_CALL CSub         ; OP1/OP2 = result X  Y, FPS
                        ; is cleaned
```
