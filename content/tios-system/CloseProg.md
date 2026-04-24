# CloseProg

This routine is used after [`EditProg`](EditProg) to return unused RAM back to free RAM. The size bytes of the variable are updated by this routine. An application should not update them.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | Each of these are two-bytes: <br> (iMathPtr1) = pointer to the start of the variables data storage area <br> (iMathPtr2) = pointer to the byte following the variable data, this will be used <br> to calculate the new size of the variable <br> (iMathPtr3) = pointer to the byte AFTER the last byte of free RAM inserted <br> (iMathPtr4) = size of RAM block moved to allow the RAM to be inserted <br> DO NOT CHANGE THIS VALUE.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | The variable's size is changed. Unused RAM returned to free RAM. Normal <br> allocating and deallocating of RAM can resume.
Registers destroyed: | All
