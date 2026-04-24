# IsEditEmpty

Tests if the Edit Buffer is empty. This is accomplished by confirming (editTail) equals (editBtm) AND (editCursor) equals (editTop).

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | editTop, editCursor, editTail and editBtm pointer values must be valid - the edit <br> session must be active.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Z = 1 (edit buffer is empty) <br> = 0 (edit buffer is not empty)
    --- Others:      | None
Registers destroyed: | A, DE, HL

This module is essentially a B_Call to isAtBtm followed by a B_Call to
isAtTop.
Refer to isAtTop, isAtBtm modules for additional operational details.
