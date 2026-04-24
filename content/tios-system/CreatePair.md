# CreatePair

Creates a pair of parametric graph equations. There should never be a situation where only 1 of a pair of parametric equations is created without the other. This routine will check that there is enough memory to create both equations before creating any.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = size to create the equation specified in OP1, either xt or yt. The member <br> of the pair not specified will be created empty.
    --- Flags:       | None
    --- Others:      | OP1 = pair member name to create with the specified size
Outputs:             ||
    --- Registers:   | HL = size of pair member specified
    --- Flags:       | None
    --- Others:      | OP1 = pair member name specified <br> OP4 = pair member name not specified
Registers destroyed: | OP1 and OP2

Memory error if not enough free RAM to create the pair.
If xt# is specified then yt# is created empty. If yt# is specified then xt# is
created empty.
No checks are made for duplicate or valid names. No initialization is done,
assume random. See section on Creating Variables.

### Example

Create parametric pair of equations xt1 and yt1, yt1 at size 50.

```asm
LD           HL,yt1name
RST          rMov9ToOP1  ; OP1 = name
;
LD           HL,50
B_CALL       CreatePair  ; if returns then variables
; created
; OP1 = yt1, OP4 = xt1, HL = 50

yt1name:         DB           EquObj,tVarEqu,ty1t,0,0
```
