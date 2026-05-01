# PushReal

Pushes a new entry onto the FPS and copy the nine-bytes at address `HL` into the new entry. No checks are made on the data that is put onto the stack.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | `HL` = pointer to nine-bytes to push onto the FPS
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = `HL` + 9
    --- Flags:       | None
    --- Others:      | `FPST` = nine-bytes at `HL` pushed onto the stack
Registers destroyed: | ALL

The previous `FPST` is now entry `FPS1`. 

See also: [PushRealO1](PushRealO1), [PushOP1](PushOP1) and the Floating Point Stack section
