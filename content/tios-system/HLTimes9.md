# HLTimes9

Multiplies `HL` by nine.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | `HL` = multiplicand
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = `HL` * 9 modulo 65536
    --- Flags:       | `CA` (carry) = 1: answer larger than 65535 <br> `CA` (carry) = 0: answer less than 65535
    --- Others:      | None
Registers destroyed: | `BC`

