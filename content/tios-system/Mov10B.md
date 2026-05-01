# Mov10B

Copies a short memory block where `X` = MovXB, where `X` is the number of bytes.

See also: [Mov7B](Mov7B), [Mov8B](Mov8B), [Mov9B](Mov9B), [Mov10B](Mov10B), [Mov18B](Mov18B)

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | `HL` = start of source block <br> `DE` = start of destination block
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Block starting at original `HL` copied to area starting at original `DE`.
Registers destroyed: | `BC`, `DE`, `HL`
