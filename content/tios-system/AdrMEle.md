# AdrMEle

Computes the RAM address of an element of a matrix.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | `DE` = pointer to start of matrix's data storage, output of [FindSym](FindSym) <br> `BC` = element's (row, column) to compute address of Matrix Element (1,1) is <br> checked for real or complex data type to determine if the matrix is real or <br> complex.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = pointer in RAM to start of desired element
    --- Flags:       | None <br> Other:    None
    --- Others:      | None
Registers destroyed: | All

This routine does not check to see if the element's address requested is within the current dimension of the matrix. Do not use this routine on a matrix that does not have element (1,1) initialized.

### Example

Compute the address of element (5,6) of matrix [A].

```asm
    LD HL,MatAName
    RST rMov9ToOP1    ; OP1 = [A] name
    B_CALL FindSym    ; look it up
    JP C,Undefined_A  ; jump out if [A] is not
                      ; defined;
    LD A,B            ; if b<>0 then [A] is
                      ; archived in Flash ROM
    OR A
    JP NZ,Archived_A  ; jump if not in RAM;
                      ; DE = pointer to start of
                      ; matrix data storage;
    LD BC,5*256+6     ; element's address
                      ; desired
    B_CALL AdrMEle    ; RET HL = pointer to
                      ; element (5,6)
    RET
MatAName:
    DB MatObj,tVarMat,tMatA,0,0
```
