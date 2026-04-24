# CreateProg

Creates a program variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = size of program to create in bytes
    --- Flags:       | None
    --- Others:      | OP1 = name of program to create
Outputs:             ||
    --- Registers:   | HL = pointer to variable's symbol table entry <br> DE = pointer to variable's data storage, size bytes
    --- Flags:       | None
    --- Others:      | OP4 = variable's name
Registers destroyed: | OP1 and OP2

Memory error if not enough free RAM. No checks are made for duplicate or
valid names. No initialization is done, assume random. See section on
Creating Variables.

### Example

Create Program DOG, 50 bytes in size.

```asm
LD          HL,DOGname
RST         rMov9ToOP1        ; OP1 = name
;
LD          HL,50
B_CALL      CreateProg        ; if returns then
; variable created

DOGname:         DB          ProgObj,'DOG',0
```
