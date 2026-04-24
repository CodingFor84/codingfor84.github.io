# RclAns

Recalls answer to OP1[,OP2] or at least set up pointers to it.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1[,OP2] if real [or complex]
Registers destroyed: | AF, BC, DE, HL,

Entire code:
CALL         [`AnsName`](AnsName)       ; see these routines for more
; info
JP           [`RclVarSym`](RclVarSym)     ; see these routines for more
; info

[`AnsName`](AnsName) puts the name of Ans into
OP1 = 00h,tAns,00h,00h,.....00h
= 00h,072h,00h,00h,.....00h
[`RclVarSym`](RclVarSym) will recall the contents of the variable to OP1 if it is real, to OP1
and OP2 if the variable is complex and otherwise leaves the name as is in
OP1 and returns HL as the symbol table pointer and DE as the data pointer
as in [`ChkFindSym`](ChkFindSym).

### Example

```asm
B_CALL       RclAns        ; This example presumes that
; you already know that Ans is
; a Real number.
LD           A,9           ; display up to 8 digits
B_CALL       DispOP1A      ;
```
