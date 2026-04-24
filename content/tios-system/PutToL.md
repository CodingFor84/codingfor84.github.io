# PutToL

Stores either a floating-point number or a complex pair to an existing element of a list.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | HL = element number to store to <br> There is no check to see if this element is valid for the list. <br> DE = pointer to the start of the list's data area, output of [`FindSym`](FindSym)
    --- Flags:       | None
    --- Others:      | None <br> OP1 = floating-point number set to RealObj to store to a real list <br> OP1/OP2 = floating-point numbers representing a complex number to store to <br> a complex list <br> There are no checks made that the correct data type is being stored to the <br> correct type of list (real/complex).
Outputs:             ||
    --- Registers:   | DE = pointer to next element in the list
    --- Flags:       | None
    --- Others:      | OP1/OP2 = intact
Registers destroyed: | All

### Example

```asm
; Look up L1 and store 1 to element 30.
LD           HL,L1name
B_CALL       Mov9ToOP1   ; OP1 = name
;
B_CALL       FindSym     ; look up
RET          C           ; return if undefined
;
; DE = pointer to data area of list
;
PUSH         DE          ; save pointer
B_CALL       OP1Set1     ; OP1 = 1
;
POP          DE
LD           HL,30d      ; element to store to
B_CALL       PutToL      ; store 1 to element 30
RET
;
L1name:
DB           ListObj,tVarLst,tL1,0
```
