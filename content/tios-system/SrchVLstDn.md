# SrchVLstDn

Searches the I/O var list in the backward/forward direction, next lower alphabetically, and by type in the following order: PROGRAM,ProtPtrg     05h,06h DATABASE             08h PICTURE              07h LIST,Clist           01h,0Dh MATRIX               02h YVARS                03h AppVars              15h Group                17h WINDOW               0Bh ZSTO                 0Ch TABLE RANGE          0Dh REAL                 00h Cplx                 0Ch String               04h Apps                 14h

See also: [SrchVLstDn](SrchVLstDn), [SrchVLstUp](SrchVLstUp)

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `OP1` = last name and type found in variable format
    --- Flags:       | inGroup, (`IY` + `groupFlags`) should be reset <br> inDelete, (`IY` + `ioDelFlag`) should be reset
    --- Others:      | (varClass) should be set to 9 to search through the entire list.
Outputs:             ||
    --- Registers:   | `HL` = pointer to symbol table entry if found
    --- Flags:       | `CA` (carry) = 0 if found <br> `CA` (carry) = 1 if did not find anything
    --- Others:      | `OP1` = var format of next variable if found
Registers destroyed: | ALL registers

This calls [FindAlphaUp](FindAlphaUp)/[FindAlphaDn](FindAlphaDn) to find variables within each variable type.
