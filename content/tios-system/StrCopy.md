# StrCopy

Copy a null-terminated string in memory.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = starting address of source string <br> DE = starting address of destination
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A, DE, HL

This is like a C language StrCpy() function.
When complete:
?           HL is left pointing to the null terminator of the source string.
?           DE is left pointing to the null terminator of the destination string.
