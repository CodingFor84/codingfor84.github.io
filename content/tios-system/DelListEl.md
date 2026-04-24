# DelListEl

Deletes one or more elements from an existing list, residing in RAM.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | A = ListObj if the list has real elements <br> = CListObj if the list has complex elements <br> DE = pointer to start of list's data storage, output of [`FindSym`](FindSym) <br> HL = number of elements to delete <br> BC = element number to start deleting at
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = pointer to start of list's data storage, output of [`FindSym`](FindSym) <br> DE = new dimension of the list.
    --- Flags:       | None
    --- Others:      | (insDelPtr) = pointer to start of the list
Registers destroyed: | All

DO NOT ATTEMPT ON AN ARCHIVED LIST. The size bytes of the list are
adjusted. All pointers in the symbol table are updated

### Example

Delete three elements from list L1 starting with element number two.

```asm
LD           HL,L1Name
RST          rMov9ToOP1       ; OP1 = L1 name
B_CALL       FindSym          ; look it up, DE = pointer
; to data storage
JP           C,UndefinedL1    ; jump out if L1 is not
; defined
;
LD           C,A              ; save type
LD           A,B              ; get archived status
OR           A                ; in RAM or archived
JP           NZ,errArchived   ; cannot insert if archived
;
LD           A,C              ; get type back
AND          1Fh              ; mask type of list in ACC
LD           HL,3             ; want to delete 3 elements
LD           BC,2             ; delete 2nd element on
;
B_CALL       DelListEl        ; delete elements
;

L1Name:
DB           ListObj,tVarLst,tL1,0,0
```
