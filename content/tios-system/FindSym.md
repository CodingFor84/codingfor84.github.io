# FindSym

Searches the symbol table structure for a variable. This search routine is used to find variables that are not programs, AppVar, or Groups. See [`ChkFindSym`](ChkFindSym). This is used to determine if a variable is created and also to return pointers to both its symbol table entry and data storage area. This will also indicate whether or not the variable is located in RAM or has been archived in Flash ROM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | (OP1 + 1) to (OP1 + 6) = variable name <br> See documentation on variable naming conventions.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | CA flag = 1 if symbol was not found <br> = 0 if symbol was found <br> If symbol is found, additional outputs are: <br> ACC lower 5 bits  = data type <br> ACC upper 3 bits  = system flags about variable. Mask via "AND" with a <br> value of 1Fh to obtain data type only. <br> B              = 0 if variable is located in RAM else variable is archived <br> B              = ROM page located on <br> If variable is archived then its data cannot be accessed directly, it <br> must be unarchived first. <br> HL             = pointer to the start of the variables symbol table entry <br> DE             = pointer to the start of the variables data area if in RAM
    --- Flags:       | None
    --- Others:      | OP1 = variable name
Registers destroyed: | All

This will not find system variables that are preallocated in system RAM such
as Xmin, Xmax etc. Use [`RclSysTok`](RclSysTok) to retrieve their values.
This will not find applications.

### Example

```asm
; Look for List L1 in the symbol table.
; If it exists and is archived then unarchive it and relook it up.
; If it does not exist create it as a real list of 10 elements.
Relook:
LD           HL,L1name
B_CALL       Mov9ToOP1       ; OP1 = variable name
B_CALL       FindSym         ; look up
JR           NC, VarCreated  ; jump if it exists
;
LD           HL,10           ; size to create at data
B_CALL       CreateRList
PUSH         HL
PUSH         DE              ; save during move
B_CALL       OP4ToOP1        ; OP1 = name
POP          DE              ; restore
POP          HL
JR           Done
;
VarCreated:
LD           A,B             ; check for archived
OR           A               ; in RAM ?
JR           Z, DONE         ; yes
;
B_CALL       Arc_Unarc       ; unarchive if enough RAM
JR           Relook          ; look up pointers again in
; RAM now
DONE:
RET
;
L1name:
DB           ListObj,tVarLst,tL1,0
```
