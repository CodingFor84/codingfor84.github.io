# RclN

Recalls the contents of variable N if it exists.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | System error if N does not exist. <br> `OP1` = contents of N if [RealObj](RealObj) <br> `OP1`/`OP2` = contents of N if [CplxObj](CplxObj)
Registers destroyed: | All
RAM used:            | `OP1` - `OP2`
