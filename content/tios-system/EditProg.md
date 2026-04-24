# EditProg

This routine will insert all of free RAM into a Program, Equation, or AppVar. The intent is for the variable to be able to be edited without having to continuously allocate and deallocate memory. Once the edit is completed, a call to [`CloseProg`](CloseProg) is made to return what is not used back to free RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | DE = pointer to start of variables data storage area
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Each of following are two-bytes: <br> (iMathPtr1)   = pointer to the start of the variables data storage area. <br> THIS MUST STAY INTACT WHILE THE EDIT IS IN SESSION. <br> (iMathPtr2)   = pointer to the byte following the variable data. This is the next <br> location the data area can grow into. <br> (iMathPtr3)   = pointer to the byte AFTER the last byte of free RAM inserted. <br> The data being input cannot be written into this RAM location. <br> (iMathPtr4)   = size of RAM block moved to allow the RAM to be inserted. <br> DO NOT CHANGE THIS VALUE.
Registers destroyed: | All

The application can must change the pointer value in (iMathPtr2) as the
variables data size grows or shrinks. This value is needed by the close routine.
No memory allocation/deallocation can be done in this state.
Contents of variables may by copied or changed, but not their sizes.
The Floating Point Stack may be copied to/from, but not grown or shrunk.
The hardware stack may change, calls, RET, push, and pop.
