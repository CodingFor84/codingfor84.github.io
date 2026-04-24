# CpyToFPS3

Copies nine-bytes from RAM/ROM to FPS3, Floating Point Stack top entry -3.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | DE = address of nine-bytes to copy to FPS3
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = input DE + 9 <br> DE = pointer to FPS2 entry
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

See Floating Point Stack documentation.
