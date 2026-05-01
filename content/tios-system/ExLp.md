# ExLp

Exchanges blocks of memory of up to 256 bytes.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | B = number of bytes; 0 = 256 <br> `DE` = address of start of one nine-byte block <br> `HL` = address of start of second nine-byte block
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Block originally at `DE` is now at original `HL` <br> Block originally at `HL` is now at original `DE`
Registers destroyed: | `A`, `BC`, `DE`, `HL`

None
