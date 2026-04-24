# StoN

Stores OP1 to sequence variable n.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = a real number, positive integer
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Sets chkDelPtr3 = system table pointer <br> Sets chkDelPtr1 = data pointer
Registers destroyed: | All
RAM used:            | OP1, OP2, OP4

This does not store to variable N.
This will store to the system variable n used in Sequence graphing.
To recall, see [`RclN`](RclN).
