# PopRealO6

This description covers six entry points that are similar. The description is given for [`PopRealO1`](PopRealO1). The inputs/outputs are the same for the other five routines replacing OP1 with either OP2, OP3, OP4, OP5 or OP6. Pops the last entry FPST, off of the FPS to OP1. No matter what the data in FPST is, only nine (9) bytes are popped off of the stack.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | The nine-byte entry FPST is removed from the FPS and copied to the <br> nine-bytes starting at address OP1.

The entry is removed from the FPS shrinking the size of the FPS by
nine-bytes. See [`PopOP1`](PopOP1). See the Floating Point Stack section.
