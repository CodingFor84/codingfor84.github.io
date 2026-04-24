# CloseEditEqu

Returns any unused portion of an edit buffer to memory.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | editOpen,(IY+editFlags) = 1 if edit buffer is open
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Adjusts free RAM pointers.
Registers destroyed: | All

See also: [`CloseEditBufNoR`](CloseEditBufNoR)
