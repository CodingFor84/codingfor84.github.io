# CreateStrng

Creates a string variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = number bytes in string
    --- Flags:       | None
    --- Others:      | OP1 = name of string to create
Outputs:             ||
    --- Registers:   | HL = pointer to variable's symbol table entry <br> DE = pointer to variable's data storage, size bytes
    --- Flags:       | None
    --- Others:      | OP4 = variable's name
Registers destroyed: | OP1 and OP2

Memory error if not enough free RAM. No checks are made for duplicate or
valid names. No initialization of the string contents is done, assume random.
See section on Creating Variables.

### Example

Create string Str1 100 bytes in length.

```asm
LD             HL,Str1name
RST            rMov9ToOP1         ; OP1 = name
;
LD             HL,100             ; size of string
B_CALL         CreateStrng        ; if returns then variable
; created

Str1name:  DB             StrngObj,tVarStrng,tStr1,0,0
```
