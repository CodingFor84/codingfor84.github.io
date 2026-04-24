# DeallocFPS1

Removes space in bytes from the Floating Point Stack.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | DE = number of bytes to remove
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | FPS (Floating Point Stack top) decreased by HL
Registers destroyed: | HL

No values are removed from the deallocated space.
