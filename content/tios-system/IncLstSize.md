# IncLstSize

Increments the size of an existing list in RAM by adding one element at the end of the list. No value is stored in the new element.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | A           = ListObj if the list has real elements <br> = CListObj if the list has complex elements <br> DE          = pointer to start of list's data storage, output of [`FindSym`](FindSym)
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = intact <br> HL = new dimension of the list
    --- Flags:       | None
    --- Others:      | (insDelPtr) = pointer to start of the list
Registers destroyed: | All

DO NOT ATTEMPT ON AN ARCHIVED LIST. A memory error will be
generated if insufficient RAM. The size bytes of the list are adjusted. All
pointers in the symbol table are updated.

### Example

Increment real list L1 and store a 3 in the new element.

```asm
LD           HL,L1Name
RST          rMov9ToOP1      ; OP1 = L1 name
B_CALL       FindSym         ; look it up, DE = pointer to
; data storage
JP           C,UndefinedL1   ; jump out if L1 is not
; defined
;
LD           A,B             ; get archived status
OR           A               ; in RAM or archived
JP           NZ,errArchived  ; cannot insert if archived
;
LD           A,ListObj       ; type of list in ACC
;
B_CALL       IncLstSize      ; insert element at end
;
PUSH         DE              ; save pointer to list
PUSH         HL              ; save last element #, just
; inserted
;                                       ;
B_CALL       OP1Set3         ; OP1 = 3
;
POP          HL
POP          DE              ; restore
;
B_CALL       PutToL          ; store OP1 to inserted
; element
;
L1Name:
DB           ListObj,tVarLst,tL1,0,0
```
