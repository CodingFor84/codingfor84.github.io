# IsA2ByteTok

Determines if token in A is a one or two byte token.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | A = First byte of token
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | Z = 1 if A is the first byte of a two byte token <br> Z = 0 if A is not a two byte token.
    --- Others:      | None
Registers destroyed: | None

The two byte token identifiers are: t2ByteTok, tVarStrng, tGFormat, tVarSys,
tVarOut, tVarGBD, tVarPict, tVarEqu, tVarLst, and tVarMat.
