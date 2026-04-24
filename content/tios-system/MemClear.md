# MemClear

Clears a memory block (to 00h's).

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | BC = number of bytes in block <br> HL = address of first byte in memory block
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Memory block cleared
Registers destroyed: | A, BC, DE, HL

BC must be > 1

### Example

TBD
