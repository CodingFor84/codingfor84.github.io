# CpyToFPS1

Copies nine-bytes from RAM/ROM to FPS1, Floating Point Stack top entry -1.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | DE = address of nine-bytes to copy to FPS1
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = input DE + 9 <br> DE = pointer to FPST entry
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

See Floating Point Stack documentation.
