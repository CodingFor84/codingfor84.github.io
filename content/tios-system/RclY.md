# RclY

Recalls the contents of variable `Y` if it exists.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | System error if `Y` does not exist. <br> `OP1` = contents of `Y` if [RealObj](RealObj) <br> `OP1`/`OP2` = contents of `Y` if [CplxObj](CplxObj)
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP2`
