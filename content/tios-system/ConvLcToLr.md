# ConvLcToLr

Converts an existing complex list variable to a real list variable.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = name of complex list variable to convert
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Error if the list was undefined. <br> OP1 = name of list with type set to ListObj. The imaginary part of each <br> element is deleted and the data storage area is compressed. All symbol <br> table pointers are updated.
Registers destroyed: | All

Do not use this routine if the input list is already a real list.
