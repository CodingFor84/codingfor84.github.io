# GetMToOP1

Copies an element from a matrix to OP1.

--|--
Category:            | Matrix
Inputs:              ||
    --- Registers:   | BC = element to get, row,col <br> DE = pointer to start of matrix's data storage
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = pointer to next element in the same row, or the start of the next row of <br> the matrix.
    --- Flags:       | None <br> Other:     OP1 = matrix element, floating-point number
    --- Others:      | None
Registers destroyed: | All
