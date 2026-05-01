# PopReal

Pops the last entry `FPST`, off of the FPS to an input RAM location. No matter what the data in `FPST` is only nine (9) bytes are popped off of the stack.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | `DE` = pointer to RAM location to pop `FPST` into
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `DE` = `DE` + 9
    --- Flags:       | None
    --- Others:      | The nine-byte entry `FPST` is removed from the FPS and copied to the <br> nine-bytes starting at address `DE`.
Registers destroyed: | ALL but the `ACC`

The entry is removed from the FPS shrinking the size of the FPS by nine-bytes. See the Floating Point Stack section.
