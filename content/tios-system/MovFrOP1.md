# MovFrOP1

Copies `OP1` (nine bytes) to another RAM location.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | `DE` = pointer to destination of move
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `HL` = `OP1` + 9 <br> `DE` = `DE` + 9 <br> `OP1` copied to (`DE`)
Registers destroyed: | ALL but `ACC`
