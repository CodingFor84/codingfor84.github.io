# DispEOL

Displays edit buffer to End of Line.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | editBuffer pointers
Outputs:             ||
    --- Registers:   | Display modified
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | AF, BC, DE, HL

Displays buffer from editTail to editBtm or until the end of the line is reached. If
the buffer is finished before reaching the end of line, then [`EraseEOL`](EraseEOL) is called
to erase to the end of the line. Current curCol value is saved and restored by
this routine; it is not modified. Since this routine only displays to the end of the
current line, curRow is not modified.
