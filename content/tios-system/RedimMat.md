# RedimMat

Redimensions an existing matrix.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = new dimension of matrix wanted
    --- Flags:       | None
    --- Others:      | OP1 = name of matrix
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All, iMathPtr1, insDelPtr
RAM used:            | OP1, OP3

If not enough room, then a memory error will occur.
The space is allocated/deallocated. The pointers are adjusted accordingly. All
the new elements are set to 0. The old values of the elements that are not
removed are kept. A Matrix cannot be modified if it is archived.

### Example

```asm
B_CALL           ZeroOP1       ; zero out OP1
LD               HL,MatrixA
LD               DE,OP1
LD               BC,3
LDIR                           ; load matrix name into OP1
B_CALL           ChkFindSym    ; find matrix variable name
JR               C, skip       ; if not found, skip over work
LD               A, B          ;
OR               A             ; see if archived
JR               NZ, skip      ; skip if variable archived
LD               HL,0505h
; redimensionalize matrix to 5x5
B_CALL           RedimMat
skip:
RET
MatrixA:    DB               MatObj,tVarMat,MatA
```
