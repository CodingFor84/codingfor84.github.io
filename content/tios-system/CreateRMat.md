# CreateRMat

Creates a real matrix variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = dimension of matrix, (row,col), 99 is maximum row or column
    --- Flags:       | None
    --- Others:      | OP1 = name of matrix to create
Outputs:             ||
    --- Registers:   | HL = pointer to variable's symbol table entry <br> DE = pointer to variable's data storage, dimension
    --- Flags:       | None
    --- Others:      | OP4 = variable's name
Registers destroyed: | OP1 and OP2

Memory error if not enough free RAM. No checks are made for duplicate or
valid names. No initialization of the elements is done, assume random. See
section on Creating Variables.

### Example

Create matrix [A] with 5 rows and 8 columns.

```asm
LD          HL,MatAname
RST         rMov9ToOP1    ; OP1 = name
;
LD          HL,5*256+8    ; 5 x 8
B_CALL      CreateRMat    ; if returns then variable
; created

MatAname:        DB          MatObj,tVarMat,tMatA,0,0
```
