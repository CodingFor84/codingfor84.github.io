# Mov18B

Copies a short memory block where X = MovXB, where X is the number of bytes.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = start of source block <br> DE = start of destination block
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Block starting at original HL copied to area starting at original DE.
Registers destroyed: | BC, DE, HL
