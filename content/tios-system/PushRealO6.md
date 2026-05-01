# PushRealO6

This description covers six entry points that are similar. The description is given for [PushRealO1](PushRealO1). The inputs/outputs are the same for the other five routines replacing `OP1` with either `OP2`, `OP3`, `OP4`, `OP5` or `OP6`.

Pushes a new entry onto the FPS and copy the nine-bytes at `OP1` into the new entry. No checks are made on the data that is put onto the stack.

See also: [PushRealO1](PushRealO1), [PushRealO2](PushRealO2), [PushRealO3](PushRealO3), [PushRealO4](PushRealO4), [PushRealO5](PushRealO5), [PushRealO6](PushRealO6)

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = nine-bytes to push onto the FPS
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `FPST` = nine-bytes at `OP1` pushed onto the stack

The previous `FPST` is now entry `FPS1`. 

See also: [PushReal](PushReal), [PushOP1](PushOP1) and the Floating Point Stack section
