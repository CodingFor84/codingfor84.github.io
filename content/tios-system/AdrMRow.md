# AdrMRow

Computes the RAM address of the start of a row of a matrix.

--|--
Category:            | Matrix
Inputs:              ||
    --- Registers:   | DE = pointer to start of matrix's data storage, output of [`FindSym`](FindSym) <br> B = row to compute address of <br> Matrix Element (1,1) is checked for real or complex data type to determine if <br> the matrix is real or complex. <br> Do not use this routine on a matrix that does not have element (1,1) initialized.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = pointer in RAM to start of desired element
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

This routine does not check to see if the row address requested is within the
current dimension of the matrix. See [`AdrMEle`](AdrMEle) routine.
