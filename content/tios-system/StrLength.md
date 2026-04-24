# StrLength

Returns the length of a zero (0) terminated string residing in RAM.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = pointer to start of zero terminated string, in RAM
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | BC = length of string, not including terminating 0
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | BC
