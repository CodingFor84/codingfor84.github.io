# StoAns

Stores `OP1` to Ans variable.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`[,`OP2`] = value if real [complex] <br> Otherwise `OP1` = name of variable that contains the data to store into Ans
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Data stored if possible <br> `OP1`[,`OP2`] = original contents if real[complex] <br> else `OP1` = Ans variable name
Registers destroyed: | FPS, `OP1`, `OP2`, `OP4`

If input was a parser temporary ($P) variable, it is marked dirty (to be deleted by memory management). A memory error occurs if there is not enough room to store the value. Ans is the same system variable that is found by pressing <kbd>2nd</kbd> <kbd>Ans</kbd> on the calculator keyboard. Use [RclAns](RclAns) to recall the contents of Ans.
