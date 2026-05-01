# ConvLrToLc

Converts an existing real list variable to a complex list variable.

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | `DE` = pointer to data storage for list, output of [ChkFindSym](ChkFindSym)
    --- Flags:       | None
    --- Others:      | `FPST` = name of variable converted, see Floating Point Stack
Outputs:             ||
    --- Registers:   | `DE` = pointer to data storage of converted list
    --- Flags:       | None
    --- Others:      | Error if not enough free RAM to convert to complex. <br> Each element of the list is converted to a complex number with a 0 imaginary <br> part. <br> `FPST` = name of variable converted, see Floating Point Stack. <br> All symbol table pointers are updated.
Registers destroyed: | All

Do not use this routine if the input list is already a complex list.

### Example

Convert real list L1 to a complex list.

```asm
    LD HL,L1Name
    RST rMov9ToOP1         ; OP1 = L1 name
    B_CALL PushRealO1      ; FPST = name of list

    B_CALL FindSym         ; look it up, DE = pointer
                           ; to data storage
    JP C,convertError      ; jump out if L1 is not
                           ; defined

    AppOnErr convertError  ; install error handler in
                           ; case not enough RAM

    B_CALL ConvLrToLc      ; attempt to convert to
                           ; complex

    AppOffErr              ; remove error handler,
                           ; successful

convertError:
    B_CALL PopRealO1       ; remove name of list from
                           ; FPST

    RET


L1Name:
    DB ListObj,tVarLst,tL1,0,0
```
