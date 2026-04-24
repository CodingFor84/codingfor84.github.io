# MemSet

Sets a memory block to a given value.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | A = value to set all bytes in memory block <br> BC = number of bytes in block <br> HL = address of first byte in memory block
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Memory block set
Registers destroyed: | BC, DE, HL

BC must be > 1

### Example

TBD
