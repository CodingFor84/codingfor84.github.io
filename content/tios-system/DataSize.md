# DataSize

Computes the size, in bytes, of the data portion of a variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | ACC = data type <br> HL = pointer to first byte of data storage
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = size of data storage in bytes <br> HL = intact
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A, BC

This routine cannot be used on archived variables or applications.
If the variable's data area has size information, like a list has two-bytes for
number of elements, then those bytes are included in the computation.

### Example

```asm
; Find the size in bytes of the data area for list L1.
L1Name:
DB                ListObj,tVarLst,tL1,0,0
;
LD                HL,L1name
RST               rMov9ToOP1   ; OP1 = L1
;
B_CALL            FindSym      ; find in symbol table,
; DE = pointer to data
AND               1Fh          ; ACC = data type information,
; real or complex list
EX                DE,HL        ; HL = pointer to data storage
B_CALL            DataSize     ; DE = size of data storage
; If L1 were a real list with 5
; elements then the size
; returned would be 47 bytes.
;                  5 elements *9 for each = 45
;                  2 size bytes            =  2
;                                           ---
;                                            47
```
