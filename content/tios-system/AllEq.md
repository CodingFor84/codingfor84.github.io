# AllEq

Select or deselect all graph equations in the current graph mode.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | ACC = 3 to select all equations in the current graph mode <br> = 4 to deselect all equations in the current graph mode
    --- Flags:       | Current graph mode: IY + grfModeFlags = flag byte
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | All graph equations for the current mode are selected or deselected.
Registers destroyed: | All
RAM used:            | OP1, OP2
