# CreateRList

Creates a real list variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = number of elements in the list
    --- Flags:       | None
    --- Others:      | OP1 = name of list to create
Outputs:             ||
    --- Registers:   | HL = pointer to variable's symbol table entry <br> DE = pointer to variable's data storage, size bytes
    --- Flags:       | None
    --- Others:      | OP4 = variable's name
Registers destroyed: | OP1 and OP2

Memory error if not enough free RAM. No checks are made for duplicate or
valid names. No initialization of the elements is done, assume random. See
section on Creating Variables.

### Example

Create real list CAT with 50 elements.

```asm
LD             HL,CATname
RST            rMov9ToOP1    ; OP1 = name
;
LD             HL,50
B_CALL         CreateRList   ; if returns then variable
; created

CATname:   DB             ListObj,tVarLst,'CAT',0
```
