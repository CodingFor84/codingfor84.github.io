# DelVarArc

Deletes a variable from RAM or the archive.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = pointer to symbol table entry of variable to delete <br> DE = pointer to start of data for variable <br> B = archived status <br> 0 = RAM otherwise the ROM page in Flash for the variable
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Variable's symbol entry and data deleted if in RAM, otherwise the symbol table <br> entry is only deleted and the variable data is marked for deletion on the next <br> garbage collection. <br> Graph is marked dirty if variable was used during graphing. <br> All global memory pointers are adjusted.
Registers destroyed: | All

See [`DelVar`](DelVar) and [`DelVarNoArc`](DelVarNoArc) routines.
