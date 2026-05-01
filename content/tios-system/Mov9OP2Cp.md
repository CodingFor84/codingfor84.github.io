# Mov9OP2Cp

Copies a floating-point number from RAM/ROM to `OP2` and compares it to a floating-point number in `OP1`.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | `HL` = pointer to floating point to copy to `OP2`
    --- Flags:       | None
    --- Others:      | `OP1` = floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `Z` = 1 if `OP1` = `OP2` <br> `Z` = 0, `CA` (carry) = 1: `OP1` < `OP2` <br> `Z` = 0, `CA` (carry) = 0: `OP1`  `OP2`
    --- Others:      | `OP1` = intact <br> `OP2` = floating-point number copied
Registers destroyed: | ALL

Both `OP1` and the float copied to `OP2` are preserved.

### Example

Copy the first element of real list `L1` to `OP2` and compare it to a floating- point number in `OP1`.

```asm
    LD HL,L1name
    RST rMov9ToOP1    ; OP1 = L1 name
    B_CALL FindSym    ; look up, DE = pointer to data
    EX DE,HL          ; HL = pointer to data
    INC HL
    INC HL            ; HL = pointer to 1st element

    B_CALL Mov9OP2Cp  ; copy element to OP2 and
                      ; compare to OP1
    RET
```
