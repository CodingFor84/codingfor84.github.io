# Exch9

Exchanges (swaps) two nine-byte blocks of memory.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `DE` = address of start of one nine-byte block <br> `HL` = address of start of second nine-byte block
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Nine bytes originally at `DE` are now at original `HL` <br> Nine bytes originally at `HL` are now at original `DE`
Registers destroyed: | `A`, `BC`, `DE`, `HL`

None
