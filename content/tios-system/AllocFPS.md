# AllocFPS

Allocates space on the Floating Point Stack by specifying a number of nine-byte entries.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | HL = number of entries to allocate
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If no memory error, the new entries are allocated on the end of the FPS. <br> FPST = last new entry allocated.
Registers destroyed: | All

No initialization of the allocated entries is done. See section on Floating Point
Stack.
