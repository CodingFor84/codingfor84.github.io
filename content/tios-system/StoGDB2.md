# StoGDB2

Stores the current graph mode settings and equations into a system graph database variable.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = graph database name to store to
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | GDB created or modified
Registers destroyed: | All
RAM used:            | (ioData) buffer used to store name temporarily.

This creates the graph database if it did not exist already. If it did exist, it is
resized to fit the size of the variables to be stored.
