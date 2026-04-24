# DeallocFPS

Removes space in nine-byte chunks from the Floating Point Stack.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = number of chunks to remove
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | FPS (Floating Point Stack top) decreased by HL  9
Registers destroyed: | DE, HL

No values are removed from the deallocated space.
