# AdrLEle

Computes the RAM address of an element of a list.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | `DE` = pointer to start of list's data storage, output of [FindSym](FindSym) <br> `HL` = element number in list to compute address of. List element number one is checked for real or complex data type to determine if the list is real or complex.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = pointer in RAM to the start of the desired element
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | `AF`, `BC`

::: warning
This routine does not check to see if the element's address requested is within the current size of the list. Do not use this routine on a list that does not have element number 1 initialized.
:::

### Example

Compute the address of element number 23 of list `L1`.

```asm
    LD HL,L1Name
    RST rMov9ToOP1    ; OP1 = L1 name
    B_CALL FindSym    ; look it up
    JP C,UndefinedL1  ; jump out if L1 is not
                      ; defined;
    LD A,B            ; if b<>0 then L1 is archived
                      ; in Flash ROM
    OR A
    JP NZ,ArchivedL1  ; jump if not in RAM
                      ; DE = pointer to start of list data storage;
    LD HL,23d         ; element's address desired
    B_CALL AdrLEle    ; RET HL = pointer to 23rd
                      ; element
    RET
L1Name:
    DB ListObj,tVarLst,tL1,0,0
```
