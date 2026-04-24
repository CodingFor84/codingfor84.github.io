# DelMem

Deletes RAM from an existing variable. This routine will only delete the RAM. If the variable deleting from has a size field, it is NOT UPDATED. Updating must be done by the application.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = address of first byte to delete <br> DE = number of bytes to delete
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = intact <br> BC = amount deleted <br> RAM deleted
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

See [`InsertMem`](InsertMem) routine.

### Example

Delete 10 bytes at the beginning of an AppVar.

```asm
;
LD           HL,AppVarName
RST          rMov9ToOP1      ; OP1 = name of AppVar
B_CALL       ChkFindSym      ; look up in symTable
JR           NC, Created     ; jump if it exists
;
B_JUMP       ErrUndefined    ; error if not there
;
;  DE = pointer to size bytes of AppVar
;
Created:
PUSH         DE              ; save pointer to start of
; size bytes of data
;
INC          DE
INC          DE              ; move DE to 1st byte of
; AppVar Data
;
LD           HL,10           ; number bytes to insert
;
EX           DE,HL           ; HL = pointer to start of
; delete, DE number bytes
B_CALL       DelMem          ; delete the memory
;
POP          HL              ; HL = pointer to size bytes
PUSH         HL              ; save
;
B_CALL       ldHLind         ; HL = size of AppVar,
; number bytes
;
XOR          A               ; clear CA
;
LD           BC,10
SBC          HL,BC           ; decr by amount deleted
;
EX           DE,HL
POP          HL              ; pointer to size bytes
; location
;
LD           (HL),E
INC          HL
LD           (HL),D          ; write new size.
;
;
AppVarName:  DB           AppVarObj,'AVAR',0
```
