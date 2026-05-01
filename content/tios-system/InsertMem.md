# InsertMem

Inserts RAM into an existing variable.

This routine will only insert the RAM -- it stays uninitialized and if the variable inserting into has a size field, it is NOT UPDATED. Updating must be done by the application.

A check for enough free RAM must be done by the application. This routine assumes the RAM is available.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `HL` = number of bytes of RAM to insert, no check is made for enough free <br> RAM. <br> `DE` = point of insertion address -- this cannot be the first byte of the variable's <br> data -- if it is, its symbol table entry will not have the correct pointer to <br> the data.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `DE` = intact, the point of insertion address
    --- Flags:       | None
    --- Others:      | RAM inserted into variable.
Registers destroyed: | ALL

See also: [DelMem](DelMem).

### Example

Insert 10 bytes at the beginning of an Application Variable.

```asm
    LD HL,10                ; number bytes to insert
    B_CALL ErrNotEnoughMem  ; error if 10 bytes are not
                            ; free

    LD HL,AppVarName
    RST rMov9ToOP1          ; OP1 = name of AppVar
    B_CALL ChkFindSym       ; look up in symTable
    JR NC, Created          ; jump if it exists

    B_JUMP ErrUndefined     ; error if not there

                            ; DE = pointer to size bytes of AppVar

Created:
    PUSH DE                 ; save pointer to start of
                            ; size bytes of data

    INC DE
    INC DE                  ; move DE past size bytes

    LD HL,10                ; number bytes to insert
    B_CALL InsertMem        ; insert the memory

    POP HL                  ; HL = pointer to size bytes
    PUSH HL                 ; save

    B_CALL LdHLInd          ; HL = size of AppVar,
                            ; number bytes
    LD BC,10
    ADD HL,BC               ; increase by 10, amount
                            ; inserted

    EX DE,HL
    POP HL                  ; pointer to size bytes
                            ; location

    LD (HL),E
    INC HL
    LD (HL),D               ; write new size.


AppVarName:    DB AppVarObj,'AVAR',0
```
