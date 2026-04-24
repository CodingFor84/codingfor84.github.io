# AllocFPS1

Allocates space on the Floating Point Stack by specifying a number of bytes, THIS MUST BE A MULTIPLE OF NINE.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | HL = number of bytes to allocate -- a multiple of nine.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If no memory error, the new entries are allocated on the end of the FPS. <br> FPST = last new entry allocated.
Registers destroyed: | All

No check is made for the number of bytes being a multiple of nine. No
initialization of the allocated entries is done. See section on Floating Point
Stack.
