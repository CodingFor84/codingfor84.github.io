# CleanAll

Deletes all temporary variables from RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Temporary variables are all deleted
Registers destroyed: | All

This routine should only be used when there are no temporary variables that
exist and are still being used. See the Temporary Variables section in
Chapter 2 for further information. See the [`ParseInp`](ParseInp) and [`MemChk`](MemChk) routines.
