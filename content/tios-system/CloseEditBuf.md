# CloseEditBuf

Close and deletes edit buffer without parsing.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | editOpen, (IY + editFlags) set if open
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Adjusts free RAM pointers
Registers destroyed: | All

See [`CloseEditBufNoR`](CloseEditBufNoR) for example.
