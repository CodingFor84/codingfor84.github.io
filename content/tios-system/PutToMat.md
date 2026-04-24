# PutToMat

Stores a floating-point number to an existing element of a matrix.

--|--
Category:            | Matrix
Inputs:              ||
    --- Registers:   | BC = (row, column) to store to <br> There is no check to see if this element is valid for the matrix. <br> DE = pointer to the start of the matrix's data area, output of [`FindSym`](FindSym)
    --- Flags:       | None
    --- Others:      | None <br> OP1 = floating-point number
Outputs:             ||
    --- Registers:   | DE = pointer to next element in the matrix. This will be the next element in the <br> same row or the start of the next row.
    --- Flags:       | None
    --- Others:      | OP1 = intact
Registers destroyed: | All

### Example

Look up MatA and store 1 to element (5,7).

```asm
LD           HL,MatAname
B_CALL       Mov9ToOP1     ; OP1 = name
;
B_CALL       FindSym       ; look up
RET          C             ; return if undefined
;
; DE = pointer to data area of
; matrix
;
PUSH         DE            ; save pointer
B_CALL       OP1Set1       ; OP1 = 1
;
POP          DE
LD           BC,5*257+7    ; element to store to (5,7)
B_CALL       PutToMat      ; store 1 to element (5,7)
RET
MatAname:
DB           MatObj,tVarMat,tMatA,0
```
