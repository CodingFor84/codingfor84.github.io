# Mov9OP1OP2

Copies a block of 18 bytes of RAM/ROM to OP1/OP2, with the first nine- bytes to OP1 and the second nine-bytes to OP2. This is most commonly used to copy a complex element of either a list or matrix to OP1/OP2, skipping the 10th and 11th bytes of OP1.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = pointer to start of 18 bytes to copy
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = DE + 18
    --- Flags:       | None
    --- Others:      | First nine-bytes OP1 and first nine-bytes of OP2 contain the 18 bytes <br> copied.
Registers destroyed: | All but ACC

### Example

Copy the first element of complex list L1 to OP1/OP2:

```asm
LD           HL,L1name
RST          rMov9ToOP1        ; OP1 = L1 name
B_CALL       FindSym           ; look up, DE = pointer to data
EX           DE,HL             ; HL = pointer to data
INC          HL
INC          HL                ; HL = pointer to 1st element
;
B_CALL       Mov9OP1OP2        ; OP1 = real part, OP2 = image
; part, of element 1
RET
```
