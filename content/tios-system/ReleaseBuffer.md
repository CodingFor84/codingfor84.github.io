# ReleaseBuffer

Deletes numeric edit buffer.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

After evaluation and an edit buffer is no longer needed, it is important to delete
that buffer so that it doesn't take up unnecessary RAM.
This routine can be included as part of an evaluation routine (if the buffer does
not need to be redisplayed or edited), or as part of a putaway routine as you
are leaving a context and returning back to the system.
See [`CloseEditBufNoR`](CloseEditBufNoR) for example.
