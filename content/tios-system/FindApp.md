# FindApp

Searches for an application that may be stored in Flash ROM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = name of application to search for
Outputs:             ||
    --- Registers:   | `A` = ROM page application starts on if found
    --- Flags:       | `CA` (carry) = 0 if application exists <br> `CA` (carry) = 1 if application does not exist
    --- Others:      | None
Registers destroyed: | ALL
RAM used:            | appSearchPage (two-bytes)
