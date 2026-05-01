# StMatEl

Stores an element to a matrix. Convert matrix or element to complex if necessary.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `BC` = column number <br> `DE` = row number
    --- Flags:       | None
    --- Others:      | `OP1` = existing matrix variable name <br> `FPST` = value to store (real or complex)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `graphDraw` set if graph reference flag was on.
    --- Others:      | `OP1` = value originally on FP stack <br> `FPST` was popped, value no longer on `FPST` <br> Value was stored to the matrix
Registers destroyed: | All
