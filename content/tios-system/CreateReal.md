# CreateReal

Creates a real variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = name of real to create
Outputs:             ||
    --- Registers:   | HL = pointer to variable's symbol table entry <br> DE = pointer to variable's data storage
    --- Flags:       | None
    --- Others:      | OP4 = variable's name
Registers destroyed: | OP1 and OP2

Memory error if not enough free RAM. No checks are made for duplicate or
valid names. This should not be used to create temp storage space, only A-Z
and theta. No initialization is done, assume random. See section on Creating
Variables.

### Example

Create real A.

```asm
LD          HL,Aname
RST         rMov9ToOP1      ; OP1 = name
;
B_CALL      CreateReal      ; if returns then variable
; created

Aname:           DB          RealObj,'A',0,0
```
