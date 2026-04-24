# PopMCplxO1

Pops a complex value from the FPS (FPS1 = real part; FPST = imaginary part). No checks are made on the data that is popped from the stack.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | FPS1 = real part of complex number <br> FPST = imaginary part of complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 contains 9 bytes of data from FPS1 <br> OP2 contains 9 bytes of data from FPST
Registers destroyed: | All

This routine will remove 18 bytes of data from the FPS regardless of the data
type.
See [`PopRealO1`](PopRealO1), [`PopOP1`](PopOP1). See the Floating Point Stack section.
