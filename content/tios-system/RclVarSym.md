# RclVarSym

Recalls the contents of variable A - `Z` or THETA.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = name of variable to recall
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | System error if variable does not exist. <br> If a variable other than `A` - `Z` or `THETA`, then nothing is done. <br> `OP1` = contents of variable if [RealObj](RealObj) <br> `OP1`/`OP2` = contents of variable if [CplxObj](CplxObj)
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP2`
