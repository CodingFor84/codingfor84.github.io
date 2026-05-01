# RclX

Recalls the contents of variable `X` if it exists.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | System error if `X` does not exist. <br> `OP1` = contents of `X` if [RealObj](RealObj) <br> `OP1`/`OP2` = contents of `X` if [CplxObj](CplxObj)
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP2`
