# GetLToOP1

Copies a list element to `OP1` or `OP1`/`OP2`.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | `HL` = element number to copy <br> `DE` = pointer to start of list's data storage
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = pointer to next element in the list
    --- Flags:       | None
    --- Others:      | `OP1` = list element if a real list <br> `OP1`/`OP2` = list element if a complex list
Registers destroyed: | All
