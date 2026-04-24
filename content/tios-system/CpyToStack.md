# CpyToStack

Copies nine-bytes to one of the systems nine-byte stacks, FPS and ES. Only the FPS (Floating Point Stack) is documented for application use. This routine should be used in the manner described in the example.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | C = number of bytes from the next free byte in the stack back to the entry <br> copying to. This will always be a multiple of nine. <br> HL = address of next free byte for the stack, for the FPS the address is stored <br> in the bytes (FPS). <br> DE = pointer to the nine-bytes to copy to the stack.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = pointer to byte after the entry just copied to. <br> DE = DE + 9
    --- Flags:       | None
    --- Others:      | Nine-bytes copied to the stack entry.
Registers destroyed: | All

See Floating Point Stack documentation.

### Example

Copy from OP2 to FPS10.

```asm
LD                  HL,(FPS)   ; copy to FPS
LD                  DE,(OP2)   ; start of 9 bytes to copy to
; FPS10
;
LD                  C,(10+1)*9 ; C = offset back to FPS10,
; 11*9 bytes

;
B_CALL              CpyToStack ; copy to FPS10
;
```
