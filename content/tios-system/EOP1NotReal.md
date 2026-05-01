# EOP1NotReal

Tests object in `OP1` to be a real data type. If it is not, then jump to the system error DATA TYPE.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (`OP1`) = objects data type byte
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Error if not `OP1` -- it does not have the data type [RealObj](RealObj).
Registers destroyed: | `A`
