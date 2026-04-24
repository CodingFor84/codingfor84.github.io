# CpyToFPST

Copies nine-bytes from RAM/ROM to FPST, Floating Point Stack top entry.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | DE = address of nine-bytes to copy to FPST
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = input DE + 9 <br> DE = (FPS), next free byte on the stack
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

See Floating Point Stack documentation.
