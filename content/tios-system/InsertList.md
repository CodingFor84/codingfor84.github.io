# InsertList

Inserts one or more elements into an existing list, residing in RAM.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | A = ListObj if the list has real elements <br> A = CListObj if the list has complex elements <br> DE = pointer to start of list's data storage, output of [`FindSym`](FindSym) <br> HL = number of elements to insert <br> BC = List element number to insert after
    --- Flags:       | CA = 0 to set new elements to 0 <br> CA = 1 to set new elements to 1
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = intact <br> HL = new dimension of the list.
    --- Flags:       | None
    --- Others:      | (insDelPtr) = pointer to start of the list
Registers destroyed: | All

DO NOT ATTEMPT ON AN ARCHIVED LIST. A memory error will be
generated if insufficient RAM. The size bytes of the list are adjusted. All
pointers in the symbol table are updated

### Example

Insert three new elements in list L1 after its second element, set the new elements to 0's.

```asm
LD           HL,L1Name
RST          rMov9ToOP1      ; OP1 = L1 name
B_CALL       FindSym         ; look it up, DE = pointer to
; data storage
JP           C,UndefinedL1   ; jump out if L1 is not
; defined
;
LD           C,A             ; save type
LD           A,B             ; get archived status
OR           A               ; in RAM or archived
JP           NZ,errArchived  ; cannot insert if archived
;
LD           A,C             ; get type back
AND          1Fh             ; mask type of list in ACC
LD           HL,3            ; want to insert 3 elements
LD           BC,2            ; insert after 2nd element
OR           A               ; CA = 0, to set new elements
; to 0
;
B_CALL       InsertList      ; insert elements
;
L1Name:
DB           ListObj,tVarLst,tL1,0,0
```
