# ChkFindSym

Searches the symbol table structure for a variable.

This particular search routine must be used if the variable to search for is either a Program, AppVar, or Group. It will also work for variables of other types as long as the data type in `OP1` input is correct.

This is used to determine if a variable is created and also to return pointers to both its symbol table entry and data storage area.

This will also indicate whether or not the variable is located in RAM or has been archived in Flash ROM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | (`OP1`) = one-byte, data type of variable to search for. <br> This routine will fail if this data type is not correct. <br> (`OP1` + 1) to (`OP1` + 8) = variable name
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `CA` (carry) flag = 1 if symbol was not found <br> `CA` = 0 if symbol was found <br><br> Also if found: <br> `ACC` lower 5 bits = data type <br> `ACC` upper 3 bits = system flags about variable, do "AND 1Fh" to get type only <br> `B` = 0 if variable is located in RAM else variable is archived <br> `B` = ROM page located on <br><br> If variable is archived then its data cannot be accessed directly, it must be <br> unarchived first. <br> `HL` = pointer to the start of the variables symbol table entry <br> `DE` = pointer to the start of the variables data area if in RAM
    --- Flags:       | None
    --- Others:      | `OP1` = variable name
Registers destroyed: | ALL

This will not find system variables that are preallocated in system RAM such as `Xmin`, `Xmax` etc. Use [RclSysTok](RclSysTok) to retrieve their values. 

::: warning
Note: ChkFindSym will not find Applications.
:::

### Example

This code looks for the AppVar `MYAPPVAR` in the symbol table. If it exists and is archived then it unarchives it and relooks it up. If it does not exist, it creates it with a size of 100 bytes.

```asm
Relook:
    LD HL,VarName
    B_CALL Mov9ToOP1     ; OP1 = variable name
    B_CALL ChkFindSym    ; look up
    JR NC,VarCreated     ; jump if it exists

    LD HL,100            ; size to create at
    B_CALL CreateAppVar  ; create it, HL = pointer to
                         ; sym entry, DE = pointer to
                         ; data
    PUSH HL
    PUSH DE              ; save during move
    B_CALL OP4ToOP1      ; OP1 = name
    POP DE               ; restore
    POP HL
    JR Done
    
VarCreated:
    LD A,B               ; check for archived
    OR A                 ; in RAM ?
    JR Z,done            ; yes
    B_CALL Arc_Unarc     ; unarchive if enough RAM
    JR Relook            ; look up pointers again in
                         ; RAM now done:
    RET

VarName:
    DB AppVarObj,'MYAPPVAR',0
```
