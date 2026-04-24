# EnoughMem

Checks if an imputed amount of RAM is available. This routine will also attempt to free RAM that is taken by temporary variables that have been marked dirty but not yet deleted.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = amount of RAM to check for being available
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = amount of RAM to check for being available
    --- Flags:       | CA = one (set) if there is insufficient RAM available
    --- Others:      | None
Registers destroyed: | All
RAM used:            | None

No error is generated.
See [`MemChk`](MemChk).
