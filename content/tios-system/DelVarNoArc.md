# DelVarNoArc

Deletes variable from RAM. No archive checking performed.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = pointer to symbol table entry of variable to delete <br> DE = data pointer to data
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | [`Regraph`](Regraph) flag set if varGraphRef flag of symbol was set.
    --- Others:      | None
Registers destroyed: | All

See [`DelVar`](DelVar) for more information.
This routine should only be called if you are sure that your variable will never
be archived. Generally, it is better to use the [`DelVarArc`](DelVarArc) or [`DelVar`](DelVar) routines.
Variable's symbol entry and data are deleted.
Graph is marked dirty if variable was used during graphing.
All global memory pointers are adjusted.
Error if the variable resides in the archive.

### Example

```asm
; Delete the variable 'A' if it exists:
LD       HL,Aname
RST      rMov9ToOP1          ; OP1 = variable a
;
B_CALL   FindSym             ; look up
JR       C, Deleted          ; jump if variable is not
; created
;
B_CALL   DelVarNoArc
Deleted:
Aname:
DB       RealObj,'A',0,0
```
