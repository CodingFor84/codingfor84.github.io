# ClrTxtShd

Clears the textShadow buffer.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | textShadow set to spaces.
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | BC, DE, HL

[`ClrScrn`](ClrScrn) falls into this routine which zeros out 128 bytes starting at
textShadow (one byte for each 5 x 7 screen position (8 rows x16 columns)).
