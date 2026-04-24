# CpyToFPS2

Copies nine-bytes from RAM/ROM to FPS2, Floating Point Stack top entry -2.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | DE = address of nine-bytes to copy to FPS2
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = input DE + 9 <br> DE = pointer to FPS1 entry
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

See Floating Point Stack documentation.
