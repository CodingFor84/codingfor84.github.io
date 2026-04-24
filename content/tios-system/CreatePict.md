# CreatePict

Creates a picture variable in RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = name of picture to create
Outputs:             ||
    --- Registers:   | HL = pointer to variable's symbol table entry <br> DE = pointer to variable's data storage, size bytes
    --- Flags:       | None
    --- Others:      | OP4 = variable's name
Registers destroyed: | OP1 and OP2 <br> destroyed

Memory error if not enough free RAM. No checks are made for duplicate or
valid names. The size of a Pic var is 756 bytes, it does not allocate space for
the last row of pixels, that row is never used by the system graph routines.
If you need to save a bitmap of the entire display to a variable then an AppVar
should be used. The only drawback to using an AppVar is that the Pic could
not be displayed by the user when the app is not executing.
No initialization is done, assume random. See section on Creating Variables.

### Example

Create Pic Pic1.

```asm
LD             HL,Pic1name
RST            rMov9ToOP1    ; OP1 = name
;
B_CALL         CreatePict    ; if returns then variable
; created

Pic1name:  DB             PictObj,tVarPict,tPic1,0,0
```
